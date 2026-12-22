# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72101 | 0.79631 |
| 2 | telco-customer-churn | xgboost | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71319 | 0.79489 |
| 3 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72727 | 0.80270 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72101 | 0.79631 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72101 | 0.79631 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72727 | 0.80270 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69789 | 0.79773 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72727 | 0.80270 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72727 | 0.80270 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72727 | 0.80270 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73315 | 0.80696 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71612 | 0.79915 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72727 | 0.80270 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72727 | 0.80270 |
| 5 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73566 | 0.80837 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73566 | 0.80837 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73566 | 0.80837 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72907 | 0.80625 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71266 | 0.80483 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72907 | 0.80625 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73566 | 0.80837 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73566 | 0.80837 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72810 | 0.80412 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71929 | 0.80554 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72907 | 0.80625 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73566 | 0.80837 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71319 | 0.79489 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71319 | 0.79489 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71319 | 0.79489 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71596 | 0.79773 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68291 | 0.79347 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71596 | 0.79773 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71319 | 0.79489 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71319 | 0.79489 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72064 | 0.80128 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70495 | 0.79560 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71596 | 0.79773 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71319 | 0.79489 |
| 8 | telco-customer-churn | xgboost | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72019 | 0.79489 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.00139 | +0.00142 |
| 2 | – | 9 | paired | +0.01065 | +0.00852 |
| 4 | backward_elimination | 3 | paired | +0.00486 | +0.00781 |
| 4 | best_party | 3 | paired | -0.00139 | +0.00142 |
| 4 | cost_aware | 3 | paired | -0.00139 | +0.00142 |
| 4 | diversity_selection | 3 | paired | +0.00486 | +0.00781 |
| 4 | dynamic_selection | 3 | paired | -0.02452 | +0.00284 |
| 4 | equal_weights | 3 | paired | +0.00486 | +0.00781 |
| 4 | exhaustive_selection | 3 | paired | +0.00486 | +0.00781 |
| 4 | forward_selection | 3 | paired | +0.00486 | +0.00781 |
| 4 | learned_weights | 3 | paired | +0.01075 | +0.01207 |
| 4 | stacking | 3 | paired | -0.00628 | +0.00426 |
| 4 | threshold | 3 | paired | +0.00486 | +0.00781 |
| 4 | top_k | 3 | paired | +0.00486 | +0.00781 |
| 6 | backward_elimination | 5 | paired | -0.01042 | -0.00568 |
| 6 | best_party | 5 | paired | -0.01042 | -0.00568 |
| 6 | cost_aware | 5 | paired | -0.01042 | -0.00568 |
| 6 | diversity_selection | 5 | paired | -0.01701 | -0.00781 |
| 6 | dynamic_selection | 5 | paired | -0.03342 | -0.00923 |
| 6 | equal_weights | 5 | paired | -0.01701 | -0.00781 |
| 6 | exhaustive_selection | 5 | paired | -0.01042 | -0.00568 |
| 6 | forward_selection | 5 | paired | -0.01042 | -0.00568 |
| 6 | learned_weights | 5 | paired | -0.01798 | -0.00994 |
| 6 | stacking | 5 | paired | -0.02679 | -0.00852 |
| 6 | threshold | 5 | paired | -0.01701 | -0.00781 |
| 6 | top_k | 5 | paired | -0.01042 | -0.00568 |
| 7 | backward_elimination | 9 | paired | +0.01065 | +0.00852 |
| 7 | best_party | 9 | paired | +0.01065 | +0.00852 |
| 7 | cost_aware | 9 | paired | +0.01065 | +0.00852 |
| 7 | diversity_selection | 9 | paired | +0.01341 | +0.01136 |
| 7 | dynamic_selection | 9 | paired | -0.01963 | +0.00710 |
| 7 | equal_weights | 9 | paired | +0.01341 | +0.01136 |
| 7 | exhaustive_selection | 9 | paired | +0.01065 | +0.00852 |
| 7 | forward_selection | 9 | paired | +0.01065 | +0.00852 |
| 7 | learned_weights | 9 | paired | +0.01810 | +0.01490 |
| 7 | stacking | 9 | paired | +0.00241 | +0.00923 |
| 7 | threshold | 9 | paired | +0.01341 | +0.01136 |
| 7 | top_k | 9 | paired | +0.01065 | +0.00852 |
| 8 | – | 5 | paired | -0.02589 | -0.01916 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00039 | +0.00142 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00170 | +0.00355 |
| xgboost | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00554 | -0.00308 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00039 | +0.00142 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02586 | +0.00024 |
| xgboost | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01022 | +0.00166 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00170 | +0.00355 |
| xgboost | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00170 | +0.00355 |
| xgboost | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00170 | +0.00355 |
| xgboost | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00042 | +0.00379 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00042 | +0.00379 |
| xgboost | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00362 | +0.00568 |
| xgboost | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00042 | +0.00379 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0037 | 0.0104 | – | – | – |
| 2 | – | – | 0.0043 | 0.0123 | – | – | – |
| 3 | – | – | 0.0878 | 0.0123 | – | – | – |
| 4 | – | – | 0.0848 | – | backward_elimination 0.0179, best_party 0.0088, cost_aware 0.0087, diversity_selection 0.0168, dynamic_selection 0.0168, equal_weights 0.0174, exhaustive_selection 0.0173, forward_selection 0.0167, learned_weights 0.0168, stacking 0.0169, threshold 0.0167, top_k 0.0169 | – | – |
| 5 | – | – | 0.0920 | 0.0136 | – | – | – |
| 6 | – | – | 0.0871 | – | backward_elimination 0.0090, best_party 0.0083, cost_aware 0.0083, diversity_selection 0.0167, dynamic_selection 0.0162, equal_weights 0.0166, exhaustive_selection 0.0084, forward_selection 0.0080, learned_weights 0.0158, stacking 0.0159, threshold 0.0156, top_k 0.0079 | – | – |
| 7 | – | – | 0.0824 | – | backward_elimination 0.0101, best_party 0.0095, cost_aware 0.0099, diversity_selection 0.0178, dynamic_selection 0.0178, equal_weights 0.0180, exhaustive_selection 0.0094, forward_selection 0.0095, learned_weights 0.0176, stacking 0.0180, threshold 0.0196, top_k 0.0099 | – | – |
| 8 | – | – | 0.0037 | 0.0096 | – | – | – |
| 9 | – | – | 0.1195 | 0.0127 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
