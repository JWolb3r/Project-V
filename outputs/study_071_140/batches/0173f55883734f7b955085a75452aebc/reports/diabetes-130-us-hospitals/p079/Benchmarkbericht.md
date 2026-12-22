# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33751 | 0.57379 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33751 | 0.57379 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33751 | 0.57379 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33751 | 0.57379 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23876 | 0.54125 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23428 | 0.53964 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33751 | 0.57379 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33751 | 0.57379 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33751 | 0.57379 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39072 | 0.58881 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33751 | 0.57379 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33751 | 0.57379 |
| 2 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33751 | 0.57379 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33493 | 0.57520 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34358 | 0.57885 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34358 | 0.57885 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34358 | 0.57885 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34358 | 0.57885 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.24115 | 0.54563 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23773 | 0.54444 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34358 | 0.57885 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34358 | 0.57885 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34358 | 0.57885 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38508 | 0.58600 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34358 | 0.57885 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34358 | 0.57885 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34358 | 0.57885 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33493 | 0.57520 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33493 | 0.57520 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33493 | 0.57520 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33493 | 0.57520 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23953 | 0.54441 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23923 | 0.54426 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33493 | 0.57520 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33493 | 0.57520 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33493 | 0.57520 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38808 | 0.58978 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33493 | 0.57520 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33493 | 0.57520 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.03110 | +0.00925 |
| 1 | best_party | 9 | paired | +0.03110 | +0.00925 |
| 1 | cost_aware | 9 | paired | +0.03110 | +0.00925 |
| 1 | diversity_selection | 9 | paired | +0.03110 | +0.00925 |
| 1 | dynamic_selection | 9 | paired | -0.06764 | -0.02329 |
| 1 | equal_weights | 9 | paired | -0.07212 | -0.02491 |
| 1 | exhaustive_selection | 9 | paired | +0.03110 | +0.00925 |
| 1 | forward_selection | 9 | paired | +0.03110 | +0.00925 |
| 1 | learned_weights | 9 | paired | +0.03110 | +0.00925 |
| 1 | stacking | 9 | paired | +0.08432 | +0.02427 |
| 1 | threshold | 9 | paired | +0.03110 | +0.00925 |
| 1 | top_k | 9 | paired | +0.03110 | +0.00925 |
| 2 | – | 9 | paired | +0.03110 | +0.00925 |
| 4 | – | 3 | paired | +0.03862 | +0.01335 |
| 5 | backward_elimination | 6 | paired | +0.03114 | +0.00888 |
| 5 | best_party | 6 | paired | +0.03114 | +0.00888 |
| 5 | cost_aware | 6 | paired | +0.03114 | +0.00888 |
| 5 | diversity_selection | 6 | paired | +0.03114 | +0.00888 |
| 5 | dynamic_selection | 6 | paired | -0.07129 | -0.02433 |
| 5 | equal_weights | 6 | paired | -0.07471 | -0.02552 |
| 5 | exhaustive_selection | 6 | paired | +0.03114 | +0.00888 |
| 5 | forward_selection | 6 | paired | +0.03114 | +0.00888 |
| 5 | learned_weights | 6 | paired | +0.03114 | +0.00888 |
| 5 | stacking | 6 | paired | +0.07264 | +0.01604 |
| 5 | threshold | 6 | paired | +0.03114 | +0.00888 |
| 5 | top_k | 6 | paired | +0.03114 | +0.00888 |
| 7 | – | 6 | paired | +0.03114 | +0.00888 |
| 8 | backward_elimination | 3 | paired | +0.03862 | +0.01335 |
| 8 | best_party | 3 | paired | +0.03862 | +0.01335 |
| 8 | cost_aware | 3 | paired | +0.03862 | +0.01335 |
| 8 | diversity_selection | 3 | paired | +0.03862 | +0.01335 |
| 8 | dynamic_selection | 3 | paired | -0.05677 | -0.01744 |
| 8 | equal_weights | 3 | paired | -0.05707 | -0.01759 |
| 8 | exhaustive_selection | 3 | paired | +0.03862 | +0.01335 |
| 8 | forward_selection | 3 | paired | +0.03862 | +0.01335 |
| 8 | learned_weights | 3 | paired | +0.03862 | +0.01335 |
| 8 | stacking | 3 | paired | +0.09177 | +0.02793 |
| 8 | threshold | 3 | paired | +0.03862 | +0.01335 |
| 8 | top_k | 3 | paired | +0.03862 | +0.01335 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03362 | +0.01049 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.08291 | +0.02275 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03362 | +0.01049 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06523 | -0.02169 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03362 | +0.01049 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06797 | -0.02267 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03362 | +0.01049 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03362 | +0.01049 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03362 | +0.01049 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03362 | +0.01049 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03362 | +0.01049 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03362 | +0.01049 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03362 | +0.01049 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.6497 | – | backward_elimination 0.3375, best_party 0.2915, cost_aware 0.2790, diversity_selection 0.2737, dynamic_selection 0.7549, equal_weights 0.7764, exhaustive_selection 0.2688, forward_selection 0.2729, learned_weights 0.7149, stacking 0.7258, threshold 0.2693, top_k 0.2933 | – | – |
| 2 | – | – | 0.0484 | 0.3045 | – | – | – |
| 3 | – | – | 7.7281 | 0.4305 | – | – | – |
| 4 | – | – | 0.0593 | 0.3347 | – | – | – |
| 5 | – | – | 11.2058 | – | backward_elimination 0.2754, best_party 0.2734, cost_aware 0.2744, diversity_selection 0.2685, dynamic_selection 0.8588, equal_weights 0.8044, exhaustive_selection 0.2842, forward_selection 0.2686, learned_weights 0.7621, stacking 0.8414, threshold 0.2837, top_k 0.3138 | – | – |
| 6 | – | – | 8.8919 | 0.4972 | – | – | – |
| 7 | – | – | 0.0554 | 0.3090 | – | – | – |
| 8 | – | – | 10.6388 | – | backward_elimination 0.3869, best_party 0.4023, cost_aware 0.3561, diversity_selection 0.3124, dynamic_selection 0.7616, equal_weights 0.7322, exhaustive_selection 0.2817, forward_selection 0.2913, learned_weights 0.7483, stacking 0.8507, threshold 0.3548, top_k 0.3240 | – | – |
| 9 | – | – | 9.1285 | 0.4199 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
