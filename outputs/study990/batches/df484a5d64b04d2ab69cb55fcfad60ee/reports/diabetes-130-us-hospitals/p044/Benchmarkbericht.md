# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.10721 | 0.12723 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28282 | 0.28153 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28282 | 0.28153 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28282 | 0.28153 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27065 | 0.26904 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28567 | 0.28543 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.07393 | 0.11470 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28282 | 0.28153 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28282 | 0.28153 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.08352 | 0.11998 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.24047 | 0.54213 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28282 | 0.28153 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28282 | 0.28153 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.26402 | 0.26100 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35611 | 0.39700 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35611 | 0.39700 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35611 | 0.39700 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35216 | 0.38887 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35609 | 0.39934 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.09739 | 0.12287 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35611 | 0.39700 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35611 | 0.39700 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.14482 | 0.15174 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.26907 | 0.54247 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35611 | 0.39700 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35611 | 0.39700 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.06779 | 0.11169 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.26402 | 0.26100 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.26402 | 0.26100 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.26402 | 0.26100 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.25723 | 0.25440 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.26769 | 0.26455 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.06990 | 0.11060 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.26402 | 0.26100 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.26402 | 0.26100 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.08335 | 0.11626 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.24732 | 0.54062 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.26402 | 0.26100 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.26402 | 0.26100 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.13699 | -0.11568 |
| 3 | backward_elimination | 7 | paired | +0.07018 | +0.06342 |
| 3 | best_party | 7 | paired | +0.07018 | +0.06342 |
| 3 | cost_aware | 7 | paired | +0.07018 | +0.06342 |
| 3 | diversity_selection | 7 | paired | +0.05801 | +0.05094 |
| 3 | dynamic_selection | 7 | paired | +0.07303 | +0.06732 |
| 3 | equal_weights | 7 | paired | -0.13872 | -0.10340 |
| 3 | exhaustive_selection | 7 | paired | +0.07018 | +0.06342 |
| 3 | forward_selection | 7 | paired | +0.07018 | +0.06342 |
| 3 | learned_weights | 7 | paired | -0.12913 | -0.09812 |
| 3 | stacking | 7 | paired | +0.02783 | +0.32402 |
| 3 | threshold | 7 | paired | +0.07018 | +0.06342 |
| 3 | top_k | 7 | paired | +0.07018 | +0.06342 |
| 5 | – | 4 | paired | +0.05986 | +0.05306 |
| 6 | backward_elimination | 2 | paired | +0.11191 | +0.15409 |
| 6 | best_party | 2 | paired | +0.11191 | +0.15409 |
| 6 | cost_aware | 2 | paired | +0.11191 | +0.15409 |
| 6 | diversity_selection | 2 | paired | +0.10797 | +0.14597 |
| 6 | dynamic_selection | 2 | paired | +0.11189 | +0.15644 |
| 6 | equal_weights | 2 | paired | -0.14680 | -0.12003 |
| 6 | exhaustive_selection | 2 | paired | +0.11191 | +0.15409 |
| 6 | forward_selection | 2 | paired | +0.11191 | +0.15409 |
| 6 | learned_weights | 2 | paired | -0.09938 | -0.09116 |
| 6 | stacking | 2 | paired | +0.02487 | +0.29957 |
| 6 | threshold | 2 | paired | +0.11191 | +0.15409 |
| 6 | top_k | 2 | paired | +0.11191 | +0.15409 |
| 8 | – | 7 | paired | -0.14486 | -0.10641 |
| 9 | backward_elimination | 4 | paired | +0.05986 | +0.05306 |
| 9 | best_party | 4 | paired | +0.05986 | +0.05306 |
| 9 | cost_aware | 4 | paired | +0.05986 | +0.05306 |
| 9 | diversity_selection | 4 | paired | +0.05307 | +0.04646 |
| 9 | dynamic_selection | 4 | paired | +0.06353 | +0.05660 |
| 9 | equal_weights | 4 | paired | -0.13425 | -0.09734 |
| 9 | exhaustive_selection | 4 | paired | +0.05986 | +0.05306 |
| 9 | forward_selection | 4 | paired | +0.05986 | +0.05306 |
| 9 | learned_weights | 4 | paired | -0.12081 | -0.09168 |
| 9 | stacking | 4 | paired | +0.04316 | +0.33268 |
| 9 | threshold | 4 | paired | +0.05986 | +0.05306 |
| 9 | top_k | 4 | paired | +0.05986 | +0.05306 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03195 | +0.31876 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13993 | -0.10693 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07399 | -0.05634 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08065 | +0.09019 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08065 | +0.09019 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08065 | +0.09019 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08065 | +0.09019 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11644 | -0.09365 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08281 | +0.09345 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08065 | +0.09019 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08065 | +0.09019 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08065 | +0.09019 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07301 | +0.08112 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0390 | 0.1964 | – | 11792384 | – |
| 2 | – | – | 4.7014 | 1.1710 | – | – | – |
| 3 | – | – | 2.4584 | – | backward_elimination 1.2644, best_party 0.9562, cost_aware 0.8837, diversity_selection 0.9994, dynamic_selection 1.5213, equal_weights 1.2509, exhaustive_selection 0.9491, forward_selection 1.0561, learned_weights 1.1957, stacking 1.2523, threshold 1.1685, top_k 1.1048 | 95952896 | – |
| 4 | – | – | 5.3631 | 1.0665 | – | – | – |
| 5 | – | – | 0.0371 | 1.4173 | – | 13664256 | – |
| 6 | – | – | 2.0396 | – | backward_elimination 0.9173, best_party 0.9583, cost_aware 1.1179, diversity_selection 1.3156, dynamic_selection 1.1825, equal_weights 1.2301, exhaustive_selection 0.8421, forward_selection 1.2839, learned_weights 1.4633, stacking 1.1651, threshold 1.2766, top_k 0.7330 | 99856384 | – |
| 7 | – | – | 5.5692 | 1.2876 | – | – | – |
| 8 | – | – | 0.0317 | 0.1817 | – | 11776000 | – |
| 9 | – | – | 1.9526 | – | backward_elimination 1.1485, best_party 1.2489, cost_aware 0.7742, diversity_selection 1.0670, dynamic_selection 1.5028, equal_weights 1.4362, exhaustive_selection 1.0474, forward_selection 0.9246, learned_weights 1.3498, stacking 1.4772, threshold 1.0199, top_k 1.0505 | 93876224 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
