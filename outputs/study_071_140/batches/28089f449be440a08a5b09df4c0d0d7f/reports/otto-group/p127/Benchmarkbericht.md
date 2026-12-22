# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 2 | otto-group | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.63683 | 0.73327 |
| 3 | otto-group | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59046 | 0.68794 |
| 4 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 5 | otto-group | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71199 | 0.78216 |
| 5 | otto-group | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66882 | 0.74208 |
| 5 | otto-group | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71199 | 0.78216 |
| 5 | otto-group | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71199 | 0.78216 |
| 5 | otto-group | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69254 | 0.77400 |
| 5 | otto-group | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71199 | 0.78216 |
| 5 | otto-group | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71199 | 0.78216 |
| 5 | otto-group | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71199 | 0.78216 |
| 5 | otto-group | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71046 | 0.77982 |
| 5 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.74292 | 0.79121 |
| 5 | otto-group | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71199 | 0.78216 |
| 5 | otto-group | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71199 | 0.78216 |
| 6 | otto-group | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71526 | 0.78297 |
| 6 | otto-group | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68508 | 0.75711 |
| 6 | otto-group | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71526 | 0.78297 |
| 6 | otto-group | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71526 | 0.78297 |
| 6 | otto-group | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70262 | 0.77739 |
| 6 | otto-group | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71526 | 0.78297 |
| 6 | otto-group | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71526 | 0.78297 |
| 6 | otto-group | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71526 | 0.78297 |
| 6 | otto-group | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69873 | 0.77044 |
| 6 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.74197 | 0.79242 |
| 6 | otto-group | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68508 | 0.75711 |
| 6 | otto-group | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71526 | 0.78297 |
| 7 | otto-group | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.63218 | 0.72721 |
| 8 | otto-group | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71077 | 0.78483 |
| 8 | otto-group | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.63578 | 0.72035 |
| 8 | otto-group | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71077 | 0.78483 |
| 8 | otto-group | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71077 | 0.78483 |
| 8 | otto-group | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69463 | 0.77586 |
| 8 | otto-group | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71077 | 0.78483 |
| 8 | otto-group | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71077 | 0.78483 |
| 8 | otto-group | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71077 | 0.78483 |
| 8 | otto-group | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71083 | 0.78491 |
| 8 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.74535 | 0.79638 |
| 8 | otto-group | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71077 | 0.78483 |
| 8 | otto-group | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71077 | 0.78483 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.11100 | -0.06698 |
| 3 | – | 1 | paired | -0.15553 | -0.10997 |
| 5 | backward_elimination | 4 | paired | -0.03447 | -0.01689 |
| 5 | best_party | 4 | paired | -0.07764 | -0.05697 |
| 5 | cost_aware | 4 | paired | -0.03447 | -0.01689 |
| 5 | diversity_selection | 4 | paired | -0.03447 | -0.01689 |
| 5 | dynamic_selection | 4 | paired | -0.05392 | -0.02505 |
| 5 | equal_weights | 4 | paired | -0.03447 | -0.01689 |
| 5 | exhaustive_selection | 4 | paired | -0.03447 | -0.01689 |
| 5 | forward_selection | 4 | paired | -0.03447 | -0.01689 |
| 5 | learned_weights | 4 | paired | -0.03600 | -0.01923 |
| 5 | stacking | 4 | paired | -0.00354 | -0.00784 |
| 5 | threshold | 4 | paired | -0.03447 | -0.01689 |
| 5 | top_k | 4 | paired | -0.03447 | -0.01689 |
| 6 | backward_elimination | 1 | paired | -0.03073 | -0.01495 |
| 6 | best_party | 1 | paired | -0.06091 | -0.04080 |
| 6 | cost_aware | 1 | paired | -0.03073 | -0.01495 |
| 6 | diversity_selection | 1 | paired | -0.03073 | -0.01495 |
| 6 | dynamic_selection | 1 | paired | -0.04337 | -0.02052 |
| 6 | equal_weights | 1 | paired | -0.03073 | -0.01495 |
| 6 | exhaustive_selection | 1 | paired | -0.03073 | -0.01495 |
| 6 | forward_selection | 1 | paired | -0.03073 | -0.01495 |
| 6 | learned_weights | 1 | paired | -0.04725 | -0.02747 |
| 6 | stacking | 1 | paired | -0.00402 | -0.00549 |
| 6 | threshold | 1 | paired | -0.06091 | -0.04080 |
| 6 | top_k | 1 | paired | -0.03073 | -0.01495 |
| 7 | – | 4 | paired | -0.11428 | -0.07183 |
| 8 | backward_elimination | 9 | paired | -0.03705 | -0.01543 |
| 8 | best_party | 9 | paired | -0.11204 | -0.07991 |
| 8 | cost_aware | 9 | paired | -0.03705 | -0.01543 |
| 8 | diversity_selection | 9 | paired | -0.03705 | -0.01543 |
| 8 | dynamic_selection | 9 | paired | -0.05319 | -0.02440 |
| 8 | equal_weights | 9 | paired | -0.03705 | -0.01543 |
| 8 | exhaustive_selection | 9 | paired | -0.03705 | -0.01543 |
| 8 | forward_selection | 9 | paired | -0.03705 | -0.01543 |
| 8 | learned_weights | 9 | paired | -0.03700 | -0.01535 |
| 8 | stacking | 9 | paired | -0.00247 | -0.00388 |
| 8 | threshold | 9 | paired | -0.03705 | -0.01543 |
| 8 | top_k | 9 | paired | -0.03705 | -0.01543 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03408 | -0.01576 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00334 | -0.00574 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05016 | -0.02332 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.12694 | -0.08293 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03408 | -0.01576 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.08353 | -0.05923 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04414 | -0.02438 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04008 | -0.02069 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03408 | -0.01576 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03408 | -0.01576 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03408 | -0.01576 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03408 | -0.01576 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03408 | -0.01576 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.9843 | 0.1359 | – | – | – |
| 2 | – | – | 0.0161 | 0.1042 | – | – | – |
| 3 | – | – | 0.0164 | 0.1074 | – | – | – |
| 4 | – | – | 5.1894 | 0.1279 | – | – | – |
| 5 | – | – | 5.1447 | – | backward_elimination 0.1998, best_party 0.0999, cost_aware 0.2063, diversity_selection 0.2397, dynamic_selection 0.2467, equal_weights 0.2126, exhaustive_selection 0.2400, forward_selection 0.1992, learned_weights 0.2237, stacking 0.1995, threshold 0.1963, top_k 0.1942 | – | – |
| 6 | – | – | 5.6449 | – | backward_elimination 0.1978, best_party 0.0974, cost_aware 0.2683, diversity_selection 0.2373, dynamic_selection 0.2091, equal_weights 0.2081, exhaustive_selection 0.2442, forward_selection 0.2242, learned_weights 0.2337, stacking 0.1988, threshold 0.1031, top_k 0.2116 | – | – |
| 7 | – | – | 0.0170 | 0.1069 | – | – | – |
| 8 | – | – | 5.0023 | – | backward_elimination 0.2414, best_party 0.1098, cost_aware 0.2442, diversity_selection 0.2381, dynamic_selection 0.2141, equal_weights 0.2097, exhaustive_selection 0.2180, forward_selection 0.2593, learned_weights 0.2104, stacking 0.2057, threshold 0.1944, top_k 0.1937 | – | – |
| 9 | – | – | 4.9589 | 0.1261 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
