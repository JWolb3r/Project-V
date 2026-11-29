"""Paired evaluation of a three-arm plaintext LR pilot from frozen run artifacts."""

from collections import Counter, defaultdict
from dataclasses import replace
from pathlib import Path
from statistics import mean, stdev

import pandas as pd

from .artifacts import digest, read_json, write_json
from .collect import collect, phase_events
from .completion import central_reference
from .evaluation import evaluate
from .planning import run_id


ARMS = ("central", "vertical_transfer", "vertical_hpo")
COMPARISONS = ((ARMS[1], ARMS[0]), (ARMS[2], ARMS[0]), (ARMS[2], ARMS[1]))


def prediction_metrics(directory, classes, split):
    table = pd.read_csv(directory / "predictions.csv", dtype=str, keep_default_na=False).set_index("sample_id")
    if not table.index.is_unique or set(table.index) != set(split["parts"]["test"]):
        raise ValueError(f"Prediction IDs differ from the test split in {directory}")
    table = table.sort_index()
    scores = table.loc[:, ["score_" + label for label in classes]].astype(float)
    scores.columns = classes
    metrics, replay = evaluate(scores, table["true_label"], classes)
    if not replay["predicted_label"].equals(table["predicted_label"]):
        raise ValueError(f"Recorded decisions differ from score-based decisions in {directory}")
    return metrics, digest(list(table["true_label"].items()))


def summarize_run(directory, spec):
    split = read_json(directory / "split.json")
    metrics, cases = prediction_metrics(directory, spec.dataset.classes, split)
    arm = spec.trainer.arm
    pairing = read_json(directory / "pairing.json") if arm != "central" else None
    source = directory
    if arm == "vertical_transfer":
        source = directory.parents[1] / pairing["central_run_id"] / pairing["central_attempt_id"]
    winner = read_json(source / "winner.json")
    checksums = read_json(directory / "complete.json")["sha256"]
    selection = {"parameters": winner["model_parameters"], "inner_macro_f1": winner["mean_macro_f1"],
                 "source": str(source / "winner.json"), "search_fits": 0, "search_seconds": 0.0}
    if arm != "vertical_transfer":
        candidates = read_json(directory / "candidates.json")["candidates"]
        selection["search_fits"] = sum(
            len(row["folds"]) for row in candidates
            if arm != "vertical_hpo" or row["C"] != pairing["central_model_parameters"]["C"]
        )
        selection["search_seconds"] = sum(e["wall_seconds"] for e in phase_events(directory)
                                          if e["phase"] == "search")
    return {"arm": arm, "seed": spec.repeat, "directory": str(directory), "attempt_id": directory.name,
            "split_sha256": split["ids_sha256"], "cases_sha256": cases,
            "prediction_sha256": checksums["predictions.csv"], "model_sha256": checksums["model.joblib"],
            "metrics": metrics, "pairing": pairing, "selection": selection}


def paired_difference(left, right):
    if (left["split_sha256"], left["cases_sha256"]) != (right["split_sha256"], right["cases_sha256"]):
        raise ValueError("Split, test IDs or true labels differ")
    if left["pairing"] and right["pairing"]:
        for field in ("pair_id", "central_run_id", "central_winner_sha256", "assignment_sha256",
                      "folds_sha256", "protocol", "protocol_parameters"):
            if left["pairing"][field] != right["pairing"][field]:
                raise ValueError(f"Incompatible pairing: {field}")
    return {metric: left["metrics"][metric] - right["metrics"][metric] for metric in ("macro_f1", "accuracy")}


def pilot_report(runs, identity, manifest, inputs, output):
    # A pilot compares one fixed experimental condition across repeats.
    vertical = [r for r in runs.values() if r.trainer.arm in ARMS[1:]]
    if not vertical:
        raise ValueError("Expected a paired vertical LR pilot")
    template = vertical[0]
    seeds = sorted({r.repeat for r in runs.values()})
    expected = {}
    for seed in seeds:
        for arm in ARMS:
            spec = replace(template, repeat=seed, trainer=replace(template.trainer, arm=arm))
            if arm == "central":
                spec = central_reference(spec)
            expected[seed, arm] = run_id(spec, identity)
    if set(expected.values()) != set(runs):
        raise ValueError("Expected one central, transfer and HPO run per seed for one pilot condition")
    collection = collect(runs, identity, manifest, inputs, output)
    records = {}
    for row in collection["runs"]:
        if row["status"] == "complete":
            key = row["run_id"]
            records[key] = summarize_run(Path(row["representative"]), runs[key])
    statuses = {r["run_id"]: r["status"] for r in collection["runs"]}
    pairs = []
    for seed in seeds:
        for arm, reference in COMPARISONS:
            left, right = expected[seed, arm], expected[seed, reference]
            pair = {"seed": seed, "arm": arm, "reference": reference, "run_id": left, "reference_id": right}
            if left in records and right in records:
                try:
                    if records[left]["pairing"]["central_run_id"] != expected[seed, "central"]:
                        raise ValueError("Unexpected central reference")
                    pair.update(paired_difference(records[left], records[right]))
                except ValueError as exc:
                    pair["reason"] = str(exc)
            else:
                pair["reason"] = f"{arm}: {statuses[left]}, {reference}: {statuses[right]}"
            pairs.append(pair)
    costs = defaultdict(list)
    hardware = {}
    for event in collection["costs"]:
        host, directory = event["host"], event["directory"]
        if directory not in hardware:
            meta = read_json(Path(directory) / "run.json")
            hardware[directory] = {k: meta[k] for k in ("host", "platform", "cpu", "logical_cpus",
                                                         "threadpools", "host_memory_at_start", "communication")
                                   if k in meta}
        costs[host, runs[event["run_id"]].trainer.arm, event["phase"]].append(event)
    phases = [{"host": host, "arm": arm, "phase": phase, "n": len(events),
               "wall_seconds": sum(e["wall_seconds"] for e in events),
               "cpu_seconds": sum(e["cpu_seconds"] for e in events)}
              for (host, arm, phase), events in sorted(costs.items())]
    report = {"dataset": template.dataset.id, "partition_unit": template.partition.unit,
              "parties": template.partition.parties, "manifest_sha256": collection["manifest_sha256"], "runs": records, "pairs": pairs,
              "phase_costs": phases, "hardware_by_attempt": hardware, "run_status": statuses,
              "attempt_status": dict(Counter(a["status"] for a in collection["attempts"]))}
    write_json(output / "pilot_report.json", report)
    render_report(output, report, expected, seeds)
    return output / "Pilotbericht.md"


def render_report(output, report, expected, seeds):
    records = report["runs"]
    lines = ["# Pilotbericht zur logistischen Regression", "",
             f"{len(records)} von {len(expected)} fachlichen Läufen sind vollständig und konfliktfrei. "
             f"Das Manifest umfasst {len(seeds)} Wiederholungen. "
             "Jede Wiederholung zählt je Vergleich einmal. Testsplits verschiedener Seeds können sich überlappen.",
             "", "## Einzelwerte", "", "| Seed | Arm | C | Innerer Macro-F1 | Test-Macro-F1 | Accuracy | Suchfits | Suchzeit (s) |",
             "|---:|---|---:|---:|---:|---:|---:|---:|"]
    summary = ["", f"Datensatz: {report['dataset']}. Die vertikale LR verwendet {report['parties']} "
               f"Parteien und die Zuordnungseinheit `{report['partition_unit']}`.", "",
               "| Arm | Vollständige Seeds | Mittlerer Test-Macro-F1 | Mittlere Accuracy |",
               "|---|---:|---:|---:|"]
    for arm in ARMS:
        metrics = [row["metrics"] for row in records.values() if row["arm"] == arm]
        if metrics:
            summary.append(f"| {arm} | {len(metrics)} | {mean(m['macro_f1'] for m in metrics):.5f} | "
                           f"{mean(m['accuracy'] for m in metrics):.5f} |")
    lines[3:3] = summary
    for (seed, arm), key in expected.items():
        if key not in records:
            lines.append(f"| {seed} | {arm} ({report['run_status'][key]}) | – | – | – | – | – | – |")
            continue
        row = records[key]
        m, s = row["metrics"], row["selection"]
        lines.append(f"| {seed} | {arm} | {s['parameters']['C']:g} | {s['inner_macro_f1']:.5f} | "
                     f"{m['macro_f1']:.5f} | {m['accuracy']:.5f} | {s['search_fits']} | {s['search_seconds']:.3f} |")
    lines += ["", "Der innere Score des Transferarms stammt aus der zentralen Auswahl. "
              "Suchfits zählen die Fits auf inneren Folds vor dem abschließenden Fit.",
              "", "## Gepaarte Differenzen", "", "Vorzeichen jeweils als erster Arm minus Referenz. "
              "SD bezeichnet die Stichprobenstandardabweichung über vollständige Paare.",
              "", "| Arm minus Referenz | Metrik | Paare / geplant | Mittel | SD | Min | Max |",
              "|---|---|---:|---:|---:|---:|---:|"]
    for arm, reference in COMPARISONS:
        for metric in ("macro_f1", "accuracy"):
            values = [p[metric] for p in report["pairs"] if (p["arm"], p["reference"]) == (arm, reference) and metric in p]
            stats = [mean(values) if values else None, stdev(values) if len(values) > 1 else None,
                     min(values, default=None), max(values, default=None)]
            fields = " | ".join("–" if v is None else f"{v:.5f}" for v in stats)
            lines.append(f"| {arm} − {reference} | {metric} | {len(values)} / {len(seeds)} | {fields} |")
    lines += ["", "| Seed | Δ Macro-F1 Transfer − zentral | Δ Macro-F1 HPO − zentral | Δ Macro-F1 HPO − Transfer |",
              "|---:|---:|---:|---:|"]
    for seed in seeds:
        deltas = [p.get("macro_f1") for p in report["pairs"] if p["seed"] == seed]
        lines.append(f"| {seed} | " + " | ".join("–" if v is None else f"{v:.5f}" for v in deltas) + " |")
    for p in report["pairs"]:
        if "reason" in p:
            lines.append(f"\nSeed {p['seed']}, {p['arm']} − {p['reference']}: {p['reason']}.")
    lines += ["", "## Klassenmetriken", "", "Arithmetische Mittel über die verfügbaren Wiederholungen je Arm.",
              "", "| Arm | Klasse | Seeds | Fälle je Seed (Min–Max) | F1 | Recall |", "|---|---|---:|---:|---:|---:|"]
    classes = defaultdict(list)
    for row in records.values():
        for label, scores in row["metrics"]["per_class"].items():
            classes[row["arm"], label].append(scores)
    for (arm, label), scores in sorted(classes.items()):
        lines.append(f"| {arm} | {label} | {len(scores)} | {min(s['support'] for s in scores)}–"
                     f"{max(s['support'] for s in scores)} | {mean(s['f1'] for s in scores):.5f} | "
                     f"{mean(s['recall'] for s in scores):.5f} |")
    lines += ["", "## Kosten nach Phase und Rechner", "", "Summen über verifizierte technische Versuche. "
              "Kopien desselben Versuchs zählen einmal. Die Phase central_selection kann den Start eines "
              "zentralen Referenzlaufs einschließen. Phasenzeiten über Arme hinweg können sich daher überschneiden. "
              "Die Phase central_selection misst das Laden des zentralen Gewinners. Dessen eigener Lauf steht separat "
        "unter central. Die Suchzeit des vertikalen HPO schließt neun Fits ein, da der Transferkandidat bereits "
        "durch den zentralen Lauf bewertet wurde. Die übrigen drei Kandidaten werden lokal mit je drei Folds "
        "bewertet. Die zentrale Suchauswahl wird in beiden vertikalen Varianten genutzt. "
        "Der Klartextlauf erfasst keine Transportbytes.",
              "", "| Host | Arm | Phase | Messungen | Wall (s) | CPU (s) |", "|---|---|---|---:|---:|---:|"]
    for c in report["phase_costs"]:
        lines.append(f"| {c['host']} | {c['arm']} | {c['phase']} | {c['n']} | {c['wall_seconds']:.3f} | {c['cpu_seconds']:.3f} |")
    lines += ["", "## Einzelnachweis", "",
              "[Berichtsdaten](pilot_report.json) enthalten die Lauf-IDs beider Seiten je Paar, "
              "Versuchsverzeichnisse mit predictions.csv, SHA-256 für Split, Modell und Prognosen sowie die Auswahlquelle. "
              "[Sammlung](collection.json) enthält alle gelieferten Versuche, Prüfstatus und Phasenmessungen.", ""]
    (output / "Pilotbericht.md").write_text("\n".join(lines), encoding="utf-8")
