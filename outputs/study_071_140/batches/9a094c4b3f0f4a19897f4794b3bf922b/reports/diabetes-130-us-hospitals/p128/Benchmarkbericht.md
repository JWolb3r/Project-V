# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37196 | 0.57801 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37196 | 0.57801 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37196 | 0.57801 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37196 | 0.57801 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.29987 | 0.56197 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34436 | 0.57712 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37196 | 0.57801 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37196 | 0.57801 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35834 | 0.58186 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.39725 | 0.59079 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37196 | 0.57801 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37196 | 0.57801 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33434 | 0.56146 |
| 3 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37196 | 0.57801 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36482 | 0.57505 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36482 | 0.57505 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36482 | 0.57505 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36482 | 0.57505 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31259 | 0.56835 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35482 | 0.58348 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36482 | 0.57505 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36482 | 0.57505 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35017 | 0.58013 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.40060 | 0.58914 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35482 | 0.58348 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36482 | 0.57505 |
| 5 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |
| 8 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36482 | 0.57505 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38252 | 0.58451 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38252 | 0.58451 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38252 | 0.58451 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38252 | 0.58451 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31129 | 0.56611 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34985 | 0.57922 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38252 | 0.58451 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38252 | 0.58451 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37409 | 0.58480 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.40044 | 0.58901 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38252 | 0.58451 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38252 | 0.58451 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.02405 | -0.01219 |
| 1 | best_party | 7 | paired | -0.02405 | -0.01219 |
| 1 | cost_aware | 7 | paired | -0.02405 | -0.01219 |
| 1 | diversity_selection | 7 | paired | -0.02405 | -0.01219 |
| 1 | dynamic_selection | 7 | paired | -0.09614 | -0.02823 |
| 1 | equal_weights | 7 | paired | -0.05166 | -0.01308 |
| 1 | exhaustive_selection | 7 | paired | -0.02405 | -0.01219 |
| 1 | forward_selection | 7 | paired | -0.02405 | -0.01219 |
| 1 | learned_weights | 7 | paired | -0.03767 | -0.00834 |
| 1 | stacking | 7 | paired | +0.00124 | +0.00059 |
| 1 | threshold | 7 | paired | -0.02405 | -0.01219 |
| 1 | top_k | 7 | paired | -0.02405 | -0.01219 |
| 2 | – | 5 | paired | -0.06119 | -0.02730 |
| 3 | – | 7 | paired | -0.02405 | -0.01219 |
| 4 | backward_elimination | 6 | paired | -0.02894 | -0.01724 |
| 4 | best_party | 6 | paired | -0.02894 | -0.01724 |
| 4 | cost_aware | 6 | paired | -0.02894 | -0.01724 |
| 4 | diversity_selection | 6 | paired | -0.02894 | -0.01724 |
| 4 | dynamic_selection | 6 | paired | -0.08117 | -0.02394 |
| 4 | equal_weights | 6 | paired | -0.03894 | -0.00882 |
| 4 | exhaustive_selection | 6 | paired | -0.02894 | -0.01724 |
| 4 | forward_selection | 6 | paired | -0.02894 | -0.01724 |
| 4 | learned_weights | 6 | paired | -0.04359 | -0.01217 |
| 4 | stacking | 6 | paired | +0.00685 | -0.00315 |
| 4 | threshold | 6 | paired | -0.03894 | -0.00882 |
| 4 | top_k | 6 | paired | -0.02894 | -0.01724 |
| 8 | – | 6 | paired | -0.02894 | -0.01724 |
| 9 | backward_elimination | 5 | paired | -0.01301 | -0.00426 |
| 9 | best_party | 5 | paired | -0.01301 | -0.00426 |
| 9 | cost_aware | 5 | paired | -0.01301 | -0.00426 |
| 9 | diversity_selection | 5 | paired | -0.01301 | -0.00426 |
| 9 | dynamic_selection | 5 | paired | -0.08424 | -0.02266 |
| 9 | equal_weights | 5 | paired | -0.04567 | -0.00954 |
| 9 | exhaustive_selection | 5 | paired | -0.01301 | -0.00426 |
| 9 | forward_selection | 5 | paired | -0.01301 | -0.00426 |
| 9 | learned_weights | 5 | paired | -0.02144 | -0.00396 |
| 9 | stacking | 5 | paired | +0.00491 | +0.00024 |
| 9 | threshold | 5 | paired | -0.01301 | -0.00426 |
| 9 | top_k | 5 | paired | -0.01301 | -0.00426 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04542 | -0.01048 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02200 | -0.01123 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02200 | -0.01123 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02200 | -0.01123 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02533 | -0.00842 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03806 | -0.01891 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.08718 | -0.02494 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00433 | -0.00077 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02200 | -0.01123 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02200 | -0.01123 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02200 | -0.01123 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02200 | -0.01123 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03423 | -0.00816 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.8114 | – | backward_elimination 0.1413, best_party 0.1305, cost_aware 0.1336, diversity_selection 0.1398, dynamic_selection 0.3012, equal_weights 0.2997, exhaustive_selection 0.1336, forward_selection 0.1409, learned_weights 0.3350, stacking 0.3120, threshold 0.1522, top_k 0.1877 | – | – |
| 2 | – | – | 0.0132 | 0.1955 | – | – | – |
| 3 | – | – | 0.0145 | 0.1672 | – | – | – |
| 4 | – | – | 11.3080 | – | backward_elimination 0.1659, best_party 0.1605, cost_aware 0.1673, diversity_selection 0.1700, dynamic_selection 0.2952, equal_weights 0.3182, exhaustive_selection 0.1547, forward_selection 0.1576, learned_weights 0.2988, stacking 0.3054, threshold 0.3106, top_k 0.1571 | – | – |
| 5 | – | – | 11.9719 | 0.2998 | – | – | – |
| 6 | – | – | 12.7504 | 0.3055 | – | – | – |
| 7 | – | – | 13.0188 | 0.3107 | – | – | – |
| 8 | – | – | 0.0149 | 0.2286 | – | – | – |
| 9 | – | – | 11.3577 | – | backward_elimination 0.1516, best_party 0.1410, cost_aware 0.1448, diversity_selection 0.1464, dynamic_selection 0.3069, equal_weights 0.3002, exhaustive_selection 0.1445, forward_selection 0.1449, learned_weights 0.3013, stacking 0.3078, threshold 0.1608, top_k 0.1431 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
