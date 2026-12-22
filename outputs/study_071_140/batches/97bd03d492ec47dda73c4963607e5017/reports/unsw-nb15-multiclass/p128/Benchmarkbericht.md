# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50455 | 0.76738 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50455 | 0.76738 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50455 | 0.76738 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50455 | 0.76738 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48818 | 0.76427 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50008 | 0.76899 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50455 | 0.76738 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50455 | 0.76738 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50939 | 0.76911 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48246 | 0.77298 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50008 | 0.76899 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50455 | 0.76738 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.49603 | 0.77166 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53606 | 0.76869 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53606 | 0.76869 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53606 | 0.76869 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53606 | 0.76869 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47336 | 0.74654 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42524 | 0.72388 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47336 | 0.74654 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53606 | 0.76869 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53606 | 0.76869 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53167 | 0.76792 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46143 | 0.76917 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53606 | 0.76869 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53606 | 0.76869 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48465 | 0.76020 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46973 | 0.74722 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46973 | 0.74722 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48465 | 0.76020 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.44905 | 0.75314 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48465 | 0.76020 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48465 | 0.76020 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48465 | 0.76020 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47177 | 0.74833 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46404 | 0.76476 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46973 | 0.74722 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48465 | 0.76020 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50455 | 0.76738 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.01062 | +0.00532 |
| 1 | best_party | 7 | paired | -0.01062 | +0.00532 |
| 1 | cost_aware | 7 | paired | -0.01062 | +0.00532 |
| 1 | diversity_selection | 7 | paired | -0.01062 | +0.00532 |
| 1 | dynamic_selection | 7 | paired | -0.02699 | +0.00221 |
| 1 | equal_weights | 7 | paired | -0.01509 | +0.00692 |
| 1 | exhaustive_selection | 7 | paired | -0.01062 | +0.00532 |
| 1 | forward_selection | 7 | paired | -0.01062 | +0.00532 |
| 1 | learned_weights | 7 | paired | -0.00578 | +0.00704 |
| 1 | stacking | 7 | paired | -0.03271 | +0.01092 |
| 1 | threshold | 7 | paired | -0.01509 | +0.00692 |
| 1 | top_k | 7 | paired | -0.01062 | +0.00532 |
| 2 | – | 3 | paired | -0.02449 | +0.01076 |
| 4 | – | 6 | paired | +0.01471 | +0.00743 |
| 5 | backward_elimination | 6 | paired | +0.01471 | +0.00743 |
| 5 | best_party | 6 | paired | +0.01471 | +0.00743 |
| 5 | cost_aware | 6 | paired | +0.01471 | +0.00743 |
| 5 | diversity_selection | 6 | paired | -0.04799 | -0.01472 |
| 5 | dynamic_selection | 6 | paired | -0.09611 | -0.03738 |
| 5 | equal_weights | 6 | paired | -0.04799 | -0.01472 |
| 5 | exhaustive_selection | 6 | paired | +0.01471 | +0.00743 |
| 5 | forward_selection | 6 | paired | +0.01471 | +0.00743 |
| 5 | learned_weights | 6 | paired | +0.01032 | +0.00666 |
| 5 | stacking | 6 | paired | -0.05993 | +0.00791 |
| 5 | threshold | 6 | paired | +0.01471 | +0.00743 |
| 5 | top_k | 6 | paired | +0.01471 | +0.00743 |
| 8 | backward_elimination | 3 | paired | -0.03588 | -0.00070 |
| 8 | best_party | 3 | paired | -0.05079 | -0.01368 |
| 8 | cost_aware | 3 | paired | -0.05079 | -0.01368 |
| 8 | diversity_selection | 3 | paired | -0.03588 | -0.00070 |
| 8 | dynamic_selection | 3 | paired | -0.07147 | -0.00776 |
| 8 | equal_weights | 3 | paired | -0.03588 | -0.00070 |
| 8 | exhaustive_selection | 3 | paired | -0.03588 | -0.00070 |
| 8 | forward_selection | 3 | paired | -0.03588 | -0.00070 |
| 8 | learned_weights | 3 | paired | -0.04875 | -0.01257 |
| 8 | stacking | 3 | paired | -0.05649 | +0.00386 |
| 8 | threshold | 3 | paired | -0.05079 | -0.01368 |
| 8 | top_k | 3 | paired | -0.03588 | -0.00070 |
| 9 | – | 7 | paired | -0.01062 | +0.00532 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04971 | +0.00756 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03299 | -0.00283 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01060 | +0.00401 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01060 | +0.00401 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01060 | +0.00401 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00680 | +0.00783 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03150 | -0.00337 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01706 | +0.00022 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01060 | +0.00401 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01557 | -0.00031 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01557 | -0.00031 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06486 | -0.01431 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01474 | +0.00038 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 20.4036 | – | backward_elimination 2.2333, best_party 2.0680, cost_aware 2.4487, diversity_selection 1.8466, dynamic_selection 3.6249, equal_weights 3.4347, exhaustive_selection 1.9110, forward_selection 1.8048, learned_weights 3.5113, stacking 3.4039, threshold 3.4127, top_k 1.7681 | – | – |
| 2 | – | – | 0.0203 | 2.0773 | – | – | – |
| 3 | – | – | 19.6222 | 2.0548 | – | – | – |
| 4 | – | – | 0.0231 | 2.0660 | – | – | – |
| 5 | – | – | 20.7750 | – | backward_elimination 1.8105, best_party 1.7583, cost_aware 1.7745, diversity_selection 3.3484, dynamic_selection 3.4326, equal_weights 3.3932, exhaustive_selection 1.7671, forward_selection 1.8557, learned_weights 3.4892, stacking 3.5050, threshold 1.7796, top_k 1.7869 | – | – |
| 6 | – | – | 20.0581 | 2.0216 | – | – | – |
| 7 | – | – | 19.0843 | 1.9806 | – | – | – |
| 8 | – | – | 20.0421 | – | backward_elimination 3.5128, best_party 1.6240, cost_aware 1.6161, diversity_selection 3.5623, dynamic_selection 3.5592, equal_weights 3.4972, exhaustive_selection 3.4102, forward_selection 3.3720, learned_weights 3.4957, stacking 3.4828, threshold 1.6089, top_k 3.4512 | – | – |
| 9 | – | – | 0.0222 | 2.0052 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
