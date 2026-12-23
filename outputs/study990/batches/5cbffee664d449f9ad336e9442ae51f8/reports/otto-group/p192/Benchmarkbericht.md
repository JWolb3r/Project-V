# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 2 | otto-group | knn | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49587 | 0.61765 |
| 3 | otto-group | knn | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65701 | 0.74685 |
| 3 | otto-group | knn | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56737 | 0.63704 |
| 3 | otto-group | knn | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65701 | 0.74685 |
| 3 | otto-group | knn | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65701 | 0.74685 |
| 3 | otto-group | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62169 | 0.73441 |
| 3 | otto-group | knn | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65701 | 0.74685 |
| 3 | otto-group | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65701 | 0.74685 |
| 3 | otto-group | knn | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65701 | 0.74685 |
| 3 | otto-group | knn | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65432 | 0.74685 |
| 3 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69276 | 0.76155 |
| 3 | otto-group | knn | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65701 | 0.74685 |
| 3 | otto-group | knn | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65701 | 0.74685 |
| 4 | otto-group | knn | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65295 | 0.74604 |
| 4 | otto-group | knn | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54901 | 0.64787 |
| 4 | otto-group | knn | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65295 | 0.74604 |
| 4 | otto-group | knn | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65295 | 0.74604 |
| 4 | otto-group | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61343 | 0.73618 |
| 4 | otto-group | knn | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65295 | 0.74604 |
| 4 | otto-group | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65295 | 0.74604 |
| 4 | otto-group | knn | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65295 | 0.74604 |
| 4 | otto-group | knn | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65262 | 0.74741 |
| 4 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69032 | 0.76188 |
| 4 | otto-group | knn | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65295 | 0.74604 |
| 4 | otto-group | knn | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65295 | 0.74604 |
| 5 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 6 | otto-group | knn | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65237 | 0.74685 |
| 6 | otto-group | knn | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57449 | 0.66467 |
| 6 | otto-group | knn | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65237 | 0.74685 |
| 6 | otto-group | knn | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65237 | 0.74685 |
| 6 | otto-group | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61803 | 0.73537 |
| 6 | otto-group | knn | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65237 | 0.74685 |
| 6 | otto-group | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65237 | 0.74685 |
| 6 | otto-group | knn | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65237 | 0.74685 |
| 6 | otto-group | knn | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65261 | 0.74200 |
| 6 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68740 | 0.75856 |
| 6 | otto-group | knn | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.63101 | 0.72422 |
| 6 | otto-group | knn | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65237 | 0.74685 |
| 7 | otto-group | knn | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51998 | 0.62726 |
| 8 | otto-group | knn | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.52379 | 0.64173 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.21168 | -0.14989 |
| 3 | backward_elimination | 9 | paired | -0.05054 | -0.02069 |
| 3 | best_party | 9 | paired | -0.14019 | -0.13049 |
| 3 | cost_aware | 9 | paired | -0.05054 | -0.02069 |
| 3 | diversity_selection | 9 | paired | -0.05054 | -0.02069 |
| 3 | dynamic_selection | 9 | paired | -0.08586 | -0.03313 |
| 3 | equal_weights | 9 | paired | -0.05054 | -0.02069 |
| 3 | exhaustive_selection | 9 | paired | -0.05054 | -0.02069 |
| 3 | forward_selection | 9 | paired | -0.05054 | -0.02069 |
| 3 | learned_weights | 9 | paired | -0.05323 | -0.02069 |
| 3 | stacking | 9 | paired | -0.01479 | -0.00598 |
| 3 | threshold | 9 | paired | -0.05054 | -0.02069 |
| 3 | top_k | 9 | paired | -0.05054 | -0.02069 |
| 4 | backward_elimination | 1 | paired | -0.05389 | -0.02125 |
| 4 | best_party | 1 | paired | -0.15784 | -0.11942 |
| 4 | cost_aware | 1 | paired | -0.05389 | -0.02125 |
| 4 | diversity_selection | 1 | paired | -0.05389 | -0.02125 |
| 4 | dynamic_selection | 1 | paired | -0.09342 | -0.03111 |
| 4 | equal_weights | 1 | paired | -0.05389 | -0.02125 |
| 4 | exhaustive_selection | 1 | paired | -0.05389 | -0.02125 |
| 4 | forward_selection | 1 | paired | -0.05389 | -0.02125 |
| 4 | learned_weights | 1 | paired | -0.05422 | -0.01988 |
| 4 | stacking | 1 | paired | -0.01653 | -0.00541 |
| 4 | threshold | 1 | paired | -0.05389 | -0.02125 |
| 4 | top_k | 1 | paired | -0.05389 | -0.02125 |
| 6 | backward_elimination | 5 | paired | -0.05576 | -0.02069 |
| 6 | best_party | 5 | paired | -0.13364 | -0.10286 |
| 6 | cost_aware | 5 | paired | -0.05576 | -0.02069 |
| 6 | diversity_selection | 5 | paired | -0.05576 | -0.02069 |
| 6 | dynamic_selection | 5 | paired | -0.09010 | -0.03216 |
| 6 | equal_weights | 5 | paired | -0.05576 | -0.02069 |
| 6 | exhaustive_selection | 5 | paired | -0.05576 | -0.02069 |
| 6 | forward_selection | 5 | paired | -0.05576 | -0.02069 |
| 6 | learned_weights | 5 | paired | -0.05552 | -0.02553 |
| 6 | stacking | 5 | paired | -0.02073 | -0.00897 |
| 6 | threshold | 5 | paired | -0.07712 | -0.04331 |
| 6 | top_k | 5 | paired | -0.05576 | -0.02069 |
| 7 | – | 5 | paired | -0.18815 | -0.14027 |
| 8 | – | 1 | paired | -0.18306 | -0.12557 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19430 | -0.13857 |
| knn | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05340 | -0.02087 |
| knn | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14389 | -0.11759 |
| knn | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05340 | -0.02087 |
| knn | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05340 | -0.02087 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05340 | -0.02087 |
| knn | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05340 | -0.02087 |
| knn | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01735 | -0.00679 |
| knn | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05340 | -0.02087 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08979 | -0.03213 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05340 | -0.02087 |
| knn | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06052 | -0.02842 |
| knn | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05432 | -0.02203 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3986 | 3.8692 | – | – | – |
| 2 | – | – | 0.0926 | 2.7030 | – | 1781760 | – |
| 3 | – | – | 0.5099 | – | backward_elimination 7.6479, best_party 2.5127, cost_aware 6.5192, diversity_selection 5.2033, dynamic_selection 6.2259, equal_weights 6.7507, exhaustive_selection 5.7898, forward_selection 7.3912, learned_weights 7.9230, stacking 8.5632, threshold 8.3705, top_k 6.1108 | 12124160 | – |
| 4 | – | – | 0.8178 | – | backward_elimination 8.7883, best_party 2.1882, cost_aware 6.8462, diversity_selection 8.4110, dynamic_selection 6.4718, equal_weights 8.2110, exhaustive_selection 8.0810, forward_selection 9.4382, learned_weights 8.9329, stacking 7.7028, threshold 9.4652, top_k 8.1189 | 10903552 | – |
| 5 | – | – | 0.6213 | 5.0875 | – | – | – |
| 6 | – | – | 0.7124 | – | backward_elimination 7.5952, best_party 3.0830, cost_aware 6.4053, diversity_selection 5.9920, dynamic_selection 6.0865, equal_weights 9.2762, exhaustive_selection 8.7668, forward_selection 7.3124, learned_weights 7.7922, stacking 7.1592, threshold 6.2705, top_k 9.0243 | 10997760 | – |
| 7 | – | – | 0.0701 | 3.3189 | – | 1585152 | – |
| 8 | – | – | 0.0980 | 2.3119 | – | 1503232 | – |
| 9 | – | – | 0.3480 | 4.7402 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
