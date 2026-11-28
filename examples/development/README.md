# Central and local logistic regression on synthetic data

The [profile](profile.toml) trains a central logistic regression on 80 records in [synthetic.csv](synthetic.csv). It exercises the same planning, execution and persistence path intended for the vertical comparisons. The scientific pilot is specified in the [implementation plan](../../docs/IMPLEMENTIERUNGSPLAN.md).

## Run the development profile

Run the following commands from the repository root (`Project-V`) in PowerShell with the project virtual environment activated. The development lock records the versions used on Windows x64 with Python 3.12.0.

```powershell
python -m pip install -r requirements-dev.lock
python -m pip install --no-build-isolation -e .
python -m project_v plan --profile examples/development/profile.toml --out outputs/development/manifest.json
$run = python -m project_v list --manifest outputs/development/manifest.json --family logistic --repeat 42
$runId = ($run -split "\s+")[0]
python -m project_v run --manifest outputs/development/manifest.json --run-id $runId --data-root examples/development --output outputs/development
python -m unittest discover -s tests -v
```

The profile fixes the file digest, feature names, class order, seed and LR parameters. CSV IDs are strings and retain leading zeros. This adapter accepts finite numeric features. Seed 42 produces 48 fit, 16 selection and 16 test IDs. The runner saves three inner folds within fit for subsequent work. This fixed-parameter run fits the standard scaler and the L2-regularized model using only the 48 fit records. Class decisions use the first maximum probability in profile class order.

## Inspect a result

`run` prints its attempt directory under `outputs/development/runs/<run_id>/<attempt_id>/`. It contains the resolved configuration, split IDs, fitted pipeline, class probabilities per test ID, metrics and phase timings. A successful attempt has a `complete.json` with the SHA-256 digest of each result file. A failed phase records its reason in `events.jsonl`. Repeated execution creates a separate attempt and reuses the validated split. Source changes or numerical environment changes require planning a new manifest.

To replay a saved model in a fresh Python process, set `attempt` to the directory printed by `run` and execute this snippet from the repository.

```python
from pathlib import Path

import numpy as np
import pandas as pd

from project_v.artifacts import read_json
from project_v.config import load_profile
from project_v.datasets import load_dataset
from project_v.trainers.sklearn import load_model, predict_scores

attempt = Path("outputs/development/runs/<run_id>/<attempt_id>")
example = Path("examples/development")
profile = load_profile(example / "profile.toml")
dataset = load_dataset(profile.dataset, example)
ids = read_json(attempt / "split.json")["parts"]["test"]
model, classes = load_model(attempt / "model.joblib")
scores = predict_scores(model, dataset.X.loc[ids], classes)
saved = pd.read_csv(attempt / "predictions.csv", dtype={"sample_id": str}).set_index("sample_id")
np.testing.assert_allclose(scores, saved.loc[ids, ["score_" + c for c in classes]], rtol=0, atol=1e-12)
```

## Compare the parties with the central reference

[comparison.toml](comparison.toml) requests both assignment units for two parties. Run it from the repository root in the same environment:

```powershell
$out = "outputs/step4"
$manifest = "$out/manifest.json"
python -m project_v plan --profile examples/development/comparison.toml --out $manifest
$jobs = python -m project_v list --manifest $manifest
foreach ($job in $jobs) {
    $id = ($job -split "\s+")[0]
    python -m project_v run --manifest $manifest --run-id $id --data-root examples/development --output $out
    if ($LASTEXITCODE -ne 0) { throw "Failed run $id" }
}
```

The manifest contains one central job and four local jobs. `label_holder_local` trains only the label holder. Requesting `party_local` makes one fit available per party. The holder's fit appears once under `label_holder_local`. Other parties receive aligned fit labels explicitly for this local-model comparison. All arms use the same fit, selection and test IDs. The runner performs local training and inference in one process per job.

RANDOM shuffles the assignment units using the partition seed and assigns them round-robin. Omitting `partition_units` selects `encoded_column` (B). Under `raw_feature_group` (A), derived columns from the same raw feature stay together. Scaling the two numeric CSV columns gives each raw feature exactly one output, so A and B produce identical owners here. A separate test uses two one-hot columns from one raw feature to exercise the distinction.

For each local attempt, `partition.json` records column origin, owner, strategy version, fit-ID digest and assignment hash. `fit.json` records the local fit ID, label access, model inputs and cache reuse. Identical fit specifications share a checksum-verified model under `fits/`; each attempt includes a standalone `model.joblib`. To replay a local model with the snippet above, read `columns = read_json(attempt / "fit.json")["spec"]["features"]` and pass `dataset.X.loc[ids, columns]` to `predict_scores`. Use `list --arm label_holder_local --party 0 --partition-unit encoded_column` with the manifest to select the default-unit holder job.

## Select the regularization strength by cross-validation

Use the PowerShell loop above with `$out = "outputs/step5"` and the profile path `examples/development/search.toml`. The [search profile](search.toml) runs the central and label-holder references. A scalar `trainer.C` requests a fixed fit. An ordered array requests a search. The development example tries 0.01, 0.1, 1.0 and 10.0 with seed 42. Each candidate uses the same three folds. Each fold fits the scaler, any partition and the model on 32 rows and scores 16 validation rows. The outer selection and test rows are excluded from the search.

For each candidate, `candidates.json` records the fold numbers (zero-based indices into `split.json`), ID digests, input columns, durations, scores and model-fit errors. The first candidate with the highest unrounded mean Macro-F1 across all folds wins. A failed fold excludes that candidate. If every candidate fails, the attempt retains the table and records a failed search. On success, `winner.json` identifies the chosen parameters and source run. The final model uses all 48 outer fit rows and is evaluated on the 16 test rows.

## Fit local models and select late fusion weights

Use the same loop with `$out = "outputs/party-search"` and [party-search.toml](party-search.toml). With an ordered C list, `party_local` plans one shared search per partition and repeat. An explicitly requested `label_holder_local` still runs its own search. Each candidate uses the same inner folds for all parties. Within each fold, average the parties' individual Macro-F1 values, then average those fold means. A failed fit at any party excludes the candidate.

Each party trains its final pipeline on its own columns with the shared winner and the 48 outer fit labels. Under `parties/<party>/`, `model.joblib` contains that pipeline, `fit.json` identifies the model and its inputs, and `scores.csv` gives the named class probabilities in split selection order. Join the tables by the string `sample_id`. Their `model_id` values refer to the respective `fit_id` in the fit records.

For example, party 0 holds the labels and sees `signal = 11` for selection ID `0004`. Its model assigns probability 0.892057 to the positive class. Party 1 sees `noise = 0` for that same ID. Its model, trained with released fit labels, assigns probability 0.378309. Equal weighting averages these probabilities to 0.635183. On the 16 selection cases, party 0 has the higher Macro-F1. Selecting that party gives 0.892057 for this case. Minimizing selection log-loss yields weights of 1 for party 0 and 0 for party 1, giving the same prediction here.

The joint run writes `fusion.json` beside `split.json`. Each rule records the class order, participating model IDs and weights. The best-party rule also records every selection Macro-F1 and breaks exact ties by the smallest party ID. The learned rule records solver convergence and log-loss for the learned and equal weights. The run uses selection labels for these decisions and leaves the test cases for final evaluation.

## Predict from raw party blocks

Set `attempt` to the completed directory printed by the party-search run. For the Seed 42 example, the following blocks describe one new case. The model applies the saved scaling locally and combines the probabilities in the declared class order.

```python
import pandas as pd
from project_v.replay import load_fusion_model

blocks = {
    0: pd.DataFrame({"signal": [11]}, index=["new-001"]),
    1: pd.DataFrame({"noise": [0]}, index=["new-001"]),
}
for rule in ("best_party", "equal_weights", "learned_weights"):
    model = load_fusion_model(attempt, rule)
    print(model.predict(blocks))
```

All three rules predict `positive`. In order, its probabilities are 0.892057, 0.635183 and 0.892057. For `best_party` in this example, passing only `{0: blocks[0]}` suffices. For other partitions, read the feature names from each active party's `fit.json`. Supply the same unique sample IDs to all active parties. Row and feature-column order can differ.

## Replay the two-party plaintext control

Plan the paired profile and execute both IDs from the repository root.

```powershell
$manifest = "outputs/plaintext-control/manifest.json"
python -m project_v plan --profile examples/development/plaintext.toml --out $manifest
foreach ($entry in (python -m project_v list --manifest $manifest)) {
    $runId = ($entry -split "\s+")[0]
    python -m project_v run --manifest $manifest --run-id $runId --data-root examples/development --output outputs/plaintext-control
}
```

For the `vertical_plaintext` attempt, load the trusted bundle and supply raw numeric blocks indexed by sample ID. The partition manifest records the owner of each column. Either party may supply its rows in a different order.

```python
from project_v.trainers.sklearn import load_model

model, classes = load_model(attempt / "model.joblib")
scores = model.predict_blocks({0: raw_party_a, 1: raw_party_b})
```

## Compare transferred and independently selected hyperparameters

[vertical-search.toml](vertical-search.toml) selects the central winner first. Both vertical arms load that completed selection from the same output directory. Run all three arms in order.

```powershell
$output = "outputs/vertical-search"
$manifest = "$output/manifest.json"
python -m project_v plan --profile examples/development/vertical-search.toml --out $manifest
foreach ($arm in "central", "vertical_transfer", "vertical_hpo") {
    $entry = python -m project_v list --manifest $manifest --arm $arm
    $runId = ($entry -split "\s+")[0]
    python -m project_v run --manifest $manifest --run-id $runId --data-root examples/development --output $output
    if ($LASTEXITCODE) { break }
}
```

Each vertical attempt records its effective parameters and central winner in `pairing.json`. Match the two attempts by `pair_id` and align their `predictions.csv` files by sample ID. Subtract the transfer Macro-F1 from the vertical HPO Macro-F1. The transfer arm performs one final fit. Independent vertical selection evaluates all four candidates, including the transfer candidate, on three inner folds before its final fit.

## Resume a single run

Add `--resume` to the same `run` command to reuse an attempt after its required files, checksums and run metadata pass verification. The command prints the selected attempt directory. After an interruption or a failed integrity check, it creates a fresh attempt for the same run ID and preserves the previous files. For a paired vertical run, resume also verifies the referenced central attempt and can reproduce a missing central selection in the same output directory. Running without `--resume` still creates a new attempt.

## Run two shards and collect the results

Use the same frozen manifest and dataset on both towers. The following development run uses two local output directories.

```powershell
$base = "outputs/shard-check"
$m = "$base/manifest.json"
python -m project_v plan --profile examples/development/vertical-search.toml --out $m
python -m project_v run --manifest $m --shard 1/2 --resume --data-root examples/development --output "$base/tower-1"
python -m project_v run --manifest $m --shard 2/2 --resume --data-root examples/development --output "$base/tower-2"
python -m project_v collect --manifest $m --inputs "$base/tower-1" "$base/tower-2" --out "$base/report"
```

Shard numbers start at one. Targets are assigned round-robin in sorted run-ID order. Each tower can produce the central reference needed by its own vertical targets. Keep each complete output directory together so the collector can verify those references.

Read `report/collection.json` for one record per planned run, the path and integrity status of each attempt, and phase costs of verified attempts. Copies of the same attempt count once in the costs. Different attempts retain separate timings. Conflicting scientific results have no representative. If another tower delivers results later, run the same collection command again to refresh the report. The report references the input directories.
