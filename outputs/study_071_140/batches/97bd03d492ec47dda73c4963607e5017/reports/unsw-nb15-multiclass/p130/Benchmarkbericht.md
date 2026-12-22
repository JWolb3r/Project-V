# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.51873 | 0.76153 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.51873 | 0.76153 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.51873 | 0.76153 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.51873 | 0.76153 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.46427 | 0.71826 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.48154 | 0.74485 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.51873 | 0.76153 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.51873 | 0.76153 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.51873 | 0.76153 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.46950 | 0.76551 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.51873 | 0.76153 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.51873 | 0.76153 |
| 3 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.51873 | 0.76153 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54730 | 0.77269 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54421 | 0.77251 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54421 | 0.77251 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54421 | 0.77251 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54421 | 0.77251 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.46734 | 0.72127 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47856 | 0.74295 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54421 | 0.77251 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54421 | 0.77251 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54421 | 0.77251 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47926 | 0.77214 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54421 | 0.77251 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54421 | 0.77251 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54730 | 0.77269 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54730 | 0.77269 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54730 | 0.77269 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54730 | 0.77269 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47843 | 0.72253 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47872 | 0.74393 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54730 | 0.77269 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54730 | 0.77269 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54730 | 0.77269 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47940 | 0.77660 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54730 | 0.77269 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54730 | 0.77269 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54421 | 0.77251 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | +0.00356 | -0.00053 |
| 2 | best_party | 6 | paired | +0.00356 | -0.00053 |
| 2 | cost_aware | 6 | paired | +0.00356 | -0.00053 |
| 2 | diversity_selection | 6 | paired | +0.00356 | -0.00053 |
| 2 | dynamic_selection | 6 | paired | -0.05090 | -0.04381 |
| 2 | equal_weights | 6 | paired | -0.03363 | -0.01721 |
| 2 | exhaustive_selection | 6 | paired | +0.00356 | -0.00053 |
| 2 | forward_selection | 6 | paired | +0.00356 | -0.00053 |
| 2 | learned_weights | 6 | paired | +0.00356 | -0.00053 |
| 2 | stacking | 6 | paired | -0.04568 | +0.00344 |
| 2 | threshold | 6 | paired | +0.00356 | -0.00053 |
| 2 | top_k | 6 | paired | +0.00356 | -0.00053 |
| 3 | – | 6 | paired | +0.00356 | -0.00053 |
| 4 | – | 5 | paired | +0.02595 | +0.01143 |
| 7 | backward_elimination | 1 | paired | +0.02368 | +0.01161 |
| 7 | best_party | 1 | paired | +0.02368 | +0.01161 |
| 7 | cost_aware | 1 | paired | +0.02368 | +0.01161 |
| 7 | diversity_selection | 1 | paired | +0.02368 | +0.01161 |
| 7 | dynamic_selection | 1 | paired | -0.05318 | -0.03963 |
| 7 | equal_weights | 1 | paired | -0.04196 | -0.01795 |
| 7 | exhaustive_selection | 1 | paired | +0.02368 | +0.01161 |
| 7 | forward_selection | 1 | paired | +0.02368 | +0.01161 |
| 7 | learned_weights | 1 | paired | +0.02368 | +0.01161 |
| 7 | stacking | 1 | paired | -0.04126 | +0.01124 |
| 7 | threshold | 1 | paired | +0.02368 | +0.01161 |
| 7 | top_k | 1 | paired | +0.02368 | +0.01161 |
| 8 | backward_elimination | 5 | paired | +0.02595 | +0.01143 |
| 8 | best_party | 5 | paired | +0.02595 | +0.01143 |
| 8 | cost_aware | 5 | paired | +0.02595 | +0.01143 |
| 8 | diversity_selection | 5 | paired | +0.02595 | +0.01143 |
| 8 | dynamic_selection | 5 | paired | -0.04293 | -0.03872 |
| 8 | equal_weights | 5 | paired | -0.04263 | -0.01733 |
| 8 | exhaustive_selection | 5 | paired | +0.02595 | +0.01143 |
| 8 | forward_selection | 5 | paired | +0.02595 | +0.01143 |
| 8 | learned_weights | 5 | paired | +0.02595 | +0.01143 |
| 8 | stacking | 5 | paired | -0.04196 | +0.01534 |
| 8 | threshold | 5 | paired | +0.02595 | +0.01143 |
| 8 | top_k | 5 | paired | +0.02595 | +0.01143 |
| 9 | – | 1 | paired | +0.02368 | +0.01161 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01773 | +0.00750 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01773 | +0.00750 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04900 | -0.04072 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01773 | +0.00750 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01773 | +0.00750 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01773 | +0.00750 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03941 | -0.01750 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01773 | +0.00750 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01773 | +0.00750 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01773 | +0.00750 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01773 | +0.00750 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01773 | +0.00750 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04296 | +0.01001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 19.5168 | 2.1386 | – | – | – |
| 2 | – | – | 21.0397 | – | backward_elimination 1.9505, best_party 1.8244, cost_aware 1.8405, diversity_selection 1.8253, dynamic_selection 3.4611, equal_weights 3.4365, exhaustive_selection 1.7910, forward_selection 1.8446, learned_weights 3.4660, stacking 3.5776, threshold 1.8476, top_k 1.8863 | – | – |
| 3 | – | – | 0.0217 | 1.9977 | – | – | – |
| 4 | – | – | 0.0211 | 2.0217 | – | – | – |
| 5 | – | – | 19.8785 | 2.3180 | – | – | – |
| 6 | – | – | 19.7114 | 2.0120 | – | – | – |
| 7 | – | – | 20.6588 | – | backward_elimination 1.7940, best_party 1.8596, cost_aware 1.8729, diversity_selection 1.8722, dynamic_selection 3.6157, equal_weights 3.5644, exhaustive_selection 1.8363, forward_selection 1.8774, learned_weights 3.4541, stacking 3.4156, threshold 1.9171, top_k 1.8293 | – | – |
| 8 | – | – | 20.8142 | – | backward_elimination 1.8791, best_party 1.8732, cost_aware 1.8592, diversity_selection 1.8563, dynamic_selection 3.3855, equal_weights 3.5869, exhaustive_selection 1.9228, forward_selection 1.9233, learned_weights 3.7678, stacking 3.7296, threshold 1.9357, top_k 1.8630 | – | – |
| 9 | – | – | 0.0223 | 2.0700 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
