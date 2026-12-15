# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.64943 | 0.78233 |
| 2 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59558 | 0.75363 |
| 2 | forest-cover-type | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59558 | 0.75363 |
| 2 | forest-cover-type | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59558 | 0.75363 |
| 2 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59558 | 0.75363 |
| 2 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62944 | 0.77134 |
| 2 | forest-cover-type | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55737 | 0.76771 |
| 2 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59558 | 0.75363 |
| 2 | forest-cover-type | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59558 | 0.75363 |
| 2 | forest-cover-type | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59558 | 0.75363 |
| 2 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.73553 | 0.78877 |
| 2 | forest-cover-type | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59558 | 0.75363 |
| 2 | forest-cover-type | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59558 | 0.75363 |
| 3 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60965 | 0.75904 |
| 3 | forest-cover-type | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60965 | 0.75904 |
| 3 | forest-cover-type | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60965 | 0.75904 |
| 3 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60965 | 0.75904 |
| 3 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62078 | 0.77221 |
| 3 | forest-cover-type | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56890 | 0.77118 |
| 3 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60965 | 0.75904 |
| 3 | forest-cover-type | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60965 | 0.75904 |
| 3 | forest-cover-type | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60965 | 0.75904 |
| 3 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.73189 | 0.79145 |
| 3 | forest-cover-type | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60965 | 0.75904 |
| 3 | forest-cover-type | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60965 | 0.75904 |
| 4 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.64956 | 0.78485 |
| 5 | forest-cover-type | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60965 | 0.75904 |
| 6 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60952 | 0.77047 |
| 6 | forest-cover-type | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60952 | 0.77047 |
| 6 | forest-cover-type | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60952 | 0.77047 |
| 6 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60952 | 0.77047 |
| 6 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.64678 | 0.77531 |
| 6 | forest-cover-type | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54199 | 0.76500 |
| 6 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60952 | 0.77047 |
| 6 | forest-cover-type | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60952 | 0.77047 |
| 6 | forest-cover-type | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60952 | 0.77047 |
| 6 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72240 | 0.78618 |
| 6 | forest-cover-type | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60952 | 0.77047 |
| 6 | forest-cover-type | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60952 | 0.77047 |
| 7 | forest-cover-type | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59558 | 0.75363 |
| 8 | forest-cover-type | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60952 | 0.77047 |
| 9 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65320 | 0.77863 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.05762 | -0.02500 |
| 2 | best_party | 9 | paired | -0.05762 | -0.02500 |
| 2 | cost_aware | 9 | paired | -0.05762 | -0.02500 |
| 2 | diversity_selection | 9 | paired | -0.05762 | -0.02500 |
| 2 | dynamic_selection | 9 | paired | -0.02377 | -0.00729 |
| 2 | equal_weights | 9 | paired | -0.09583 | -0.01092 |
| 2 | exhaustive_selection | 9 | paired | -0.05762 | -0.02500 |
| 2 | forward_selection | 9 | paired | -0.05762 | -0.02500 |
| 2 | learned_weights | 9 | paired | -0.05762 | -0.02500 |
| 2 | stacking | 9 | paired | +0.08233 | +0.01014 |
| 2 | threshold | 9 | paired | -0.05762 | -0.02500 |
| 2 | top_k | 9 | paired | -0.05762 | -0.02500 |
| 3 | backward_elimination | 4 | paired | -0.03991 | -0.02581 |
| 3 | best_party | 4 | paired | -0.03991 | -0.02581 |
| 3 | cost_aware | 4 | paired | -0.03991 | -0.02581 |
| 3 | diversity_selection | 4 | paired | -0.03991 | -0.02581 |
| 3 | dynamic_selection | 4 | paired | -0.02878 | -0.01264 |
| 3 | equal_weights | 4 | paired | -0.08066 | -0.01367 |
| 3 | exhaustive_selection | 4 | paired | -0.03991 | -0.02581 |
| 3 | forward_selection | 4 | paired | -0.03991 | -0.02581 |
| 3 | learned_weights | 4 | paired | -0.03991 | -0.02581 |
| 3 | stacking | 4 | paired | +0.08233 | +0.00660 |
| 3 | threshold | 4 | paired | -0.03991 | -0.02581 |
| 3 | top_k | 4 | paired | -0.03991 | -0.02581 |
| 5 | – | 4 | paired | -0.03991 | -0.02581 |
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
| 7 | – | 9 | paired | -0.05762 | -0.02500 |
| 8 | – | 1 | paired | -0.03991 | -0.01186 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.09464 | -0.01398 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.07921 | +0.00686 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04581 | -0.02089 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01840 | -0.00898 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 56.2654 | 2.6443 | – | – | – |
| 2 | – | – | 86.2026 | – | backward_elimination 1.4696, best_party 1.3497, cost_aware 1.2987, diversity_selection 1.4226, dynamic_selection 2.5359, equal_weights 2.6162, exhaustive_selection 1.3276, forward_selection 1.2932, learned_weights 2.5471, stacking 2.4710, threshold 1.3520, top_k 1.3133 | 24907776 | – |
| 3 | – | – | 84.1890 | – | backward_elimination 1.2946, best_party 1.2735, cost_aware 1.2644, diversity_selection 1.2531, dynamic_selection 2.5587, equal_weights 2.4662, exhaustive_selection 1.2587, forward_selection 1.3040, learned_weights 2.2408, stacking 2.3003, threshold 1.1647, top_k 1.1922 | 20660224 | – |
| 4 | – | – | 56.7210 | 2.3352 | – | – | – |
| 5 | – | – | 0.4719 | 2.2550 | – | 20426752 | – |
| 6 | – | – | 84.7607 | – | backward_elimination 1.2452, best_party 1.2191, cost_aware 1.1926, diversity_selection 1.1754, dynamic_selection 2.2791, equal_weights 2.2220, exhaustive_selection 1.2137, forward_selection 1.1937, learned_weights 2.2158, stacking 2.2783, threshold 1.2311, top_k 1.1365 | 18317312 | – |
| 7 | – | – | 0.5533 | 2.2918 | – | 18878464 | – |
| 8 | – | – | 0.3981 | 1.9570 | – | 13312000 | – |
| 9 | – | – | 59.9951 | 2.5301 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
