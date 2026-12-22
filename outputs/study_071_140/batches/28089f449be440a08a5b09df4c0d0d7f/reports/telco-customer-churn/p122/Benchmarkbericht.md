# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71873 | 0.79631 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71873 | 0.79631 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71873 | 0.79631 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72384 | 0.80696 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68727 | 0.79631 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72384 | 0.80696 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71873 | 0.79631 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71873 | 0.79631 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72757 | 0.80767 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72118 | 0.80554 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72384 | 0.80696 |
| 1 | telco-customer-churn | xgboost | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71873 | 0.79631 |
| 2 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 3 | telco-customer-churn | xgboost | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70613 | 0.78566 |
| 4 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 5 | telco-customer-churn | xgboost | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72510 | 0.80341 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72510 | 0.80341 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72510 | 0.80341 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72510 | 0.80341 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71444 | 0.80128 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65376 | 0.78637 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71444 | 0.80128 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72510 | 0.80341 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72510 | 0.80341 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72382 | 0.80270 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71844 | 0.80341 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71444 | 0.80128 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72510 | 0.80341 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71735 | 0.79489 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71735 | 0.79489 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71735 | 0.79489 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71735 | 0.79489 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65738 | 0.78921 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70290 | 0.79844 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71735 | 0.79489 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71735 | 0.79489 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71538 | 0.80554 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71741 | 0.80625 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70290 | 0.79844 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71735 | 0.79489 |
| 8 | telco-customer-churn | xgboost | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71735 | 0.79489 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.02736 | -0.01774 |
| 1 | best_party | 4 | paired | -0.02736 | -0.01774 |
| 1 | cost_aware | 4 | paired | -0.02736 | -0.01774 |
| 1 | diversity_selection | 4 | paired | -0.02225 | -0.00710 |
| 1 | dynamic_selection | 4 | paired | -0.05881 | -0.01774 |
| 1 | equal_weights | 4 | paired | -0.02225 | -0.00710 |
| 1 | exhaustive_selection | 4 | paired | -0.02736 | -0.01774 |
| 1 | forward_selection | 4 | paired | -0.02736 | -0.01774 |
| 1 | learned_weights | 4 | paired | -0.01851 | -0.00639 |
| 1 | stacking | 4 | paired | -0.02490 | -0.00852 |
| 1 | threshold | 4 | paired | -0.02225 | -0.00710 |
| 1 | top_k | 4 | paired | -0.02736 | -0.01774 |
| 3 | – | 4 | paired | -0.03995 | -0.02839 |
| 5 | – | 2 | paired | +0.00270 | +0.00852 |
| 6 | backward_elimination | 2 | paired | +0.00270 | +0.00852 |
| 6 | best_party | 2 | paired | +0.00270 | +0.00852 |
| 6 | cost_aware | 2 | paired | +0.00270 | +0.00852 |
| 6 | diversity_selection | 2 | paired | -0.00797 | +0.00639 |
| 6 | dynamic_selection | 2 | paired | -0.06864 | -0.00852 |
| 6 | equal_weights | 2 | paired | -0.00797 | +0.00639 |
| 6 | exhaustive_selection | 2 | paired | +0.00270 | +0.00852 |
| 6 | forward_selection | 2 | paired | +0.00270 | +0.00852 |
| 6 | learned_weights | 2 | paired | +0.00141 | +0.00781 |
| 6 | stacking | 2 | paired | -0.00396 | +0.00852 |
| 6 | threshold | 2 | paired | -0.00797 | +0.00639 |
| 6 | top_k | 2 | paired | +0.00270 | +0.00852 |
| 7 | backward_elimination | 9 | paired | +0.01480 | +0.00852 |
| 7 | best_party | 9 | paired | +0.01480 | +0.00852 |
| 7 | cost_aware | 9 | paired | +0.01480 | +0.00852 |
| 7 | diversity_selection | 9 | paired | +0.01480 | +0.00852 |
| 7 | dynamic_selection | 9 | paired | -0.04516 | +0.00284 |
| 7 | equal_weights | 9 | paired | +0.00036 | +0.01207 |
| 7 | exhaustive_selection | 9 | paired | +0.01480 | +0.00852 |
| 7 | forward_selection | 9 | paired | +0.01480 | +0.00852 |
| 7 | learned_weights | 9 | paired | +0.01284 | +0.01916 |
| 7 | stacking | 9 | paired | +0.01487 | +0.01987 |
| 7 | threshold | 9 | paired | +0.00036 | +0.01207 |
| 7 | top_k | 9 | paired | +0.01480 | +0.00852 |
| 8 | – | 9 | paired | +0.01480 | +0.00852 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00466 | +0.00662 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00328 | -0.00024 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00328 | -0.00024 |
| xgboost | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00995 | +0.00379 |
| xgboost | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00328 | -0.00024 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05754 | -0.00781 |
| xgboost | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00142 | +0.00686 |
| xgboost | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00748 | -0.00379 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00514 | +0.00260 |
| xgboost | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00328 | -0.00024 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00328 | -0.00024 |
| xgboost | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00328 | -0.00024 |
| xgboost | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00995 | +0.00379 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0851 | – | backward_elimination 0.0073, best_party 0.0062, cost_aware 0.0063, diversity_selection 0.0129, dynamic_selection 0.0128, equal_weights 0.0132, exhaustive_selection 0.0064, forward_selection 0.0063, learned_weights 0.0127, stacking 0.0122, threshold 0.0128, top_k 0.0064 | – | – |
| 2 | – | – | 0.0901 | 0.0132 | – | – | – |
| 3 | – | – | 0.0036 | 0.0093 | – | – | – |
| 4 | – | – | 0.0888 | 0.0129 | – | – | – |
| 5 | – | – | 0.0034 | 0.0083 | – | – | – |
| 6 | – | – | 0.0785 | – | backward_elimination 0.0073, best_party 0.0067, cost_aware 0.0070, diversity_selection 0.0124, dynamic_selection 0.0125, equal_weights 0.0125, exhaustive_selection 0.0064, forward_selection 0.0068, learned_weights 0.0124, stacking 0.0126, threshold 0.0124, top_k 0.0066 | – | – |
| 7 | – | – | 0.0858 | – | backward_elimination 0.0070, best_party 0.0064, cost_aware 0.0062, diversity_selection 0.0068, dynamic_selection 0.0133, equal_weights 0.0122, exhaustive_selection 0.0062, forward_selection 0.0068, learned_weights 0.0122, stacking 0.0123, threshold 0.0126, top_k 0.0065 | – | – |
| 8 | – | – | 0.0038 | 0.0086 | – | – | – |
| 9 | – | – | 0.1006 | 0.0121 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
