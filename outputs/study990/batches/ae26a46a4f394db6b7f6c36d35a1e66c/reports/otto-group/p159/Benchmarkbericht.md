# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60618 | 0.71970 |
| 1 | otto-group | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60618 | 0.71970 |
| 1 | otto-group | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60618 | 0.71970 |
| 1 | otto-group | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60115 | 0.74176 |
| 1 | otto-group | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.57959 | 0.72972 |
| 1 | otto-group | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60115 | 0.74176 |
| 1 | otto-group | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60618 | 0.71970 |
| 1 | otto-group | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60618 | 0.71970 |
| 1 | otto-group | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60187 | 0.72584 |
| 1 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65881 | 0.75065 |
| 1 | otto-group | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60618 | 0.71970 |
| 1 | otto-group | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60618 | 0.71970 |
| 2 | otto-group | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59628 | 0.73764 |
| 2 | otto-group | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58538 | 0.71283 |
| 2 | otto-group | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58538 | 0.71283 |
| 2 | otto-group | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59628 | 0.73764 |
| 2 | otto-group | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58524 | 0.72964 |
| 2 | otto-group | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59628 | 0.73764 |
| 2 | otto-group | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59628 | 0.73764 |
| 2 | otto-group | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59628 | 0.73764 |
| 2 | otto-group | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59432 | 0.72487 |
| 2 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66073 | 0.75000 |
| 2 | otto-group | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58538 | 0.71283 |
| 2 | otto-group | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59628 | 0.73764 |
| 3 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 4 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 5 | otto-group | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04593 | 0.26050 |
| 6 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 7 | otto-group | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60618 | 0.71970 |
| 8 | otto-group | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58538 | 0.71283 |
| 9 | otto-group | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22526 | 0.53822 |
| 9 | otto-group | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22523 | 0.53895 |
| 9 | otto-group | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22523 | 0.53895 |
| 9 | otto-group | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22526 | 0.53822 |
| 9 | otto-group | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22523 | 0.53895 |
| 9 | otto-group | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22526 | 0.53822 |
| 9 | otto-group | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22526 | 0.53822 |
| 9 | otto-group | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22526 | 0.53822 |
| 9 | otto-group | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22507 | 0.53854 |
| 9 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22724 | 0.53895 |
| 9 | otto-group | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22523 | 0.53895 |
| 9 | otto-group | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22526 | 0.53822 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.14064 | +0.03693 |
| 1 | best_party | 3 | paired | +0.14064 | +0.03693 |
| 1 | cost_aware | 3 | paired | +0.14064 | +0.03693 |
| 1 | diversity_selection | 3 | paired | +0.13561 | +0.05899 |
| 1 | dynamic_selection | 3 | paired | +0.11405 | +0.04695 |
| 1 | equal_weights | 3 | paired | +0.13561 | +0.05899 |
| 1 | exhaustive_selection | 3 | paired | +0.14064 | +0.03693 |
| 1 | forward_selection | 3 | paired | +0.14064 | +0.03693 |
| 1 | learned_weights | 3 | paired | +0.13633 | +0.04307 |
| 1 | stacking | 3 | paired | +0.19326 | +0.06787 |
| 1 | threshold | 3 | paired | +0.14064 | +0.03693 |
| 1 | top_k | 3 | paired | +0.14064 | +0.03693 |
| 2 | backward_elimination | 4 | paired | +0.07764 | +0.02917 |
| 2 | best_party | 4 | paired | +0.06674 | +0.00436 |
| 2 | cost_aware | 4 | paired | +0.06674 | +0.00436 |
| 2 | diversity_selection | 4 | paired | +0.07764 | +0.02917 |
| 2 | dynamic_selection | 4 | paired | +0.06660 | +0.02117 |
| 2 | equal_weights | 4 | paired | +0.07764 | +0.02917 |
| 2 | exhaustive_selection | 4 | paired | +0.07764 | +0.02917 |
| 2 | forward_selection | 4 | paired | +0.07764 | +0.02917 |
| 2 | learned_weights | 4 | paired | +0.07569 | +0.01640 |
| 2 | stacking | 4 | paired | +0.14210 | +0.04153 |
| 2 | threshold | 4 | paired | +0.06674 | +0.00436 |
| 2 | top_k | 4 | paired | +0.07764 | +0.02917 |
| 5 | – | 6 | paired | -0.00000 | +0.00000 |
| 7 | – | 3 | paired | +0.14064 | +0.03693 |
| 8 | – | 4 | paired | +0.06674 | +0.00436 |
| 9 | backward_elimination | 6 | paired | +0.17933 | +0.27771 |
| 9 | best_party | 6 | paired | +0.17930 | +0.27844 |
| 9 | cost_aware | 6 | paired | +0.17930 | +0.27844 |
| 9 | diversity_selection | 6 | paired | +0.17933 | +0.27771 |
| 9 | dynamic_selection | 6 | paired | +0.17930 | +0.27844 |
| 9 | equal_weights | 6 | paired | +0.17933 | +0.27771 |
| 9 | exhaustive_selection | 6 | paired | +0.17933 | +0.27771 |
| 9 | forward_selection | 6 | paired | +0.17933 | +0.27771 |
| 9 | learned_weights | 6 | paired | +0.17914 | +0.27804 |
| 9 | stacking | 6 | paired | +0.18131 | +0.27844 |
| 9 | threshold | 6 | paired | +0.17930 | +0.27844 |
| 9 | top_k | 6 | paired | +0.17933 | +0.27771 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.13039 | +0.11250 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.12889 | +0.10658 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.13086 | +0.12196 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.13086 | +0.12196 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.12889 | +0.10658 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.13254 | +0.11460 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.13254 | +0.11460 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.11998 | +0.11552 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.13254 | +0.11460 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.12889 | +0.10658 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.17222 | +0.12928 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.06913 | +0.01376 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.13254 | +0.11460 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 144.6283 | – | backward_elimination 0.1606, best_party 0.0650, cost_aware 0.0601, diversity_selection 0.1097, dynamic_selection 0.1218, equal_weights 0.1404, exhaustive_selection 0.0802, forward_selection 0.0716, learned_weights 0.1493, stacking 0.1669, threshold 0.1233, top_k 0.1069 | 11640832 | – |
| 2 | – | – | 109.6709 | – | backward_elimination 0.1446, best_party 0.0639, cost_aware 0.0621, diversity_selection 0.1496, dynamic_selection 0.1765, equal_weights 0.1172, exhaustive_selection 0.1270, forward_selection 0.1256, learned_weights 0.1224, stacking 0.1245, threshold 0.0626, top_k 0.1259 | 10809344 | – |
| 3 | – | – | 87.3527 | 0.1323 | – | – | – |
| 4 | – | – | 63.9218 | 0.1242 | – | – | – |
| 5 | – | – | 0.0411 | 0.1544 | – | 1413120 | – |
| 6 | – | – | 1.5265 | 0.1245 | – | – | – |
| 7 | – | – | 0.0497 | 0.1144 | – | 1605632 | – |
| 8 | – | – | 0.0413 | 0.0914 | – | 1499136 | – |
| 9 | – | – | 58.4644 | – | backward_elimination 0.3197, best_party 0.0900, cost_aware 0.1289, diversity_selection 0.3526, dynamic_selection 0.1992, equal_weights 0.1281, exhaustive_selection 0.1907, forward_selection 0.1961, learned_weights 0.2144, stacking 0.1835, threshold 0.1043, top_k 0.1905 | 10895360 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
