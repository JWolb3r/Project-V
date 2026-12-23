# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 2 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 3 | telco-customer-churn | xgboost | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67134 | 0.76721 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71821 | 0.80128 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72779 | 0.80554 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72779 | 0.80554 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71821 | 0.80128 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67891 | 0.79276 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70361 | 0.79702 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71821 | 0.80128 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71821 | 0.80128 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71612 | 0.79915 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72144 | 0.80270 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70361 | 0.79702 |
| 4 | telco-customer-churn | xgboost | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71821 | 0.80128 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69540 | 0.78779 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71225 | 0.79205 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71225 | 0.79205 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69540 | 0.78779 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67333 | 0.79418 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69406 | 0.79844 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69540 | 0.78779 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69540 | 0.78779 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69741 | 0.79205 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70153 | 0.79347 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69406 | 0.79844 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69540 | 0.78779 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69946 | 0.78921 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72103 | 0.79986 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72103 | 0.79986 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69946 | 0.78921 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67715 | 0.79631 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70285 | 0.80057 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69946 | 0.78921 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69946 | 0.78921 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70154 | 0.79418 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70962 | 0.79702 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70285 | 0.80057 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69946 | 0.78921 |
| 7 | telco-customer-churn | xgboost | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70096 | 0.78211 |
| 8 | telco-customer-churn | xgboost | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71225 | 0.79205 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.07474 | -0.04684 |
| 4 | backward_elimination | 1 | paired | -0.00419 | +0.00639 |
| 4 | best_party | 1 | paired | +0.00539 | +0.01065 |
| 4 | cost_aware | 1 | paired | +0.00539 | +0.01065 |
| 4 | diversity_selection | 1 | paired | -0.00419 | +0.00639 |
| 4 | dynamic_selection | 1 | paired | -0.04349 | -0.00213 |
| 4 | equal_weights | 1 | paired | -0.01880 | +0.00213 |
| 4 | exhaustive_selection | 1 | paired | -0.00419 | +0.00639 |
| 4 | forward_selection | 1 | paired | -0.00419 | +0.00639 |
| 4 | learned_weights | 1 | paired | -0.00628 | +0.00426 |
| 4 | stacking | 1 | paired | -0.00096 | +0.00781 |
| 4 | threshold | 1 | paired | -0.01880 | +0.00213 |
| 4 | top_k | 1 | paired | -0.00419 | +0.00639 |
| 5 | backward_elimination | 9 | paired | -0.00714 | +0.00142 |
| 5 | best_party | 9 | paired | +0.00971 | +0.00568 |
| 5 | cost_aware | 9 | paired | +0.00971 | +0.00568 |
| 5 | diversity_selection | 9 | paired | -0.00714 | +0.00142 |
| 5 | dynamic_selection | 9 | paired | -0.02921 | +0.00781 |
| 5 | equal_weights | 9 | paired | -0.00848 | +0.01207 |
| 5 | exhaustive_selection | 9 | paired | -0.00714 | +0.00142 |
| 5 | forward_selection | 9 | paired | -0.00714 | +0.00142 |
| 5 | learned_weights | 9 | paired | -0.00513 | +0.00568 |
| 5 | stacking | 9 | paired | -0.00101 | +0.00710 |
| 5 | threshold | 9 | paired | -0.00848 | +0.01207 |
| 5 | top_k | 9 | paired | -0.00714 | +0.00142 |
| 6 | backward_elimination | 2 | paired | -0.04663 | -0.02484 |
| 6 | best_party | 2 | paired | -0.02506 | -0.01419 |
| 6 | cost_aware | 2 | paired | -0.02506 | -0.01419 |
| 6 | diversity_selection | 2 | paired | -0.04663 | -0.02484 |
| 6 | dynamic_selection | 2 | paired | -0.06893 | -0.01774 |
| 6 | equal_weights | 2 | paired | -0.04323 | -0.01348 |
| 6 | exhaustive_selection | 2 | paired | -0.04663 | -0.02484 |
| 6 | forward_selection | 2 | paired | -0.04663 | -0.02484 |
| 6 | learned_weights | 2 | paired | -0.04454 | -0.01987 |
| 6 | stacking | 2 | paired | -0.03646 | -0.01703 |
| 6 | threshold | 2 | paired | -0.04323 | -0.01348 |
| 6 | top_k | 2 | paired | -0.04663 | -0.02484 |
| 7 | – | 1 | paired | -0.02144 | -0.01278 |
| 8 | – | 9 | paired | +0.00971 | +0.00568 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01932 | -0.00568 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00332 | +0.00071 |
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01932 | -0.00568 |
| xgboost | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01865 | -0.00331 |
| xgboost | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02350 | +0.00024 |
| xgboost | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01932 | -0.00568 |
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01932 | -0.00568 |
| xgboost | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00332 | +0.00071 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04721 | -0.00402 |
| xgboost | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01281 | -0.00071 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02350 | +0.00024 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01932 | -0.00568 |
| xgboost | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02882 | -0.01798 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0927 | 0.0138 | – | – | – |
| 2 | – | – | 0.0891 | 0.0133 | – | – | – |
| 3 | – | – | 0.0034 | 0.0081 | – | – | – |
| 4 | – | – | 0.0966 | – | backward_elimination 0.0114, best_party 0.0053, cost_aware 0.0052, diversity_selection 0.0108, dynamic_selection 0.0153, equal_weights 0.0154, exhaustive_selection 0.0106, forward_selection 0.0098, learned_weights 0.0149, stacking 0.0145, threshold 0.0163, top_k 0.0110 | – | – |
| 5 | – | – | 0.0933 | – | backward_elimination 0.0107, best_party 0.0054, cost_aware 0.0055, diversity_selection 0.0103, dynamic_selection 0.0162, equal_weights 0.0160, exhaustive_selection 0.0096, forward_selection 0.0095, learned_weights 0.0146, stacking 0.0144, threshold 0.0155, top_k 0.0096 | – | – |
| 6 | – | – | 0.1015 | – | backward_elimination 0.0102, best_party 0.0051, cost_aware 0.0051, diversity_selection 0.0098, dynamic_selection 0.0150, equal_weights 0.0145, exhaustive_selection 0.0104, forward_selection 0.0108, learned_weights 0.0152, stacking 0.0158, threshold 0.0152, top_k 0.0104 | – | – |
| 7 | – | – | 0.0032 | 0.0070 | – | – | – |
| 8 | – | – | 0.0033 | 0.0076 | – | – | – |
| 9 | – | – | 0.0917 | 0.0122 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
