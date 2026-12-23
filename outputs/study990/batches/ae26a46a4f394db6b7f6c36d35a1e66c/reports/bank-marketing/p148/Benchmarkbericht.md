# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52380 | 0.88356 |
| 2 | bank-marketing | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47281 | 0.88345 |
| 2 | bank-marketing | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47666 | 0.88389 |
| 2 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48409 | 0.88433 |
| 2 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61230 | 0.89019 |
| 2 | bank-marketing | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.56678 | 0.89041 |
| 2 | bank-marketing | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 3 | bank-marketing | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 3 | bank-marketing | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 3 | bank-marketing | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 3 | bank-marketing | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 3 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 3 | bank-marketing | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47370 | 0.88334 |
| 3 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 3 | bank-marketing | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 3 | bank-marketing | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50894 | 0.88599 |
| 3 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61444 | 0.89152 |
| 3 | bank-marketing | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 3 | bank-marketing | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 4 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 5 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 6 | bank-marketing | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52839 | 0.88079 |
| 7 | bank-marketing | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48698 | 0.88278 |
| 8 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |
| 9 | bank-marketing | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60094 | 0.89185 |
| 9 | bank-marketing | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60094 | 0.89185 |
| 9 | bank-marketing | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60094 | 0.89185 |
| 9 | bank-marketing | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60094 | 0.89185 |
| 9 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47088 | 0.88322 |
| 9 | bank-marketing | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47559 | 0.88345 |
| 9 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60094 | 0.89185 |
| 9 | bank-marketing | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60094 | 0.89185 |
| 9 | bank-marketing | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49229 | 0.88488 |
| 9 | bank-marketing | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60736 | 0.89085 |
| 9 | bank-marketing | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58245 | 0.89262 |
| 9 | bank-marketing | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60094 | 0.89185 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.12136 | -0.01006 |
| 2 | backward_elimination | 4 | paired | -0.03331 | -0.00210 |
| 2 | best_party | 4 | paired | -0.03331 | -0.00210 |
| 2 | cost_aware | 4 | paired | -0.03331 | -0.00210 |
| 2 | diversity_selection | 4 | paired | -0.03331 | -0.00210 |
| 2 | dynamic_selection | 4 | paired | -0.17235 | -0.01017 |
| 2 | equal_weights | 4 | paired | -0.16850 | -0.00973 |
| 2 | exhaustive_selection | 4 | paired | -0.03331 | -0.00210 |
| 2 | forward_selection | 4 | paired | -0.03331 | -0.00210 |
| 2 | learned_weights | 4 | paired | -0.16107 | -0.00929 |
| 2 | stacking | 4 | paired | -0.03286 | -0.00343 |
| 2 | threshold | 4 | paired | -0.07838 | -0.00321 |
| 2 | top_k | 4 | paired | -0.03331 | -0.00210 |
| 3 | backward_elimination | 5 | paired | -0.02351 | +0.00111 |
| 3 | best_party | 5 | paired | -0.02351 | +0.00111 |
| 3 | cost_aware | 5 | paired | -0.02351 | +0.00111 |
| 3 | diversity_selection | 5 | paired | -0.02351 | +0.00111 |
| 3 | dynamic_selection | 5 | paired | -0.15895 | -0.00785 |
| 3 | equal_weights | 5 | paired | -0.15418 | -0.00752 |
| 3 | exhaustive_selection | 5 | paired | -0.02351 | +0.00111 |
| 3 | forward_selection | 5 | paired | -0.02351 | +0.00111 |
| 3 | learned_weights | 5 | paired | -0.11894 | -0.00487 |
| 3 | stacking | 5 | paired | -0.01345 | +0.00066 |
| 3 | threshold | 5 | paired | -0.02351 | +0.00111 |
| 3 | top_k | 5 | paired | -0.02351 | +0.00111 |
| 6 | – | 5 | paired | -0.09949 | -0.01006 |
| 7 | – | 8 | paired | -0.15747 | -0.01161 |
| 9 | backward_elimination | 8 | paired | -0.04351 | -0.00254 |
| 9 | best_party | 8 | paired | -0.04351 | -0.00254 |
| 9 | cost_aware | 8 | paired | -0.04351 | -0.00254 |
| 9 | diversity_selection | 8 | paired | -0.04351 | -0.00254 |
| 9 | dynamic_selection | 8 | paired | -0.17357 | -0.01117 |
| 9 | equal_weights | 8 | paired | -0.16886 | -0.01095 |
| 9 | exhaustive_selection | 8 | paired | -0.04351 | -0.00254 |
| 9 | forward_selection | 8 | paired | -0.04351 | -0.00254 |
| 9 | learned_weights | 8 | paired | -0.15216 | -0.00951 |
| 9 | stacking | 8 | paired | -0.03709 | -0.00354 |
| 9 | threshold | 8 | paired | -0.06199 | -0.00177 |
| 9 | top_k | 8 | paired | -0.04351 | -0.00254 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02780 | -0.00210 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03344 | -0.00118 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03344 | -0.00118 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.16385 | -0.00940 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03344 | -0.00118 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03344 | -0.00118 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.14406 | -0.00789 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03344 | -0.00118 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05463 | -0.00129 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.12611 | -0.01058 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03344 | -0.00118 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.16829 | -0.00973 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03344 | -0.00118 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0148 | 0.0333 | – | 585728 | – |
| 2 | – | – | 0.7863 | – | backward_elimination 0.0360, best_party 0.0457, cost_aware 0.0479, diversity_selection 0.0374, dynamic_selection 0.1538, equal_weights 0.1768, exhaustive_selection 0.0338, forward_selection 0.0304, learned_weights 0.1635, stacking 0.1658, threshold 0.0574, top_k 0.0348 | 6094848 | – |
| 3 | – | – | 0.8780 | – | backward_elimination 0.0360, best_party 0.0413, cost_aware 0.0362, diversity_selection 0.0351, dynamic_selection 0.1968, equal_weights 0.2334, exhaustive_selection 0.0528, forward_selection 0.0465, learned_weights 0.1725, stacking 0.1818, threshold 0.0378, top_k 0.0408 | 5537792 | – |
| 4 | – | – | 0.4377 | 0.0658 | – | – | – |
| 5 | – | – | 0.8793 | 0.0863 | – | – | – |
| 6 | – | – | 0.0143 | 0.0344 | – | 98304 | – |
| 7 | – | – | 0.0150 | 0.0355 | – | 561152 | – |
| 8 | – | – | 0.4225 | 0.0637 | – | – | – |
| 9 | – | – | 0.7310 | – | backward_elimination 0.0374, best_party 0.0803, cost_aware 0.0742, diversity_selection 0.0565, dynamic_selection 0.2567, equal_weights 0.1336, exhaustive_selection 0.0239, forward_selection 0.0485, learned_weights 0.1930, stacking 0.2221, threshold 0.0662, top_k 0.0333 | 5517312 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
