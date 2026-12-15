# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.64943 | 0.78233 |
| 2 | forest-cover-type | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60965 | 0.75904 |
| 3 | forest-cover-type | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59558 | 0.75363 |
| 4 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.64956 | 0.78485 |
| 5 | forest-cover-type | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60952 | 0.77047 |
| 6 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60952 | 0.77047 |
| 6 | forest-cover-type | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60952 | 0.77047 |
| 6 | forest-cover-type | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60952 | 0.77047 |
| 6 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60952 | 0.77047 |
| 6 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64678 | 0.77531 |
| 6 | forest-cover-type | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54199 | 0.76500 |
| 6 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60952 | 0.77047 |
| 6 | forest-cover-type | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60952 | 0.77047 |
| 6 | forest-cover-type | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60952 | 0.77047 |
| 6 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72240 | 0.78618 |
| 6 | forest-cover-type | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60952 | 0.77047 |
| 6 | forest-cover-type | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60952 | 0.77047 |
| 7 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60965 | 0.75904 |
| 7 | forest-cover-type | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60965 | 0.75904 |
| 7 | forest-cover-type | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60965 | 0.75904 |
| 7 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60965 | 0.75904 |
| 7 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62078 | 0.77221 |
| 7 | forest-cover-type | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.56890 | 0.77118 |
| 7 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60965 | 0.75904 |
| 7 | forest-cover-type | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60965 | 0.75904 |
| 7 | forest-cover-type | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60965 | 0.75904 |
| 7 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.73189 | 0.79145 |
| 7 | forest-cover-type | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60965 | 0.75904 |
| 7 | forest-cover-type | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60965 | 0.75904 |
| 8 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65320 | 0.77863 |
| 9 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59558 | 0.75363 |
| 9 | forest-cover-type | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59558 | 0.75363 |
| 9 | forest-cover-type | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59558 | 0.75363 |
| 9 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59558 | 0.75363 |
| 9 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62944 | 0.77134 |
| 9 | forest-cover-type | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.55737 | 0.76771 |
| 9 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59558 | 0.75363 |
| 9 | forest-cover-type | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59558 | 0.75363 |
| 9 | forest-cover-type | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59558 | 0.75363 |
| 9 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.73553 | 0.78877 |
| 9 | forest-cover-type | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59558 | 0.75363 |
| 9 | forest-cover-type | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59558 | 0.75363 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.03991 | -0.02581 |
| 3 | – | 8 | paired | -0.05762 | -0.02500 |
| 5 | – | 1 | paired | -0.03991 | -0.01186 |
| 6 | backward_elimination | 1 | paired | -0.03991 | -0.01186 |
| 6 | best_party | 1 | paired | -0.03991 | -0.01186 |
| 6 | cost_aware | 1 | paired | -0.03991 | -0.01186 |
| 6 | diversity_selection | 1 | paired | -0.03991 | -0.01186 |
| 6 | dynamic_selection | 1 | paired | -0.00265 | -0.00702 |
| 6 | equal_weights | 1 | paired | -0.10743 | -0.01733 |
| 6 | exhaustive_selection | 1 | paired | -0.03991 | -0.01186 |
| 6 | forward_selection | 1 | paired | -0.03991 | -0.01186 |
| 6 | learned_weights | 1 | paired | -0.03991 | -0.01186 |
| 6 | stacking | 1 | paired | +0.07298 | +0.00385 |
| 6 | threshold | 1 | paired | -0.03991 | -0.01186 |
| 6 | top_k | 1 | paired | -0.03991 | -0.01186 |
| 7 | backward_elimination | 4 | paired | -0.03991 | -0.02581 |
| 7 | best_party | 4 | paired | -0.03991 | -0.02581 |
| 7 | cost_aware | 4 | paired | -0.03991 | -0.02581 |
| 7 | diversity_selection | 4 | paired | -0.03991 | -0.02581 |
| 7 | dynamic_selection | 4 | paired | -0.02878 | -0.01264 |
| 7 | equal_weights | 4 | paired | -0.08066 | -0.01367 |
| 7 | exhaustive_selection | 4 | paired | -0.03991 | -0.02581 |
| 7 | forward_selection | 4 | paired | -0.03991 | -0.02581 |
| 7 | learned_weights | 4 | paired | -0.03991 | -0.02581 |
| 7 | stacking | 4 | paired | +0.08233 | +0.00660 |
| 7 | threshold | 4 | paired | -0.03991 | -0.02581 |
| 7 | top_k | 4 | paired | -0.03991 | -0.02581 |
| 9 | backward_elimination | 8 | paired | -0.05762 | -0.02500 |
| 9 | best_party | 8 | paired | -0.05762 | -0.02500 |
| 9 | cost_aware | 8 | paired | -0.05762 | -0.02500 |
| 9 | diversity_selection | 8 | paired | -0.05762 | -0.02500 |
| 9 | dynamic_selection | 8 | paired | -0.02377 | -0.00729 |
| 9 | equal_weights | 8 | paired | -0.09583 | -0.01092 |
| 9 | exhaustive_selection | 8 | paired | -0.05762 | -0.02500 |
| 9 | forward_selection | 8 | paired | -0.05762 | -0.02500 |
| 9 | learned_weights | 8 | paired | -0.05762 | -0.02500 |
| 9 | stacking | 8 | paired | +0.08233 | +0.01014 |
| 9 | threshold | 8 | paired | -0.05762 | -0.02500 |
| 9 | top_k | 8 | paired | -0.05762 | -0.02500 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.09464 | -0.01398 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01840 | -0.00898 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.07921 | +0.00686 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 55.7021 | 2.4159 | – | – | – |
| 2 | – | – | 0.4003 | 2.5666 | – | 14016512 | – |
| 3 | – | – | 0.5146 | 2.2702 | – | 19640320 | – |
| 4 | – | – | 56.0953 | 2.4617 | – | – | – |
| 5 | – | – | 0.3567 | 1.8667 | – | 16793600 | – |
| 6 | – | – | 80.5729 | – | backward_elimination 1.4160, best_party 1.2989, cost_aware 1.2622, diversity_selection 1.3465, dynamic_selection 2.4270, equal_weights 2.3731, exhaustive_selection 1.3546, forward_selection 1.2847, learned_weights 2.4071, stacking 2.3811, threshold 1.2680, top_k 1.2787 | 18120704 | – |
| 7 | – | – | 82.6118 | – | backward_elimination 1.2888, best_party 1.3307, cost_aware 1.3769, diversity_selection 1.2980, dynamic_selection 2.4357, equal_weights 2.3820, exhaustive_selection 1.1840, forward_selection 1.2188, learned_weights 2.2112, stacking 2.3282, threshold 1.1983, top_k 1.1755 | 20566016 | – |
| 8 | – | – | 58.9988 | 2.6673 | – | – | – |
| 9 | – | – | 86.2014 | – | backward_elimination 1.2539, best_party 1.2138, cost_aware 1.2593, diversity_selection 1.2107, dynamic_selection 2.3277, equal_weights 2.3268, exhaustive_selection 1.2139, forward_selection 1.2250, learned_weights 2.4612, stacking 2.2458, threshold 1.2665, top_k 1.1733 | 24997888 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
