# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 2 | unsw-nb15-multiclass | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39621 | 0.71205 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39621 | 0.71205 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39621 | 0.71205 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39621 | 0.71205 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39621 | 0.71205 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31049 | 0.65979 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.15390 | 0.42348 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39621 | 0.71205 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39621 | 0.71205 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39486 | 0.71396 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38170 | 0.73119 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39621 | 0.71205 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39621 | 0.71205 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38359 | 0.71304 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38359 | 0.71304 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38359 | 0.71304 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38359 | 0.71304 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31292 | 0.69581 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.28944 | 0.69493 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38359 | 0.71304 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38359 | 0.71304 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37896 | 0.71906 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39344 | 0.72936 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38359 | 0.71304 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38359 | 0.71304 |
| 5 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 6 | unsw-nb15-multiclass | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39313 | 0.73087 |
| 7 | unsw-nb15-multiclass | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38359 | 0.71304 |
| 8 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42721 | 0.74235 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39313 | 0.73087 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39313 | 0.73087 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42721 | 0.74235 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.33104 | 0.67612 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.33730 | 0.69344 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42721 | 0.74235 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42721 | 0.74235 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.40490 | 0.74238 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.43843 | 0.75613 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42721 | 0.74235 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42721 | 0.74235 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00492 | -0.00675 |
| 3 | backward_elimination | 1 | paired | +0.00492 | -0.00675 |
| 3 | best_party | 1 | paired | +0.00492 | -0.00675 |
| 3 | cost_aware | 1 | paired | +0.00492 | -0.00675 |
| 3 | diversity_selection | 1 | paired | +0.00492 | -0.00675 |
| 3 | dynamic_selection | 1 | paired | -0.08080 | -0.05901 |
| 3 | equal_weights | 1 | paired | -0.23739 | -0.29532 |
| 3 | exhaustive_selection | 1 | paired | +0.00492 | -0.00675 |
| 3 | forward_selection | 1 | paired | +0.00492 | -0.00675 |
| 3 | learned_weights | 1 | paired | +0.00356 | -0.00484 |
| 3 | stacking | 1 | paired | -0.00959 | +0.01239 |
| 3 | threshold | 1 | paired | +0.00492 | -0.00675 |
| 3 | top_k | 1 | paired | +0.00492 | -0.00675 |
| 4 | backward_elimination | 5 | paired | -0.00308 | -0.00579 |
| 4 | best_party | 5 | paired | -0.00308 | -0.00579 |
| 4 | cost_aware | 5 | paired | -0.00308 | -0.00579 |
| 4 | diversity_selection | 5 | paired | -0.00308 | -0.00579 |
| 4 | dynamic_selection | 5 | paired | -0.07376 | -0.02302 |
| 4 | equal_weights | 5 | paired | -0.09723 | -0.02391 |
| 4 | exhaustive_selection | 5 | paired | -0.00308 | -0.00579 |
| 4 | forward_selection | 5 | paired | -0.00308 | -0.00579 |
| 4 | learned_weights | 5 | paired | -0.00772 | +0.00023 |
| 4 | stacking | 5 | paired | +0.00677 | +0.01052 |
| 4 | threshold | 5 | paired | -0.00308 | -0.00579 |
| 4 | top_k | 5 | paired | -0.00308 | -0.00579 |
| 6 | – | 8 | paired | +0.00858 | +0.01261 |
| 7 | – | 5 | paired | -0.00308 | -0.00579 |
| 9 | backward_elimination | 8 | paired | +0.04266 | +0.02408 |
| 9 | best_party | 8 | paired | +0.00858 | +0.01261 |
| 9 | cost_aware | 8 | paired | +0.00858 | +0.01261 |
| 9 | diversity_selection | 8 | paired | +0.04266 | +0.02408 |
| 9 | dynamic_selection | 8 | paired | -0.05352 | -0.04214 |
| 9 | equal_weights | 8 | paired | -0.04726 | -0.02483 |
| 9 | exhaustive_selection | 8 | paired | +0.04266 | +0.02408 |
| 9 | forward_selection | 8 | paired | +0.04266 | +0.02408 |
| 9 | learned_weights | 8 | paired | +0.02035 | +0.02412 |
| 9 | stacking | 8 | paired | +0.05388 | +0.03786 |
| 9 | threshold | 8 | paired | +0.04266 | +0.02408 |
| 9 | top_k | 8 | paired | +0.04266 | +0.02408 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01702 | +0.02026 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01483 | +0.00385 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00347 | +0.00002 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01483 | +0.00385 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01483 | +0.00385 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01483 | +0.00385 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00347 | +0.00002 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00347 | +0.00002 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01483 | +0.00385 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.06936 | -0.04139 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12729 | -0.11468 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01483 | +0.00385 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00540 | +0.00650 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7528 | 258.3127 | – | – | – |
| 2 | – | – | 0.2009 | 82.3581 | – | 3604480 | – |
| 3 | – | – | 2.5829 | – | backward_elimination 84.2912, best_party 86.4268, cost_aware 83.6579, diversity_selection 83.6151, dynamic_selection 507.8832, equal_weights 459.3557, exhaustive_selection 89.8480, forward_selection 88.5311, learned_weights 450.6303, stacking 462.0328, threshold 89.5188, top_k 90.0066 | 24158208 | – |
| 4 | – | – | 2.1860 | – | backward_elimination 88.8574, best_party 89.0698, cost_aware 87.2910, diversity_selection 82.4811, dynamic_selection 424.7019, equal_weights 470.2376, exhaustive_selection 102.9815, forward_selection 95.6165, learned_weights 525.1119, stacking 573.7833, threshold 94.8824, top_k 119.2690 | 27127808 | – |
| 5 | – | – | 0.8258 | 271.5219 | – | – | – |
| 6 | – | – | 0.1866 | 86.9817 | – | 3907584 | – |
| 7 | – | – | 0.1835 | 90.9501 | – | 4071424 | – |
| 8 | – | – | 0.8191 | 270.3086 | – | – | – |
| 9 | – | – | 2.3450 | – | backward_elimination 203.4923, best_party 39.7847, cost_aware 40.6629, diversity_selection 88.9823, dynamic_selection 211.7284, equal_weights 284.8766, exhaustive_selection 119.1761, forward_selection 118.7701, learned_weights 295.4380, stacking 293.7987, threshold 117.7606, top_k 118.3385 | 23941120 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
