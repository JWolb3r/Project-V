# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87106 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81514 | 0.99928 |
| 3 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82156 | 0.99928 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.80415 | 0.99921 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82156 | 0.99928 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82156 | 0.99928 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81175 | 0.99928 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82415 | 0.99932 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82156 | 0.99928 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82156 | 0.99928 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82415 | 0.99932 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82415 | 0.99932 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82415 | 0.99932 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82156 | 0.99928 |
| 6 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86626 | 0.99939 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87486 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81892 | 0.99910 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81892 | 0.99910 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87486 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82415 | 0.99932 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86653 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87486 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87486 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86205 | 0.99939 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85818 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87486 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87486 | 0.99944 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86626 | 0.99939 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.80537 | 0.99926 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86571 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85757 | 0.99939 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86908 | 0.99940 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | +0.00198 | +0.00000 |
| 2 | – | 6 | paired | -0.05395 | -0.00012 |
| 5 | backward_elimination | 6 | paired | -0.04752 | -0.00012 |
| 5 | best_party | 6 | paired | -0.06493 | -0.00019 |
| 5 | cost_aware | 6 | paired | -0.04752 | -0.00012 |
| 5 | diversity_selection | 6 | paired | -0.04752 | -0.00012 |
| 5 | dynamic_selection | 6 | paired | -0.05733 | -0.00012 |
| 5 | equal_weights | 6 | paired | -0.04493 | -0.00009 |
| 5 | exhaustive_selection | 6 | paired | -0.04752 | -0.00012 |
| 5 | forward_selection | 6 | paired | -0.04752 | -0.00012 |
| 5 | learned_weights | 6 | paired | -0.04493 | -0.00009 |
| 5 | stacking | 6 | paired | -0.04493 | -0.00009 |
| 5 | threshold | 6 | paired | -0.04493 | -0.00009 |
| 5 | top_k | 6 | paired | -0.04752 | -0.00012 |
| 7 | – | 3 | paired | -0.00282 | -0.00002 |
| 8 | backward_elimination | 4 | paired | +0.00578 | +0.00004 |
| 8 | best_party | 4 | paired | -0.05016 | -0.00030 |
| 8 | cost_aware | 4 | paired | -0.05016 | -0.00030 |
| 8 | diversity_selection | 4 | paired | +0.00578 | +0.00004 |
| 8 | dynamic_selection | 4 | paired | -0.04493 | -0.00009 |
| 8 | equal_weights | 4 | paired | -0.00256 | +0.00004 |
| 8 | exhaustive_selection | 4 | paired | +0.00578 | +0.00004 |
| 8 | forward_selection | 4 | paired | +0.00578 | +0.00004 |
| 8 | learned_weights | 4 | paired | -0.00703 | -0.00002 |
| 8 | stacking | 4 | paired | -0.01090 | +0.00000 |
| 8 | threshold | 4 | paired | +0.00578 | +0.00004 |
| 8 | top_k | 4 | paired | +0.00578 | +0.00004 |
| 9 | backward_elimination | 3 | paired | +0.00000 | +0.00000 |
| 9 | best_party | 3 | paired | -0.00282 | -0.00002 |
| 9 | cost_aware | 3 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 3 | paired | +0.00000 | +0.00000 |
| 9 | dynamic_selection | 3 | paired | -0.06371 | -0.00014 |
| 9 | equal_weights | 3 | paired | -0.00337 | +0.00002 |
| 9 | exhaustive_selection | 3 | paired | +0.00000 | +0.00000 |
| 9 | forward_selection | 3 | paired | +0.00000 | +0.00000 |
| 9 | learned_weights | 3 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 3 | paired | -0.01151 | -0.00002 |
| 9 | threshold | 3 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 3 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01391 | -0.00003 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03930 | -0.00017 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01695 | -0.00001 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01391 | -0.00003 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01391 | -0.00003 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01391 | -0.00003 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01826 | -0.00005 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02245 | -0.00004 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01305 | -0.00002 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03256 | -0.00014 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05532 | -0.00012 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01391 | -0.00003 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01732 | -0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0144 | 0.1552 | – | – | – |
| 2 | – | – | 0.0136 | 0.1347 | – | – | – |
| 3 | – | – | 1.8198 | 0.1433 | – | – | – |
| 4 | – | – | 1.8315 | 0.1361 | – | – | – |
| 5 | – | – | 2.4595 | – | backward_elimination 0.1970, best_party 0.1098, cost_aware 0.2280, diversity_selection 0.2279, dynamic_selection 0.3824, equal_weights 0.3518, exhaustive_selection 0.2198, forward_selection 0.2234, learned_weights 0.3081, stacking 0.3354, threshold 0.3333, top_k 0.2166 | – | – |
| 6 | – | – | 1.9380 | 0.1595 | – | – | – |
| 7 | – | – | 0.0178 | 0.1525 | – | – | – |
| 8 | – | – | 2.1878 | – | backward_elimination 0.2345, best_party 0.1151, cost_aware 0.1128, diversity_selection 0.2291, dynamic_selection 0.3329, equal_weights 0.3200, exhaustive_selection 0.2297, forward_selection 0.2231, learned_weights 0.3501, stacking 0.3391, threshold 0.2245, top_k 0.2258 | – | – |
| 9 | – | – | 2.4869 | – | backward_elimination 0.2742, best_party 0.1213, cost_aware 0.2202, diversity_selection 0.2034, dynamic_selection 0.3190, equal_weights 0.3113, exhaustive_selection 0.2102, forward_selection 0.4345, learned_weights 0.3780, stacking 0.3274, threshold 0.2118, top_k 0.2170 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
