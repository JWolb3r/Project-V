# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52691 | 0.76802 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52691 | 0.76802 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52691 | 0.76802 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52691 | 0.76802 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42715 | 0.73478 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.41205 | 0.74874 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52691 | 0.76802 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52691 | 0.76802 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52573 | 0.76772 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46885 | 0.76857 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52691 | 0.76802 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52691 | 0.76802 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39087 | 0.73716 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38164 | 0.73431 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50049 | 0.76427 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50049 | 0.76427 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50049 | 0.76427 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45838 | 0.75155 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44600 | 0.74886 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47092 | 0.75651 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50049 | 0.76427 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50049 | 0.76427 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47417 | 0.75428 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46336 | 0.76347 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51321 | 0.76533 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50049 | 0.76427 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51886 | 0.76334 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51886 | 0.76334 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51886 | 0.76334 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51886 | 0.76334 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45121 | 0.74726 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43337 | 0.75533 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51886 | 0.76334 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51886 | 0.76334 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51892 | 0.76370 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46236 | 0.77323 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51886 | 0.76334 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51886 | 0.76334 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50049 | 0.76427 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.01173 | +0.00595 |
| 1 | best_party | 9 | paired | +0.01173 | +0.00595 |
| 1 | cost_aware | 9 | paired | +0.01173 | +0.00595 |
| 1 | diversity_selection | 9 | paired | +0.01173 | +0.00595 |
| 1 | dynamic_selection | 9 | paired | -0.08802 | -0.02728 |
| 1 | equal_weights | 9 | paired | -0.10313 | -0.01332 |
| 1 | exhaustive_selection | 9 | paired | +0.01173 | +0.00595 |
| 1 | forward_selection | 9 | paired | +0.01173 | +0.00595 |
| 1 | learned_weights | 9 | paired | +0.01056 | +0.00565 |
| 1 | stacking | 9 | paired | -0.04632 | +0.00651 |
| 1 | threshold | 9 | paired | +0.01173 | +0.00595 |
| 1 | top_k | 9 | paired | +0.01173 | +0.00595 |
| 3 | – | 8 | paired | -0.13048 | -0.02410 |
| 4 | – | 9 | paired | -0.13353 | -0.02776 |
| 5 | backward_elimination | 2 | paired | -0.02003 | +0.00336 |
| 5 | best_party | 2 | paired | -0.02003 | +0.00336 |
| 5 | cost_aware | 2 | paired | -0.02003 | +0.00336 |
| 5 | diversity_selection | 2 | paired | -0.06214 | -0.00935 |
| 5 | dynamic_selection | 2 | paired | -0.07452 | -0.01205 |
| 5 | equal_weights | 2 | paired | -0.04960 | -0.00439 |
| 5 | exhaustive_selection | 2 | paired | -0.02003 | +0.00336 |
| 5 | forward_selection | 2 | paired | -0.02003 | +0.00336 |
| 5 | learned_weights | 2 | paired | -0.04635 | -0.00662 |
| 5 | stacking | 2 | paired | -0.05716 | +0.00257 |
| 5 | threshold | 2 | paired | -0.00731 | +0.00443 |
| 5 | top_k | 2 | paired | -0.02003 | +0.00336 |
| 6 | backward_elimination | 8 | paired | -0.00249 | +0.00208 |
| 6 | best_party | 8 | paired | -0.00249 | +0.00208 |
| 6 | cost_aware | 8 | paired | -0.00249 | +0.00208 |
| 6 | diversity_selection | 8 | paired | -0.00249 | +0.00208 |
| 6 | dynamic_selection | 8 | paired | -0.07014 | -0.01400 |
| 6 | equal_weights | 8 | paired | -0.08799 | -0.00593 |
| 6 | exhaustive_selection | 8 | paired | -0.00249 | +0.00208 |
| 6 | forward_selection | 8 | paired | -0.00249 | +0.00208 |
| 6 | learned_weights | 8 | paired | -0.00243 | +0.00244 |
| 6 | stacking | 8 | paired | -0.05899 | +0.01197 |
| 6 | threshold | 8 | paired | -0.00249 | +0.00208 |
| 6 | top_k | 8 | paired | -0.00249 | +0.00208 |
| 7 | – | 2 | paired | -0.02003 | +0.00336 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00360 | +0.00380 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00360 | +0.00380 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00360 | +0.00380 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01763 | -0.00044 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00360 | +0.00380 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00360 | +0.00380 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07756 | -0.01777 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.08024 | -0.00788 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09468 | -0.01616 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00064 | +0.00415 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00360 | +0.00380 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05416 | +0.00701 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01274 | +0.00049 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 22.2071 | – | backward_elimination 1.6764, best_party 1.6402, cost_aware 1.6734, diversity_selection 1.6197, dynamic_selection 4.9888, equal_weights 4.9568, exhaustive_selection 1.6271, forward_selection 1.6091, learned_weights 4.9705, stacking 4.9591, threshold 1.6046, top_k 1.6347 | – | – |
| 2 | – | – | 19.4686 | 2.1029 | – | – | – |
| 3 | – | – | 0.0257 | 1.7153 | – | – | – |
| 4 | – | – | 0.0218 | 1.8704 | – | – | – |
| 5 | – | – | 21.9573 | – | backward_elimination 1.6166, best_party 1.6853, cost_aware 1.6168, diversity_selection 3.5355, dynamic_selection 5.2355, equal_weights 5.1668, exhaustive_selection 1.7473, forward_selection 1.6293, learned_weights 5.0733, stacking 5.2275, threshold 3.3659, top_k 1.6613 | – | – |
| 6 | – | – | 20.7789 | – | backward_elimination 1.6712, best_party 1.6482, cost_aware 1.5921, diversity_selection 1.6466, dynamic_selection 5.1408, equal_weights 4.9819, exhaustive_selection 1.4988, forward_selection 1.4680, learned_weights 4.5511, stacking 4.2854, threshold 1.4488, top_k 1.4861 | – | – |
| 7 | – | – | 0.0214 | 1.7288 | – | – | – |
| 8 | – | – | 19.2621 | 1.9305 | – | – | – |
| 9 | – | – | 20.2215 | 1.9930 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
