# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72784 | 0.79773 |
| 2 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 3 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 4 | telco-customer-churn | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72255 | 0.79560 |
| 5 | telco-customer-churn | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71362 | 0.79347 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70962 | 0.79702 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69473 | 0.78495 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69473 | 0.78495 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70962 | 0.79702 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68675 | 0.79915 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71893 | 0.80908 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70962 | 0.79702 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70962 | 0.79702 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70845 | 0.80057 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72110 | 0.80483 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71893 | 0.80908 |
| 6 | telco-customer-churn | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70962 | 0.79702 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70016 | 0.79134 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70016 | 0.79134 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70016 | 0.79134 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71871 | 0.80625 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.65472 | 0.79063 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68179 | 0.79489 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70016 | 0.79134 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70016 | 0.79134 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70845 | 0.80057 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70832 | 0.79702 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71871 | 0.80625 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70016 | 0.79134 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72255 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72255 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72255 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72255 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.67172 | 0.79063 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.67936 | 0.78637 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72255 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72255 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72224 | 0.80412 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72083 | 0.80270 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.67936 | 0.78637 |
| 8 | telco-customer-churn | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72255 | 0.79560 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.01824 | -0.01632 |
| 4 | – | 2 | paired | +0.00014 | +0.00071 |
| 5 | – | 9 | paired | +0.01108 | +0.00710 |
| 6 | backward_elimination | 3 | paired | -0.03646 | -0.01703 |
| 6 | best_party | 3 | paired | -0.05135 | -0.02910 |
| 6 | cost_aware | 3 | paired | -0.05135 | -0.02910 |
| 6 | diversity_selection | 3 | paired | -0.03646 | -0.01703 |
| 6 | dynamic_selection | 3 | paired | -0.05933 | -0.01490 |
| 6 | equal_weights | 3 | paired | -0.02715 | -0.00497 |
| 6 | exhaustive_selection | 3 | paired | -0.03646 | -0.01703 |
| 6 | forward_selection | 3 | paired | -0.03646 | -0.01703 |
| 6 | learned_weights | 3 | paired | -0.03763 | -0.01348 |
| 6 | stacking | 3 | paired | -0.02498 | -0.00923 |
| 6 | threshold | 3 | paired | -0.02715 | -0.00497 |
| 6 | top_k | 3 | paired | -0.03646 | -0.01703 |
| 7 | backward_elimination | 9 | paired | -0.00238 | +0.00497 |
| 7 | best_party | 9 | paired | -0.00238 | +0.00497 |
| 7 | cost_aware | 9 | paired | -0.00238 | +0.00497 |
| 7 | diversity_selection | 9 | paired | +0.01617 | +0.01987 |
| 7 | dynamic_selection | 9 | paired | -0.04782 | +0.00426 |
| 7 | equal_weights | 9 | paired | -0.02075 | +0.00852 |
| 7 | exhaustive_selection | 9 | paired | -0.00238 | +0.00497 |
| 7 | forward_selection | 9 | paired | -0.00238 | +0.00497 |
| 7 | learned_weights | 9 | paired | +0.00591 | +0.01419 |
| 7 | stacking | 9 | paired | +0.00578 | +0.01065 |
| 7 | threshold | 9 | paired | +0.01617 | +0.01987 |
| 7 | top_k | 9 | paired | -0.00238 | +0.00497 |
| 8 | backward_elimination | 2 | paired | +0.00014 | +0.00071 |
| 8 | best_party | 2 | paired | +0.00014 | +0.00071 |
| 8 | cost_aware | 2 | paired | +0.00014 | +0.00071 |
| 8 | diversity_selection | 2 | paired | +0.00014 | +0.00071 |
| 8 | dynamic_selection | 2 | paired | -0.05068 | -0.00426 |
| 8 | equal_weights | 2 | paired | -0.04305 | -0.00852 |
| 8 | exhaustive_selection | 2 | paired | +0.00014 | +0.00071 |
| 8 | forward_selection | 2 | paired | +0.00014 | +0.00071 |
| 8 | learned_weights | 2 | paired | -0.00017 | +0.00923 |
| 8 | stacking | 2 | paired | -0.00157 | +0.00781 |
| 8 | threshold | 2 | paired | -0.04305 | -0.00852 |
| 8 | top_k | 2 | paired | +0.00014 | +0.00071 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01063 | +0.00331 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01786 | -0.00781 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00672 | +0.00118 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01290 | -0.00379 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05261 | -0.00497 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01786 | -0.00781 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01801 | +0.00213 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00692 | +0.00308 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00234 | -0.00284 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01290 | -0.00379 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01290 | -0.00379 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03032 | -0.00166 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01290 | -0.00379 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0033 | 0.0077 | – | – | – |
| 2 | – | – | 0.0882 | 0.0136 | – | – | – |
| 3 | – | – | 0.0894 | 0.0125 | – | – | – |
| 4 | – | – | 0.0032 | 0.0071 | – | – | – |
| 5 | – | – | 0.0034 | 0.0078 | – | – | – |
| 6 | – | – | 0.1018 | – | backward_elimination 0.0115, best_party 0.0047, cost_aware 0.0048, diversity_selection 0.0100, dynamic_selection 0.0148, equal_weights 0.0147, exhaustive_selection 0.0103, forward_selection 0.0103, learned_weights 0.0141, stacking 0.0145, threshold 0.0145, top_k 0.0103 | – | – |
| 7 | – | – | 0.0938 | – | backward_elimination 0.0053, best_party 0.0046, cost_aware 0.0049, diversity_selection 0.0099, dynamic_selection 0.0146, equal_weights 0.0142, exhaustive_selection 0.0049, forward_selection 0.0046, learned_weights 0.0153, stacking 0.0153, threshold 0.0099, top_k 0.0047 | – | – |
| 8 | – | – | 0.0954 | – | backward_elimination 0.0057, best_party 0.0056, cost_aware 0.0058, diversity_selection 0.0054, dynamic_selection 0.0151, equal_weights 0.0155, exhaustive_selection 0.0055, forward_selection 0.0056, learned_weights 0.0151, stacking 0.0161, threshold 0.0146, top_k 0.0059 | – | – |
| 9 | – | – | 0.0908 | 0.0113 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
