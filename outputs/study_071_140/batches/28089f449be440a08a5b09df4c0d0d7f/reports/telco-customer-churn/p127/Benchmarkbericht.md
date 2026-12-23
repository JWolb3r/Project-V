# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 2 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 3 | telco-customer-churn | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72783 | 0.80270 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72783 | 0.80270 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72783 | 0.80270 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72783 | 0.80270 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72783 | 0.80270 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68555 | 0.79205 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72933 | 0.80767 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72783 | 0.80270 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72783 | 0.80270 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73446 | 0.81050 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72189 | 0.80625 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72933 | 0.80767 |
| 4 | telco-customer-churn | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72783 | 0.80270 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72894 | 0.80554 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72894 | 0.80554 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72894 | 0.80554 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71726 | 0.79844 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69380 | 0.80057 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71726 | 0.79844 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72894 | 0.80554 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72894 | 0.80554 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72274 | 0.80341 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71438 | 0.80057 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71726 | 0.79844 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72894 | 0.80554 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73814 | 0.80767 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73814 | 0.80767 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73814 | 0.80767 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73814 | 0.80767 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71257 | 0.80270 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72838 | 0.80270 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73814 | 0.80767 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73814 | 0.80767 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73159 | 0.80483 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71899 | 0.80270 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72838 | 0.80270 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73814 | 0.80767 |
| 7 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |
| 8 | telco-customer-churn | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73814 | 0.80767 |
| 9 | telco-customer-churn | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72894 | 0.80554 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.01825 | -0.01136 |
| 4 | backward_elimination | 2 | paired | -0.01825 | -0.01136 |
| 4 | best_party | 2 | paired | -0.01825 | -0.01136 |
| 4 | cost_aware | 2 | paired | -0.01825 | -0.01136 |
| 4 | diversity_selection | 2 | paired | -0.01825 | -0.01136 |
| 4 | dynamic_selection | 2 | paired | -0.06053 | -0.02200 |
| 4 | equal_weights | 2 | paired | -0.01675 | -0.00639 |
| 4 | exhaustive_selection | 2 | paired | -0.01825 | -0.01136 |
| 4 | forward_selection | 2 | paired | -0.01825 | -0.01136 |
| 4 | learned_weights | 2 | paired | -0.01162 | -0.00355 |
| 4 | stacking | 2 | paired | -0.02419 | -0.00781 |
| 4 | threshold | 2 | paired | -0.01675 | -0.00639 |
| 4 | top_k | 2 | paired | -0.01825 | -0.01136 |
| 5 | backward_elimination | 7 | paired | +0.02640 | +0.01916 |
| 5 | best_party | 7 | paired | +0.02640 | +0.01916 |
| 5 | cost_aware | 7 | paired | +0.02640 | +0.01916 |
| 5 | diversity_selection | 7 | paired | +0.01471 | +0.01207 |
| 5 | dynamic_selection | 7 | paired | -0.00874 | +0.01419 |
| 5 | equal_weights | 7 | paired | +0.01471 | +0.01207 |
| 5 | exhaustive_selection | 7 | paired | +0.02640 | +0.01916 |
| 5 | forward_selection | 7 | paired | +0.02640 | +0.01916 |
| 5 | learned_weights | 7 | paired | +0.02020 | +0.01703 |
| 5 | stacking | 7 | paired | +0.01184 | +0.01419 |
| 5 | threshold | 7 | paired | +0.01471 | +0.01207 |
| 5 | top_k | 7 | paired | +0.02640 | +0.01916 |
| 6 | backward_elimination | 1 | paired | +0.01574 | +0.01278 |
| 6 | best_party | 1 | paired | +0.01574 | +0.01278 |
| 6 | cost_aware | 1 | paired | +0.01574 | +0.01278 |
| 6 | diversity_selection | 1 | paired | +0.01574 | +0.01278 |
| 6 | dynamic_selection | 1 | paired | -0.00984 | +0.00781 |
| 6 | equal_weights | 1 | paired | +0.00598 | +0.00781 |
| 6 | exhaustive_selection | 1 | paired | +0.01574 | +0.01278 |
| 6 | forward_selection | 1 | paired | +0.01574 | +0.01278 |
| 6 | learned_weights | 1 | paired | +0.00918 | +0.00994 |
| 6 | stacking | 1 | paired | -0.00341 | +0.00781 |
| 6 | threshold | 1 | paired | +0.00598 | +0.00781 |
| 6 | top_k | 1 | paired | +0.01574 | +0.01278 |
| 8 | – | 1 | paired | +0.01574 | +0.01278 |
| 9 | – | 7 | paired | +0.02640 | +0.01916 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00796 | +0.00686 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00131 | +0.00449 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00592 | +0.00781 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00131 | +0.00449 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00796 | +0.00686 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02637 | +0.00000 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00526 | +0.00473 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00796 | +0.00686 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00796 | +0.00686 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00796 | +0.00686 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00796 | +0.00686 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00796 | +0.00686 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00407 | +0.00449 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0919 | 0.0135 | – | – | – |
| 2 | – | – | 0.0845 | 0.0123 | – | – | – |
| 3 | – | – | 0.0041 | 0.0115 | – | – | – |
| 4 | – | – | 0.1076 | – | backward_elimination 0.0130, best_party 0.0112, cost_aware 0.0100, diversity_selection 0.0094, dynamic_selection 0.0181, equal_weights 0.0175, exhaustive_selection 0.0095, forward_selection 0.0092, learned_weights 0.0172, stacking 0.0168, threshold 0.0188, top_k 0.0086 | – | – |
| 5 | – | – | 0.0822 | – | backward_elimination 0.0093, best_party 0.0096, cost_aware 0.0091, diversity_selection 0.0181, dynamic_selection 0.0172, equal_weights 0.0182, exhaustive_selection 0.0094, forward_selection 0.0090, learned_weights 0.0171, stacking 0.0176, threshold 0.0170, top_k 0.0095 | – | – |
| 6 | – | – | 0.0896 | – | backward_elimination 0.0107, best_party 0.0105, cost_aware 0.0099, diversity_selection 0.0099, dynamic_selection 0.0196, equal_weights 0.0195, exhaustive_selection 0.0102, forward_selection 0.0093, learned_weights 0.0188, stacking 0.0191, threshold 0.0178, top_k 0.0095 | – | – |
| 7 | – | – | 0.0955 | 0.0125 | – | – | – |
| 8 | – | – | 0.0040 | 0.0116 | – | – | – |
| 9 | – | – | 0.0040 | 0.0111 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
