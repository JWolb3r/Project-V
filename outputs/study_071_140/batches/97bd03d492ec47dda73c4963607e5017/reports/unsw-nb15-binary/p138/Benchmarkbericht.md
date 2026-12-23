# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89827 | 0.90621 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88669 | 0.89508 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88669 | 0.89508 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89827 | 0.90621 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89990 | 0.90783 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90050 | 0.90846 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89827 | 0.90621 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89827 | 0.90621 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89368 | 0.90187 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90359 | 0.91156 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90050 | 0.90846 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89830 | 0.90633 |
| 2 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 3 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89193 | 0.90004 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89193 | 0.90004 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89193 | 0.90004 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89701 | 0.90501 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89908 | 0.90717 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89893 | 0.90703 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89193 | 0.90004 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89193 | 0.90004 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89193 | 0.90004 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90008 | 0.90815 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89893 | 0.90703 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89193 | 0.90004 |
| 5 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 6 | unsw-nb15-binary | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90119 | 0.90965 |
| 7 | unsw-nb15-binary | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89193 | 0.90004 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88578 | 0.89411 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88578 | 0.89411 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88578 | 0.89411 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89444 | 0.90260 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89696 | 0.90526 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89593 | 0.90415 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88578 | 0.89411 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88578 | 0.89411 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88634 | 0.89465 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89560 | 0.90387 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89593 | 0.90415 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88578 | 0.89411 |
| 9 | unsw-nb15-binary | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89519 | 0.90395 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.00746 | +0.00725 |
| 1 | best_party | 2 | paired | -0.00413 | -0.00388 |
| 1 | cost_aware | 2 | paired | -0.00413 | -0.00388 |
| 1 | diversity_selection | 2 | paired | +0.00746 | +0.00725 |
| 1 | dynamic_selection | 2 | paired | +0.00908 | +0.00886 |
| 1 | equal_weights | 2 | paired | +0.00968 | +0.00950 |
| 1 | exhaustive_selection | 2 | paired | +0.00746 | +0.00725 |
| 1 | forward_selection | 2 | paired | +0.00746 | +0.00725 |
| 1 | learned_weights | 2 | paired | +0.00287 | +0.00291 |
| 1 | stacking | 2 | paired | +0.01277 | +0.01260 |
| 1 | threshold | 2 | paired | +0.00968 | +0.00950 |
| 1 | top_k | 2 | paired | +0.00748 | +0.00736 |
| 4 | backward_elimination | 3 | paired | +0.00165 | +0.00155 |
| 4 | best_party | 3 | paired | +0.00165 | +0.00155 |
| 4 | cost_aware | 3 | paired | +0.00165 | +0.00155 |
| 4 | diversity_selection | 3 | paired | +0.00673 | +0.00652 |
| 4 | dynamic_selection | 3 | paired | +0.00880 | +0.00867 |
| 4 | equal_weights | 3 | paired | +0.00865 | +0.00853 |
| 4 | exhaustive_selection | 3 | paired | +0.00165 | +0.00155 |
| 4 | forward_selection | 3 | paired | +0.00165 | +0.00155 |
| 4 | learned_weights | 3 | paired | +0.00165 | +0.00155 |
| 4 | stacking | 3 | paired | +0.00980 | +0.00966 |
| 4 | threshold | 3 | paired | +0.00865 | +0.00853 |
| 4 | top_k | 3 | paired | +0.00165 | +0.00155 |
| 6 | – | 2 | paired | +0.01037 | +0.01069 |
| 7 | – | 3 | paired | +0.00165 | +0.00155 |
| 8 | backward_elimination | 5 | paired | -0.00417 | -0.00405 |
| 8 | best_party | 5 | paired | -0.00417 | -0.00405 |
| 8 | cost_aware | 5 | paired | -0.00417 | -0.00405 |
| 8 | diversity_selection | 5 | paired | +0.00450 | +0.00443 |
| 8 | dynamic_selection | 5 | paired | +0.00702 | +0.00710 |
| 8 | equal_weights | 5 | paired | +0.00599 | +0.00598 |
| 8 | exhaustive_selection | 5 | paired | -0.00417 | -0.00405 |
| 8 | forward_selection | 5 | paired | -0.00417 | -0.00405 |
| 8 | learned_weights | 5 | paired | -0.00360 | -0.00351 |
| 8 | stacking | 5 | paired | +0.00566 | +0.00570 |
| 8 | threshold | 5 | paired | +0.00599 | +0.00598 |
| 8 | top_k | 5 | paired | -0.00417 | -0.00405 |
| 9 | – | 5 | paired | +0.00525 | +0.00578 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00222 | -0.00213 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00811 | +0.00800 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00830 | +0.00821 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00165 | +0.00158 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00575 | +0.00601 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00165 | +0.00158 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00941 | +0.00932 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00030 | +0.00031 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00811 | +0.00800 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00165 | +0.00162 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00222 | -0.00213 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00623 | +0.00607 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00165 | +0.00158 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.2981 | – | backward_elimination 0.7251, best_party 0.3832, cost_aware 0.3883, diversity_selection 0.6286, dynamic_selection 0.9197, equal_weights 0.9048, exhaustive_selection 0.6263, forward_selection 0.6500, learned_weights 0.9413, stacking 0.9173, threshold 0.9469, top_k 0.6880 | – | – |
| 2 | – | – | 2.3263 | 0.5408 | – | – | – |
| 3 | – | – | 2.3561 | 0.5359 | – | – | – |
| 4 | – | – | 2.3176 | – | backward_elimination 0.2882, best_party 0.2813, cost_aware 0.2814, diversity_selection 0.7628, dynamic_selection 1.0167, equal_weights 0.9085, exhaustive_selection 0.3024, forward_selection 0.2867, learned_weights 0.9543, stacking 1.1007, threshold 0.9867, top_k 0.3013 | – | – |
| 5 | – | – | 2.4361 | 0.5756 | – | – | – |
| 6 | – | – | 0.0093 | 0.3708 | – | – | – |
| 7 | – | – | 0.0104 | 0.3133 | – | – | – |
| 8 | – | – | 2.3414 | – | backward_elimination 0.2822, best_party 0.2929, cost_aware 0.2827, diversity_selection 0.6273, dynamic_selection 0.9447, equal_weights 0.9046, exhaustive_selection 0.2683, forward_selection 0.2725, learned_weights 0.9066, stacking 0.9103, threshold 0.9374, top_k 0.2720 | – | – |
| 9 | – | – | 0.0089 | 0.4456 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
