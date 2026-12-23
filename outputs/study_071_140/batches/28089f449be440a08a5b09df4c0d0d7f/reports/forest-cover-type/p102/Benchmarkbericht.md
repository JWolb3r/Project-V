# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37790 | 0.68953 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37790 | 0.68953 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37790 | 0.68953 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37790 | 0.68953 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30054 | 0.67244 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.28881 | 0.66213 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37790 | 0.68953 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37790 | 0.68953 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37786 | 0.68956 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49599 | 0.70515 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37790 | 0.68953 |
| 1 | forest-cover-type | linear_svm | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37790 | 0.68953 |
| 2 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31920 | 0.67306 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31920 | 0.67306 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31920 | 0.67306 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30660 | 0.67257 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31492 | 0.67290 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.27825 | 0.65405 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31920 | 0.67306 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31920 | 0.67306 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31498 | 0.67331 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49657 | 0.70547 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31920 | 0.67306 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31920 | 0.67306 |
| 4 | forest-cover-type | linear_svm | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30898 | 0.61141 |
| 5 | forest-cover-type | linear_svm | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31920 | 0.67306 |
| 6 | forest-cover-type | linear_svm | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.25722 | 0.54825 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35232 | 0.67436 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35232 | 0.67436 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35232 | 0.67436 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35232 | 0.67436 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29999 | 0.66065 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.27129 | 0.63969 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35232 | 0.67436 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35232 | 0.67436 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32583 | 0.68047 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48290 | 0.71685 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35232 | 0.67436 |
| 7 | forest-cover-type | linear_svm | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35232 | 0.67436 |
| 8 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 9 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.12313 | -0.02263 |
| 1 | best_party | 8 | paired | -0.12313 | -0.02263 |
| 1 | cost_aware | 8 | paired | -0.12313 | -0.02263 |
| 1 | diversity_selection | 8 | paired | -0.12313 | -0.02263 |
| 1 | dynamic_selection | 8 | paired | -0.20049 | -0.03972 |
| 1 | equal_weights | 8 | paired | -0.21221 | -0.05003 |
| 1 | exhaustive_selection | 8 | paired | -0.12313 | -0.02263 |
| 1 | forward_selection | 8 | paired | -0.12313 | -0.02263 |
| 1 | learned_weights | 8 | paired | -0.12316 | -0.02260 |
| 1 | stacking | 8 | paired | -0.00503 | -0.00701 |
| 1 | threshold | 8 | paired | -0.12313 | -0.02263 |
| 1 | top_k | 8 | paired | -0.12313 | -0.02263 |
| 3 | backward_elimination | 2 | paired | -0.17792 | -0.04115 |
| 3 | best_party | 2 | paired | -0.17792 | -0.04115 |
| 3 | cost_aware | 2 | paired | -0.17792 | -0.04115 |
| 3 | diversity_selection | 2 | paired | -0.19052 | -0.04164 |
| 3 | dynamic_selection | 2 | paired | -0.18220 | -0.04132 |
| 3 | equal_weights | 2 | paired | -0.21888 | -0.06016 |
| 3 | exhaustive_selection | 2 | paired | -0.17792 | -0.04115 |
| 3 | forward_selection | 2 | paired | -0.17792 | -0.04115 |
| 3 | learned_weights | 2 | paired | -0.18214 | -0.04090 |
| 3 | stacking | 2 | paired | -0.00056 | -0.00874 |
| 3 | threshold | 2 | paired | -0.17792 | -0.04115 |
| 3 | top_k | 2 | paired | -0.17792 | -0.04115 |
| 4 | – | 9 | paired | -0.18576 | -0.10350 |
| 5 | – | 2 | paired | -0.17792 | -0.04115 |
| 6 | – | 8 | paired | -0.24380 | -0.16391 |
| 7 | backward_elimination | 9 | paired | -0.14243 | -0.04055 |
| 7 | best_party | 9 | paired | -0.14243 | -0.04055 |
| 7 | cost_aware | 9 | paired | -0.14243 | -0.04055 |
| 7 | diversity_selection | 9 | paired | -0.14243 | -0.04055 |
| 7 | dynamic_selection | 9 | paired | -0.19475 | -0.05427 |
| 7 | equal_weights | 9 | paired | -0.22345 | -0.07522 |
| 7 | exhaustive_selection | 9 | paired | -0.14243 | -0.04055 |
| 7 | forward_selection | 9 | paired | -0.14243 | -0.04055 |
| 7 | learned_weights | 9 | paired | -0.16891 | -0.03444 |
| 7 | stacking | 9 | paired | -0.01184 | +0.00194 |
| 7 | threshold | 9 | paired | -0.14243 | -0.04055 |
| 7 | top_k | 9 | paired | -0.14243 | -0.04055 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15807 | -0.03265 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14782 | -0.03478 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14782 | -0.03478 |
| linear_svm | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14782 | -0.03478 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19248 | -0.04510 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14782 | -0.03478 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00581 | -0.00461 |
| linear_svm | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20249 | -0.10285 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15203 | -0.03494 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14782 | -0.03478 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14782 | -0.03478 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21818 | -0.06181 |
| linear_svm | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14782 | -0.03478 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 48.8918 | – | backward_elimination 0.1081, best_party 0.0858, cost_aware 0.0818, diversity_selection 0.0802, dynamic_selection 0.2365, equal_weights 0.2169, exhaustive_selection 0.0776, forward_selection 0.0779, learned_weights 0.2200, stacking 0.2246, threshold 0.0784, top_k 0.0789 | – | – |
| 2 | – | – | 106.6304 | 0.1827 | – | – | – |
| 3 | – | – | 53.3745 | – | backward_elimination 0.0878, best_party 0.0779, cost_aware 0.0807, diversity_selection 0.1686, dynamic_selection 0.2433, equal_weights 0.2188, exhaustive_selection 0.0785, forward_selection 0.0776, learned_weights 0.2504, stacking 0.2633, threshold 0.0775, top_k 0.0771 | – | – |
| 4 | – | – | 0.0252 | 0.1526 | – | – | – |
| 5 | – | – | 0.0355 | 0.1629 | – | – | – |
| 6 | – | – | 0.0405 | 0.1586 | – | – | – |
| 7 | – | – | 46.4097 | – | backward_elimination 0.0916, best_party 0.0822, cost_aware 0.0790, diversity_selection 0.0778, dynamic_selection 0.2336, equal_weights 0.2261, exhaustive_selection 0.0798, forward_selection 0.0799, learned_weights 0.2176, stacking 0.2321, threshold 0.0788, top_k 0.0796 | – | – |
| 8 | – | – | 113.5148 | 0.1889 | – | – | – |
| 9 | – | – | 111.1255 | 0.1766 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
