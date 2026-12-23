# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72640 | 0.79844 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72640 | 0.79844 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72640 | 0.79844 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72640 | 0.79844 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59205 | 0.76863 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64456 | 0.78070 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72640 | 0.79844 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72640 | 0.79844 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73134 | 0.80625 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72638 | 0.80412 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69739 | 0.79276 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72640 | 0.79844 |
| 2 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72464 | 0.80837 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73300 | 0.80625 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73300 | 0.80625 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72464 | 0.80837 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62571 | 0.78424 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.66769 | 0.79702 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72464 | 0.80837 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72464 | 0.80837 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72779 | 0.80908 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72970 | 0.80979 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72464 | 0.80837 |
| 3 | telco-customer-churn | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72464 | 0.80837 |
| 4 | telco-customer-churn | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72277 | 0.79986 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67947 | 0.78566 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72277 | 0.79986 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72277 | 0.79986 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67947 | 0.78566 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.57078 | 0.76508 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60972 | 0.77431 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67947 | 0.78566 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67947 | 0.78566 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71730 | 0.80483 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71813 | 0.80057 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64881 | 0.78424 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72277 | 0.79986 |
| 6 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 7 | telco-customer-churn | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72640 | 0.79844 |
| 8 | telco-customer-churn | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73300 | 0.80625 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.00400 | +0.00355 |
| 1 | best_party | 2 | paired | +0.00400 | +0.00355 |
| 1 | cost_aware | 2 | paired | +0.00400 | +0.00355 |
| 1 | diversity_selection | 2 | paired | +0.00400 | +0.00355 |
| 1 | dynamic_selection | 2 | paired | -0.13036 | -0.02626 |
| 1 | equal_weights | 2 | paired | -0.07785 | -0.01419 |
| 1 | exhaustive_selection | 2 | paired | +0.00400 | +0.00355 |
| 1 | forward_selection | 2 | paired | +0.00400 | +0.00355 |
| 1 | learned_weights | 2 | paired | +0.00893 | +0.01136 |
| 1 | stacking | 2 | paired | +0.00398 | +0.00923 |
| 1 | threshold | 2 | paired | -0.02501 | -0.00213 |
| 1 | top_k | 2 | paired | +0.00400 | +0.00355 |
| 3 | backward_elimination | 6 | paired | -0.02144 | -0.00568 |
| 3 | best_party | 6 | paired | -0.01309 | -0.00781 |
| 3 | cost_aware | 6 | paired | -0.01309 | -0.00781 |
| 3 | diversity_selection | 6 | paired | -0.02144 | -0.00568 |
| 3 | dynamic_selection | 6 | paired | -0.12037 | -0.02981 |
| 3 | equal_weights | 6 | paired | -0.07839 | -0.01703 |
| 3 | exhaustive_selection | 6 | paired | -0.02144 | -0.00568 |
| 3 | forward_selection | 6 | paired | -0.02144 | -0.00568 |
| 3 | learned_weights | 6 | paired | -0.01829 | -0.00497 |
| 3 | stacking | 6 | paired | -0.01638 | -0.00426 |
| 3 | threshold | 6 | paired | -0.02144 | -0.00568 |
| 3 | top_k | 6 | paired | -0.02144 | -0.00568 |
| 4 | – | 9 | paired | +0.02023 | +0.01348 |
| 5 | backward_elimination | 9 | paired | -0.02307 | -0.00071 |
| 5 | best_party | 9 | paired | +0.02023 | +0.01348 |
| 5 | cost_aware | 9 | paired | +0.02023 | +0.01348 |
| 5 | diversity_selection | 9 | paired | -0.02307 | -0.00071 |
| 5 | dynamic_selection | 9 | paired | -0.13176 | -0.02129 |
| 5 | equal_weights | 9 | paired | -0.09282 | -0.01207 |
| 5 | exhaustive_selection | 9 | paired | -0.02307 | -0.00071 |
| 5 | forward_selection | 9 | paired | -0.02307 | -0.00071 |
| 5 | learned_weights | 9 | paired | +0.01476 | +0.01845 |
| 5 | stacking | 9 | paired | +0.01559 | +0.01419 |
| 5 | threshold | 9 | paired | -0.05374 | -0.00213 |
| 5 | top_k | 9 | paired | +0.02023 | +0.01348 |
| 7 | – | 2 | paired | +0.00400 | +0.00355 |
| 8 | – | 6 | paired | -0.01309 | -0.00781 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01351 | -0.00095 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00180 | +0.00828 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00371 | +0.00308 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12750 | -0.02579 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01351 | -0.00095 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.08302 | -0.01443 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00371 | +0.00308 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00106 | +0.00639 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00371 | +0.00308 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03340 | -0.00331 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01351 | -0.00095 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00093 | +0.00379 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01351 | -0.00095 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0793 | – | backward_elimination 0.0209, best_party 0.0379, cost_aware 0.0309, diversity_selection 0.0220, dynamic_selection 0.0995, equal_weights 0.0959, exhaustive_selection 0.0184, forward_selection 0.0222, learned_weights 0.0900, stacking 0.1014, threshold 0.0565, top_k 0.0218 | 4784128 | – |
| 2 | – | – | 0.4726 | 0.1003 | – | – | – |
| 3 | – | – | 1.0096 | – | backward_elimination 0.0428, best_party 0.0310, cost_aware 0.0259, diversity_selection 0.0419, dynamic_selection 0.0980, equal_weights 0.0922, exhaustive_selection 0.0595, forward_selection 0.0485, learned_weights 0.1594, stacking 0.0879, threshold 0.0369, top_k 0.0379 | 5259264 | – |
| 4 | – | – | 0.0488 | 0.0316 | – | 28672 | – |
| 5 | – | – | 1.3322 | – | backward_elimination 0.0393, best_party 0.0284, cost_aware 0.0199, diversity_selection 0.0449, dynamic_selection 0.1610, equal_weights 0.1855, exhaustive_selection 0.0421, forward_selection 0.0396, learned_weights 0.0859, stacking 0.0784, threshold 0.0752, top_k 0.0194 | 5722112 | – |
| 6 | – | – | 0.4534 | 0.0397 | – | – | – |
| 7 | – | – | 0.1295 | 0.0513 | – | 24576 | – |
| 8 | – | – | 0.0544 | 0.0374 | – | 45056 | – |
| 9 | – | – | 0.8074 | 0.0698 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
