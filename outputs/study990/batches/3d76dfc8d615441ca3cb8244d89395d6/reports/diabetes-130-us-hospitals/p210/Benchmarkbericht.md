# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37423 | 0.53097 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37423 | 0.53097 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37423 | 0.53097 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37423 | 0.53097 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.36621 | 0.54662 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32606 | 0.54563 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34848 | 0.53808 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37423 | 0.53097 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37423 | 0.53097 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35668 | 0.54410 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32732 | 0.56103 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34933 | 0.53897 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37423 | 0.53097 |
| 3 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.38305 | 0.56131 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.38305 | 0.56131 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.38305 | 0.56131 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37625 | 0.54924 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33076 | 0.54116 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35125 | 0.52983 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.38305 | 0.56131 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.38305 | 0.56131 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37029 | 0.54471 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35455 | 0.56840 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37625 | 0.54924 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.38305 | 0.56131 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37087 | 0.53469 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37087 | 0.53469 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37087 | 0.53469 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.36251 | 0.52574 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29774 | 0.53998 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33486 | 0.54106 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37087 | 0.53469 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37087 | 0.53469 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34810 | 0.54370 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32867 | 0.55490 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35988 | 0.53161 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37087 | 0.53469 |
| 6 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 7 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35249 | 0.51308 |
| 8 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 9 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37087 | 0.53469 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | +0.00311 | -0.00849 |
| 2 | backward_elimination | 8 | paired | +0.00311 | -0.00849 |
| 2 | best_party | 8 | paired | +0.00311 | -0.00849 |
| 2 | cost_aware | 8 | paired | +0.00311 | -0.00849 |
| 2 | diversity_selection | 8 | paired | -0.00491 | +0.00716 |
| 2 | dynamic_selection | 8 | paired | -0.04505 | +0.00617 |
| 2 | equal_weights | 8 | paired | -0.02264 | -0.00138 |
| 2 | exhaustive_selection | 8 | paired | +0.00311 | -0.00849 |
| 2 | forward_selection | 8 | paired | +0.00311 | -0.00849 |
| 2 | learned_weights | 8 | paired | -0.01443 | +0.00464 |
| 2 | stacking | 8 | paired | -0.04380 | +0.02157 |
| 2 | threshold | 8 | paired | -0.02179 | -0.00049 |
| 2 | top_k | 8 | paired | +0.00311 | -0.00849 |
| 4 | backward_elimination | 6 | paired | +0.01561 | +0.02641 |
| 4 | best_party | 6 | paired | +0.01561 | +0.02641 |
| 4 | cost_aware | 6 | paired | +0.01561 | +0.02641 |
| 4 | diversity_selection | 6 | paired | +0.00881 | +0.01434 |
| 4 | dynamic_selection | 6 | paired | -0.03669 | +0.00626 |
| 4 | equal_weights | 6 | paired | -0.01620 | -0.00507 |
| 4 | exhaustive_selection | 6 | paired | +0.01561 | +0.02641 |
| 4 | forward_selection | 6 | paired | +0.01561 | +0.02641 |
| 4 | learned_weights | 6 | paired | +0.00285 | +0.00980 |
| 4 | stacking | 6 | paired | -0.01290 | +0.03350 |
| 4 | threshold | 6 | paired | +0.00881 | +0.01434 |
| 4 | top_k | 6 | paired | +0.01561 | +0.02641 |
| 5 | backward_elimination | 3 | paired | +0.00303 | -0.00636 |
| 5 | best_party | 3 | paired | +0.00303 | -0.00636 |
| 5 | cost_aware | 3 | paired | +0.00303 | -0.00636 |
| 5 | diversity_selection | 3 | paired | -0.00533 | -0.01532 |
| 5 | dynamic_selection | 3 | paired | -0.07010 | -0.00108 |
| 5 | equal_weights | 3 | paired | -0.03298 | +0.00000 |
| 5 | exhaustive_selection | 3 | paired | +0.00303 | -0.00636 |
| 5 | forward_selection | 3 | paired | +0.00303 | -0.00636 |
| 5 | learned_weights | 3 | paired | -0.01974 | +0.00264 |
| 5 | stacking | 3 | paired | -0.03917 | +0.01385 |
| 5 | threshold | 3 | paired | -0.00797 | -0.00944 |
| 5 | top_k | 3 | paired | +0.00303 | -0.00636 |
| 7 | – | 6 | paired | -0.01496 | -0.02182 |
| 9 | – | 3 | paired | +0.00303 | -0.00636 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05061 | +0.00378 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00698 | +0.00147 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00048 | +0.00206 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00294 | -0.01222 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00725 | +0.00385 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00725 | +0.00385 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00725 | +0.00385 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00725 | +0.00385 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00725 | +0.00385 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00725 | +0.00385 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01044 | +0.00570 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02394 | -0.00215 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03195 | +0.02297 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5265 | 43.7180 | – | 13418496 | – |
| 2 | – | – | 1.9855 | – | backward_elimination 58.1697, best_party 65.9964, cost_aware 63.1180, diversity_selection 76.5762, dynamic_selection 98.0534, equal_weights 98.8805, exhaustive_selection 64.1897, forward_selection 62.4062, learned_weights 98.5756, stacking 89.5496, threshold 77.5322, top_k 63.5832 | 93585408 | – |
| 3 | – | – | 2.8826 | 53.9935 | – | – | – |
| 4 | – | – | 2.3229 | – | backward_elimination 17.7613, best_party 13.9354, cost_aware 14.9017, diversity_selection 89.2511, dynamic_selection 119.4467, equal_weights 100.4018, exhaustive_selection 11.5981, forward_selection 13.0845, learned_weights 100.4001, stacking 100.8079, threshold 99.8804, top_k 21.0762 | 94851072 | – |
| 5 | – | – | 2.0542 | – | backward_elimination 76.2812, best_party 70.5233, cost_aware 62.4050, diversity_selection 63.1225, dynamic_selection 105.7318, equal_weights 107.7077, exhaustive_selection 71.8870, forward_selection 76.3311, learned_weights 104.0396, stacking 103.6140, threshold 73.7238, top_k 75.8741 | 99512320 | – |
| 6 | – | – | 3.2694 | 57.8531 | – | – | – |
| 7 | – | – | 0.6799 | 49.4634 | – | 15478784 | – |
| 8 | – | – | 3.4036 | 55.7879 | – | – | – |
| 9 | – | – | 0.5326 | 44.1764 | – | 13508608 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
