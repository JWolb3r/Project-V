# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71905 | 0.79844 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72295 | 0.79773 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72295 | 0.79773 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71905 | 0.79844 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69923 | 0.79986 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71319 | 0.80199 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71905 | 0.79844 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71905 | 0.79844 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.73360 | 0.81192 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72828 | 0.80837 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71319 | 0.80199 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71905 | 0.79844 |
| 2 | telco-customer-churn | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72295 | 0.79773 |
| 3 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 4 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71460 | 0.79205 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68964 | 0.76934 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68964 | 0.76934 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71460 | 0.79205 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70910 | 0.79986 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.73921 | 0.81192 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71460 | 0.79205 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71460 | 0.79205 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72522 | 0.80412 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72404 | 0.80412 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.73921 | 0.81192 |
| 5 | telco-customer-churn | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71460 | 0.79205 |
| 6 | telco-customer-churn | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70208 | 0.78921 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70878 | 0.79418 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70457 | 0.78850 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70457 | 0.78850 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70878 | 0.79418 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69537 | 0.80057 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71389 | 0.80270 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70878 | 0.79418 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70878 | 0.79418 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70835 | 0.79773 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71154 | 0.79702 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71389 | 0.80270 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70878 | 0.79418 |
| 8 | telco-customer-churn | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72556 | 0.80270 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.02703 | -0.01561 |
| 1 | best_party | 4 | paired | -0.02313 | -0.01632 |
| 1 | cost_aware | 4 | paired | -0.02313 | -0.01632 |
| 1 | diversity_selection | 4 | paired | -0.02703 | -0.01561 |
| 1 | dynamic_selection | 4 | paired | -0.04685 | -0.01419 |
| 1 | equal_weights | 4 | paired | -0.03289 | -0.01207 |
| 1 | exhaustive_selection | 4 | paired | -0.02703 | -0.01561 |
| 1 | forward_selection | 4 | paired | -0.02703 | -0.01561 |
| 1 | learned_weights | 4 | paired | -0.01248 | -0.00213 |
| 1 | stacking | 4 | paired | -0.01781 | -0.00568 |
| 1 | threshold | 4 | paired | -0.03289 | -0.01207 |
| 1 | top_k | 4 | paired | -0.02703 | -0.01561 |
| 2 | – | 4 | paired | -0.02313 | -0.01632 |
| 5 | backward_elimination | 3 | paired | -0.00780 | -0.00284 |
| 5 | best_party | 3 | paired | -0.03276 | -0.02555 |
| 5 | cost_aware | 3 | paired | -0.03276 | -0.02555 |
| 5 | diversity_selection | 3 | paired | -0.00780 | -0.00284 |
| 5 | dynamic_selection | 3 | paired | -0.01330 | +0.00497 |
| 5 | equal_weights | 3 | paired | +0.01681 | +0.01703 |
| 5 | exhaustive_selection | 3 | paired | -0.00780 | -0.00284 |
| 5 | forward_selection | 3 | paired | -0.00780 | -0.00284 |
| 5 | learned_weights | 3 | paired | +0.00282 | +0.00923 |
| 5 | stacking | 3 | paired | +0.00164 | +0.00923 |
| 5 | threshold | 3 | paired | +0.01681 | +0.01703 |
| 5 | top_k | 3 | paired | -0.00780 | -0.00284 |
| 6 | – | 9 | paired | -0.00046 | +0.00284 |
| 7 | backward_elimination | 9 | paired | +0.00624 | +0.00781 |
| 7 | best_party | 9 | paired | +0.00203 | +0.00213 |
| 7 | cost_aware | 9 | paired | +0.00203 | +0.00213 |
| 7 | diversity_selection | 9 | paired | +0.00624 | +0.00781 |
| 7 | dynamic_selection | 9 | paired | -0.00717 | +0.01419 |
| 7 | equal_weights | 9 | paired | +0.01135 | +0.01632 |
| 7 | exhaustive_selection | 9 | paired | +0.00624 | +0.00781 |
| 7 | forward_selection | 9 | paired | +0.00624 | +0.00781 |
| 7 | learned_weights | 9 | paired | +0.00581 | +0.01136 |
| 7 | stacking | 9 | paired | +0.00900 | +0.01065 |
| 7 | threshold | 9 | paired | +0.01135 | +0.01632 |
| 7 | top_k | 9 | paired | +0.00624 | +0.00781 |
| 8 | – | 3 | paired | +0.00316 | +0.00781 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00239 | +0.00473 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00953 | -0.00355 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00129 | +0.00615 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00681 | -0.00189 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00953 | -0.00355 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02244 | +0.00166 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00953 | -0.00355 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01795 | -0.01325 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00158 | +0.00710 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00953 | -0.00355 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01795 | -0.01325 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00953 | -0.00355 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00158 | +0.00710 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1051 | – | backward_elimination 0.0171, best_party 0.0079, cost_aware 0.0088, diversity_selection 0.0150, dynamic_selection 0.0213, equal_weights 0.0207, exhaustive_selection 0.0151, forward_selection 0.0151, learned_weights 0.0213, stacking 0.0211, threshold 0.0202, top_k 0.0154 | – | – |
| 2 | – | – | 0.0038 | 0.0106 | – | – | – |
| 3 | – | – | 0.0872 | 0.0122 | – | – | – |
| 4 | – | – | 0.0961 | 0.0126 | – | – | – |
| 5 | – | – | 0.1061 | – | backward_elimination 0.0145, best_party 0.0073, cost_aware 0.0076, diversity_selection 0.0143, dynamic_selection 0.0219, equal_weights 0.0218, exhaustive_selection 0.0152, forward_selection 0.0154, learned_weights 0.0227, stacking 0.0227, threshold 0.0224, top_k 0.0151 | – | – |
| 6 | – | – | 0.0037 | 0.0096 | – | – | – |
| 7 | – | – | 0.0985 | – | backward_elimination 0.0156, best_party 0.0085, cost_aware 0.0079, diversity_selection 0.0159, dynamic_selection 0.0237, equal_weights 0.0227, exhaustive_selection 0.0294, forward_selection 0.0154, learned_weights 0.0229, stacking 0.0227, threshold 0.0238, top_k 0.0163 | – | – |
| 8 | – | – | 0.0039 | 0.0099 | – | – | – |
| 9 | – | – | 0.0981 | 0.0123 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
