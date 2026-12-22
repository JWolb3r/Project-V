# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71526 | 0.78297 |
| 1 | otto-group | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68508 | 0.75711 |
| 1 | otto-group | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71526 | 0.78297 |
| 1 | otto-group | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71526 | 0.78297 |
| 1 | otto-group | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70262 | 0.77739 |
| 1 | otto-group | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71526 | 0.78297 |
| 1 | otto-group | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71526 | 0.78297 |
| 1 | otto-group | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71526 | 0.78297 |
| 1 | otto-group | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69873 | 0.77044 |
| 1 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.74197 | 0.79242 |
| 1 | otto-group | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68508 | 0.75711 |
| 1 | otto-group | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71526 | 0.78297 |
| 2 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 3 | otto-group | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71077 | 0.78483 |
| 3 | otto-group | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63578 | 0.72035 |
| 3 | otto-group | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71077 | 0.78483 |
| 3 | otto-group | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71077 | 0.78483 |
| 3 | otto-group | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69463 | 0.77586 |
| 3 | otto-group | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71077 | 0.78483 |
| 3 | otto-group | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71077 | 0.78483 |
| 3 | otto-group | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71077 | 0.78483 |
| 3 | otto-group | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71083 | 0.78491 |
| 3 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.74535 | 0.79638 |
| 3 | otto-group | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71077 | 0.78483 |
| 3 | otto-group | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71077 | 0.78483 |
| 4 | otto-group | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63218 | 0.72721 |
| 5 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 6 | otto-group | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71199 | 0.78216 |
| 6 | otto-group | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66882 | 0.74208 |
| 6 | otto-group | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71199 | 0.78216 |
| 6 | otto-group | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71199 | 0.78216 |
| 6 | otto-group | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69254 | 0.77400 |
| 6 | otto-group | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71199 | 0.78216 |
| 6 | otto-group | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71199 | 0.78216 |
| 6 | otto-group | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71199 | 0.78216 |
| 6 | otto-group | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71046 | 0.77982 |
| 6 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.74292 | 0.79121 |
| 6 | otto-group | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71199 | 0.78216 |
| 6 | otto-group | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71199 | 0.78216 |
| 7 | otto-group | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63683 | 0.73327 |
| 8 | otto-group | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59046 | 0.68794 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.03073 | -0.01495 |
| 1 | best_party | 2 | paired | -0.06091 | -0.04080 |
| 1 | cost_aware | 2 | paired | -0.03073 | -0.01495 |
| 1 | diversity_selection | 2 | paired | -0.03073 | -0.01495 |
| 1 | dynamic_selection | 2 | paired | -0.04337 | -0.02052 |
| 1 | equal_weights | 2 | paired | -0.03073 | -0.01495 |
| 1 | exhaustive_selection | 2 | paired | -0.03073 | -0.01495 |
| 1 | forward_selection | 2 | paired | -0.03073 | -0.01495 |
| 1 | learned_weights | 2 | paired | -0.04725 | -0.02747 |
| 1 | stacking | 2 | paired | -0.00402 | -0.00549 |
| 1 | threshold | 2 | paired | -0.06091 | -0.04080 |
| 1 | top_k | 2 | paired | -0.03073 | -0.01495 |
| 3 | backward_elimination | 9 | paired | -0.03705 | -0.01543 |
| 3 | best_party | 9 | paired | -0.11204 | -0.07991 |
| 3 | cost_aware | 9 | paired | -0.03705 | -0.01543 |
| 3 | diversity_selection | 9 | paired | -0.03705 | -0.01543 |
| 3 | dynamic_selection | 9 | paired | -0.05319 | -0.02440 |
| 3 | equal_weights | 9 | paired | -0.03705 | -0.01543 |
| 3 | exhaustive_selection | 9 | paired | -0.03705 | -0.01543 |
| 3 | forward_selection | 9 | paired | -0.03705 | -0.01543 |
| 3 | learned_weights | 9 | paired | -0.03700 | -0.01535 |
| 3 | stacking | 9 | paired | -0.00247 | -0.00388 |
| 3 | threshold | 9 | paired | -0.03705 | -0.01543 |
| 3 | top_k | 9 | paired | -0.03705 | -0.01543 |
| 4 | – | 5 | paired | -0.11428 | -0.07183 |
| 6 | backward_elimination | 5 | paired | -0.03447 | -0.01689 |
| 6 | best_party | 5 | paired | -0.07764 | -0.05697 |
| 6 | cost_aware | 5 | paired | -0.03447 | -0.01689 |
| 6 | diversity_selection | 5 | paired | -0.03447 | -0.01689 |
| 6 | dynamic_selection | 5 | paired | -0.05392 | -0.02505 |
| 6 | equal_weights | 5 | paired | -0.03447 | -0.01689 |
| 6 | exhaustive_selection | 5 | paired | -0.03447 | -0.01689 |
| 6 | forward_selection | 5 | paired | -0.03447 | -0.01689 |
| 6 | learned_weights | 5 | paired | -0.03600 | -0.01923 |
| 6 | stacking | 5 | paired | -0.00354 | -0.00784 |
| 6 | threshold | 5 | paired | -0.03447 | -0.01689 |
| 6 | top_k | 5 | paired | -0.03447 | -0.01689 |
| 7 | – | 9 | paired | -0.11100 | -0.06698 |
| 8 | – | 2 | paired | -0.15553 | -0.10997 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03408 | -0.01576 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03408 | -0.01576 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03408 | -0.01576 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00334 | -0.00574 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03408 | -0.01576 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03408 | -0.01576 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05016 | -0.02332 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.08353 | -0.05923 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04414 | -0.02438 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03408 | -0.01576 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03408 | -0.01576 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04008 | -0.02069 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.12694 | -0.08293 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.6315 | – | backward_elimination 0.1981, best_party 0.0979, cost_aware 0.2031, diversity_selection 0.2205, dynamic_selection 0.2092, equal_weights 0.2689, exhaustive_selection 0.2171, forward_selection 0.2398, learned_weights 0.2053, stacking 0.2266, threshold 0.1074, top_k 0.1944 | – | – |
| 2 | – | – | 4.9740 | 0.1333 | – | – | – |
| 3 | – | – | 5.0035 | – | backward_elimination 0.1942, best_party 0.0979, cost_aware 0.1944, diversity_selection 0.2375, dynamic_selection 0.2178, equal_weights 0.2163, exhaustive_selection 0.2157, forward_selection 0.2256, learned_weights 0.2209, stacking 0.2192, threshold 0.2068, top_k 0.2073 | – | – |
| 4 | – | – | 0.0169 | 0.1069 | – | – | – |
| 5 | – | – | 5.1900 | 0.1275 | – | – | – |
| 6 | – | – | 5.1380 | – | backward_elimination 0.2221, best_party 0.1313, cost_aware 0.2319, diversity_selection 0.2291, dynamic_selection 0.2527, equal_weights 0.2132, exhaustive_selection 0.2039, forward_selection 0.2201, learned_weights 0.2211, stacking 0.2090, threshold 0.1966, top_k 0.1925 | – | – |
| 7 | – | – | 0.0165 | 0.1044 | – | – | – |
| 8 | – | – | 0.0168 | 0.1078 | – | – | – |
| 9 | – | – | 4.9596 | 0.1253 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
