# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86626 | 0.99939 |
| 2 | credit-card-fraud | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81514 | 0.99928 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82156 | 0.99928 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.80415 | 0.99921 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82156 | 0.99928 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82156 | 0.99928 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81175 | 0.99928 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82415 | 0.99932 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82156 | 0.99928 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82156 | 0.99928 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82415 | 0.99932 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82415 | 0.99932 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82415 | 0.99932 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82156 | 0.99928 |
| 4 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87486 | 0.99944 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81892 | 0.99910 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81892 | 0.99910 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87486 | 0.99944 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82415 | 0.99932 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86653 | 0.99944 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87486 | 0.99944 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87486 | 0.99944 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86205 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85818 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87486 | 0.99944 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87486 | 0.99944 |
| 6 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87106 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86626 | 0.99939 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.80537 | 0.99926 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86571 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85757 | 0.99939 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.00282 | -0.00002 |
| 2 | – | 9 | paired | -0.05395 | -0.00012 |
| 3 | backward_elimination | 9 | paired | -0.04752 | -0.00012 |
| 3 | best_party | 9 | paired | -0.06493 | -0.00019 |
| 3 | cost_aware | 9 | paired | -0.04752 | -0.00012 |
| 3 | diversity_selection | 9 | paired | -0.04752 | -0.00012 |
| 3 | dynamic_selection | 9 | paired | -0.05733 | -0.00012 |
| 3 | equal_weights | 9 | paired | -0.04493 | -0.00009 |
| 3 | exhaustive_selection | 9 | paired | -0.04752 | -0.00012 |
| 3 | forward_selection | 9 | paired | -0.04752 | -0.00012 |
| 3 | learned_weights | 9 | paired | -0.04493 | -0.00009 |
| 3 | stacking | 9 | paired | -0.04493 | -0.00009 |
| 3 | threshold | 9 | paired | -0.04493 | -0.00009 |
| 3 | top_k | 9 | paired | -0.04752 | -0.00012 |
| 5 | backward_elimination | 6 | paired | +0.00578 | +0.00004 |
| 5 | best_party | 6 | paired | -0.05016 | -0.00030 |
| 5 | cost_aware | 6 | paired | -0.05016 | -0.00030 |
| 5 | diversity_selection | 6 | paired | +0.00578 | +0.00004 |
| 5 | dynamic_selection | 6 | paired | -0.04493 | -0.00009 |
| 5 | equal_weights | 6 | paired | -0.00256 | +0.00004 |
| 5 | exhaustive_selection | 6 | paired | +0.00578 | +0.00004 |
| 5 | forward_selection | 6 | paired | +0.00578 | +0.00004 |
| 5 | learned_weights | 6 | paired | -0.00703 | -0.00002 |
| 5 | stacking | 6 | paired | -0.01090 | +0.00000 |
| 5 | threshold | 6 | paired | +0.00578 | +0.00004 |
| 5 | top_k | 6 | paired | +0.00578 | +0.00004 |
| 7 | – | 6 | paired | +0.00198 | +0.00000 |
| 8 | backward_elimination | 4 | paired | +0.00000 | +0.00000 |
| 8 | best_party | 4 | paired | -0.00282 | -0.00002 |
| 8 | cost_aware | 4 | paired | +0.00000 | +0.00000 |
| 8 | diversity_selection | 4 | paired | +0.00000 | +0.00000 |
| 8 | dynamic_selection | 4 | paired | -0.06371 | -0.00014 |
| 8 | equal_weights | 4 | paired | -0.00337 | +0.00002 |
| 8 | exhaustive_selection | 4 | paired | +0.00000 | +0.00000 |
| 8 | forward_selection | 4 | paired | +0.00000 | +0.00000 |
| 8 | learned_weights | 4 | paired | +0.00000 | +0.00000 |
| 8 | stacking | 4 | paired | -0.01151 | -0.00002 |
| 8 | threshold | 4 | paired | +0.00000 | +0.00000 |
| 8 | top_k | 4 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01391 | -0.00003 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03930 | -0.00017 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01695 | -0.00001 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03256 | -0.00014 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01732 | -0.00004 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01391 | -0.00003 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01826 | -0.00005 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01391 | -0.00003 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01391 | -0.00003 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05532 | -0.00012 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01305 | -0.00002 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02245 | -0.00004 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01391 | -0.00003 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0207 | 0.2108 | – | – | – |
| 2 | – | – | 0.0141 | 0.1434 | – | – | – |
| 3 | – | – | 2.5911 | – | backward_elimination 0.2827, best_party 0.1192, cost_aware 0.2061, diversity_selection 0.2222, dynamic_selection 0.3447, equal_weights 0.2988, exhaustive_selection 0.2221, forward_selection 0.2290, learned_weights 0.3381, stacking 0.3509, threshold 0.3370, top_k 0.2151 | – | – |
| 4 | – | – | 1.8444 | 0.1405 | – | – | – |
| 5 | – | – | 2.2502 | – | backward_elimination 0.2321, best_party 0.1128, cost_aware 0.1057, diversity_selection 0.2166, dynamic_selection 0.3432, equal_weights 0.3401, exhaustive_selection 0.2392, forward_selection 0.2202, learned_weights 0.3371, stacking 0.3229, threshold 0.2072, top_k 0.2162 | – | – |
| 6 | – | – | 1.8285 | 0.1464 | – | – | – |
| 7 | – | – | 0.0130 | 0.1455 | – | – | – |
| 8 | – | – | 2.6442 | – | backward_elimination 0.2419, best_party 0.1193, cost_aware 0.2322, diversity_selection 0.2154, dynamic_selection 0.3837, equal_weights 0.3485, exhaustive_selection 0.2120, forward_selection 0.2063, learned_weights 0.3106, stacking 0.3005, threshold 0.2442, top_k 0.3459 | – | – |
| 9 | – | – | 1.9610 | 0.1514 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
