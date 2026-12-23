# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60618 | 0.71970 |
| 1 | otto-group | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60618 | 0.71970 |
| 1 | otto-group | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60618 | 0.71970 |
| 1 | otto-group | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60115 | 0.74176 |
| 1 | otto-group | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.57959 | 0.72972 |
| 1 | otto-group | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60115 | 0.74176 |
| 1 | otto-group | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60618 | 0.71970 |
| 1 | otto-group | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60618 | 0.71970 |
| 1 | otto-group | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60187 | 0.72584 |
| 1 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65881 | 0.75065 |
| 1 | otto-group | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60618 | 0.71970 |
| 1 | otto-group | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60618 | 0.71970 |
| 2 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 3 | otto-group | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58538 | 0.71283 |
| 4 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 5 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 6 | otto-group | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60618 | 0.71970 |
| 7 | otto-group | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.22526 | 0.53822 |
| 7 | otto-group | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.22523 | 0.53895 |
| 7 | otto-group | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.22523 | 0.53895 |
| 7 | otto-group | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.22526 | 0.53822 |
| 7 | otto-group | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.22523 | 0.53895 |
| 7 | otto-group | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.22526 | 0.53822 |
| 7 | otto-group | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.22526 | 0.53822 |
| 7 | otto-group | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.22526 | 0.53822 |
| 7 | otto-group | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.22507 | 0.53854 |
| 7 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.22724 | 0.53895 |
| 7 | otto-group | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.22523 | 0.53895 |
| 7 | otto-group | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.22526 | 0.53822 |
| 8 | otto-group | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.04593 | 0.26050 |
| 9 | otto-group | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59628 | 0.73764 |
| 9 | otto-group | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58538 | 0.71283 |
| 9 | otto-group | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58538 | 0.71283 |
| 9 | otto-group | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59628 | 0.73764 |
| 9 | otto-group | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58524 | 0.72964 |
| 9 | otto-group | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59628 | 0.73764 |
| 9 | otto-group | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59628 | 0.73764 |
| 9 | otto-group | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59628 | 0.73764 |
| 9 | otto-group | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59432 | 0.72487 |
| 9 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66073 | 0.75000 |
| 9 | otto-group | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58538 | 0.71283 |
| 9 | otto-group | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59628 | 0.73764 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.14064 | +0.03693 |
| 1 | best_party | 2 | paired | +0.14064 | +0.03693 |
| 1 | cost_aware | 2 | paired | +0.14064 | +0.03693 |
| 1 | diversity_selection | 2 | paired | +0.13561 | +0.05899 |
| 1 | dynamic_selection | 2 | paired | +0.11405 | +0.04695 |
| 1 | equal_weights | 2 | paired | +0.13561 | +0.05899 |
| 1 | exhaustive_selection | 2 | paired | +0.14064 | +0.03693 |
| 1 | forward_selection | 2 | paired | +0.14064 | +0.03693 |
| 1 | learned_weights | 2 | paired | +0.13633 | +0.04307 |
| 1 | stacking | 2 | paired | +0.19326 | +0.06787 |
| 1 | threshold | 2 | paired | +0.14064 | +0.03693 |
| 1 | top_k | 2 | paired | +0.14064 | +0.03693 |
| 3 | – | 4 | paired | +0.06674 | +0.00436 |
| 6 | – | 2 | paired | +0.14064 | +0.03693 |
| 7 | backward_elimination | 5 | paired | +0.17933 | +0.27771 |
| 7 | best_party | 5 | paired | +0.17930 | +0.27844 |
| 7 | cost_aware | 5 | paired | +0.17930 | +0.27844 |
| 7 | diversity_selection | 5 | paired | +0.17933 | +0.27771 |
| 7 | dynamic_selection | 5 | paired | +0.17930 | +0.27844 |
| 7 | equal_weights | 5 | paired | +0.17933 | +0.27771 |
| 7 | exhaustive_selection | 5 | paired | +0.17933 | +0.27771 |
| 7 | forward_selection | 5 | paired | +0.17933 | +0.27771 |
| 7 | learned_weights | 5 | paired | +0.17914 | +0.27804 |
| 7 | stacking | 5 | paired | +0.18131 | +0.27844 |
| 7 | threshold | 5 | paired | +0.17930 | +0.27844 |
| 7 | top_k | 5 | paired | +0.17933 | +0.27771 |
| 8 | – | 5 | paired | -0.00000 | +0.00000 |
| 9 | backward_elimination | 4 | paired | +0.07764 | +0.02917 |
| 9 | best_party | 4 | paired | +0.06674 | +0.00436 |
| 9 | cost_aware | 4 | paired | +0.06674 | +0.00436 |
| 9 | diversity_selection | 4 | paired | +0.07764 | +0.02917 |
| 9 | dynamic_selection | 4 | paired | +0.06660 | +0.02117 |
| 9 | equal_weights | 4 | paired | +0.07764 | +0.02917 |
| 9 | exhaustive_selection | 4 | paired | +0.07764 | +0.02917 |
| 9 | forward_selection | 4 | paired | +0.07764 | +0.02917 |
| 9 | learned_weights | 4 | paired | +0.07569 | +0.01640 |
| 9 | stacking | 4 | paired | +0.14210 | +0.04153 |
| 9 | threshold | 4 | paired | +0.06674 | +0.00436 |
| 9 | top_k | 4 | paired | +0.07764 | +0.02917 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.12889 | +0.10658 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.13254 | +0.11460 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.13254 | +0.11460 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.17222 | +0.12928 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.13086 | +0.12196 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.12889 | +0.10658 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.06913 | +0.01376 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.13254 | +0.11460 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.11998 | +0.11552 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.13086 | +0.12196 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.12889 | +0.10658 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.13254 | +0.11460 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.13039 | +0.11250 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 121.1950 | – | backward_elimination 0.1301, best_party 0.1189, cost_aware 0.0928, diversity_selection 0.1109, dynamic_selection 0.2168, equal_weights 0.1682, exhaustive_selection 0.0592, forward_selection 0.1000, learned_weights 0.2054, stacking 0.2043, threshold 0.1348, top_k 0.0941 | 12189696 | – |
| 2 | – | – | 80.8198 | 0.1294 | – | – | – |
| 3 | – | – | 0.0209 | 0.0804 | – | 1224704 | – |
| 4 | – | – | 61.8756 | 0.1573 | – | – | – |
| 5 | – | – | 1.3560 | 0.1629 | – | – | – |
| 6 | – | – | 0.0336 | 0.0870 | – | 1552384 | – |
| 7 | – | – | 69.4211 | – | backward_elimination 0.1909, best_party 0.0917, cost_aware 0.1627, diversity_selection 0.2733, dynamic_selection 0.2650, equal_weights 0.1945, exhaustive_selection 0.1281, forward_selection 0.1105, learned_weights 0.1386, stacking 0.1183, threshold 0.1158, top_k 0.2487 | 10850304 | – |
| 8 | – | – | 0.0539 | 0.0904 | – | 1396736 | – |
| 9 | – | – | 109.7575 | – | backward_elimination 0.1697, best_party 0.0702, cost_aware 0.0819, diversity_selection 0.1218, dynamic_selection 0.2690, equal_weights 0.2143, exhaustive_selection 0.1905, forward_selection 0.1744, learned_weights 0.1489, stacking 0.2678, threshold 0.1369, top_k 0.2280 | 10960896 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
