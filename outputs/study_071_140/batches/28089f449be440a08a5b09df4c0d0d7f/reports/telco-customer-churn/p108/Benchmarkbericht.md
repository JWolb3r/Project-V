# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70561 | 0.78637 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70561 | 0.78637 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70561 | 0.78637 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67802 | 0.78495 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.63322 | 0.78353 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67062 | 0.79134 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70561 | 0.78637 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70561 | 0.78637 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68691 | 0.79347 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70412 | 0.79134 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67062 | 0.79134 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70561 | 0.78637 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71211 | 0.79631 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71211 | 0.79631 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71211 | 0.79631 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70148 | 0.79063 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66679 | 0.78353 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68435 | 0.78282 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71211 | 0.79631 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71211 | 0.79631 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70484 | 0.79276 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72684 | 0.80057 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68435 | 0.78282 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71211 | 0.79631 |
| 4 | telco-customer-churn | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71211 | 0.79631 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69676 | 0.78850 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69676 | 0.78850 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69676 | 0.78850 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69676 | 0.78850 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65637 | 0.78708 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69251 | 0.79844 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69676 | 0.78850 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69676 | 0.78850 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70426 | 0.79489 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70878 | 0.79418 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69676 | 0.78850 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69676 | 0.78850 |
| 6 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 7 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 8 | telco-customer-churn | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.63188 | 0.75869 |
| 9 | telco-customer-churn | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69676 | 0.78850 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.01658 | -0.01348 |
| 2 | best_party | 1 | paired | -0.01658 | -0.01348 |
| 2 | cost_aware | 1 | paired | -0.01658 | -0.01348 |
| 2 | diversity_selection | 1 | paired | -0.04417 | -0.01490 |
| 2 | dynamic_selection | 1 | paired | -0.08897 | -0.01632 |
| 2 | equal_weights | 1 | paired | -0.05157 | -0.00852 |
| 2 | exhaustive_selection | 1 | paired | -0.01658 | -0.01348 |
| 2 | forward_selection | 1 | paired | -0.01658 | -0.01348 |
| 2 | learned_weights | 1 | paired | -0.03528 | -0.00639 |
| 2 | stacking | 1 | paired | -0.01807 | -0.00852 |
| 2 | threshold | 1 | paired | -0.05157 | -0.00852 |
| 2 | top_k | 1 | paired | -0.01658 | -0.01348 |
| 3 | backward_elimination | 7 | paired | -0.02707 | -0.01136 |
| 3 | best_party | 7 | paired | -0.02707 | -0.01136 |
| 3 | cost_aware | 7 | paired | -0.02707 | -0.01136 |
| 3 | diversity_selection | 7 | paired | -0.03770 | -0.01703 |
| 3 | dynamic_selection | 7 | paired | -0.07239 | -0.02413 |
| 3 | equal_weights | 7 | paired | -0.05483 | -0.02484 |
| 3 | exhaustive_selection | 7 | paired | -0.02707 | -0.01136 |
| 3 | forward_selection | 7 | paired | -0.02707 | -0.01136 |
| 3 | learned_weights | 7 | paired | -0.03434 | -0.01490 |
| 3 | stacking | 7 | paired | -0.01234 | -0.00710 |
| 3 | threshold | 7 | paired | -0.05483 | -0.02484 |
| 3 | top_k | 7 | paired | -0.02707 | -0.01136 |
| 4 | – | 7 | paired | -0.02707 | -0.01136 |
| 5 | backward_elimination | 6 | paired | -0.04495 | -0.02484 |
| 5 | best_party | 6 | paired | -0.04495 | -0.02484 |
| 5 | cost_aware | 6 | paired | -0.04495 | -0.02484 |
| 5 | diversity_selection | 6 | paired | -0.04495 | -0.02484 |
| 5 | dynamic_selection | 6 | paired | -0.08534 | -0.02626 |
| 5 | equal_weights | 6 | paired | -0.04921 | -0.01490 |
| 5 | exhaustive_selection | 6 | paired | -0.04495 | -0.02484 |
| 5 | forward_selection | 6 | paired | -0.04495 | -0.02484 |
| 5 | learned_weights | 6 | paired | -0.03746 | -0.01845 |
| 5 | stacking | 6 | paired | -0.03293 | -0.01916 |
| 5 | threshold | 6 | paired | -0.04495 | -0.02484 |
| 5 | top_k | 6 | paired | -0.04495 | -0.02484 |
| 8 | – | 1 | paired | -0.09032 | -0.04116 |
| 9 | – | 6 | paired | -0.04495 | -0.02484 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02954 | -0.01656 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03569 | -0.01325 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02954 | -0.01656 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02954 | -0.01656 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02111 | -0.01159 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05045 | -0.01940 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02954 | -0.01656 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02954 | -0.01656 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05187 | -0.01609 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.08223 | -0.02224 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05411 | -0.02579 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02954 | -0.01656 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04228 | -0.01893 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0580 | 0.0109 | – | – | – |
| 2 | – | – | 0.0687 | – | backward_elimination 0.0058, best_party 0.0051, cost_aware 0.0048, diversity_selection 0.0093, dynamic_selection 0.0138, equal_weights 0.0141, exhaustive_selection 0.0044, forward_selection 0.0047, learned_weights 0.0128, stacking 0.0136, threshold 0.0135, top_k 0.0045 | – | – |
| 3 | – | – | 0.0667 | – | backward_elimination 0.0048, best_party 0.0052, cost_aware 0.0050, diversity_selection 0.0099, dynamic_selection 0.0145, equal_weights 0.0140, exhaustive_selection 0.0049, forward_selection 0.0048, learned_weights 0.0137, stacking 0.0133, threshold 0.0128, top_k 0.0047 | – | – |
| 4 | – | – | 0.0022 | 0.0063 | – | – | – |
| 5 | – | – | 0.0687 | – | backward_elimination 0.0050, best_party 0.0049, cost_aware 0.0046, diversity_selection 0.0047, dynamic_selection 0.0143, equal_weights 0.0137, exhaustive_selection 0.0048, forward_selection 0.0047, learned_weights 0.0133, stacking 0.0135, threshold 0.0044, top_k 0.0047 | – | – |
| 6 | – | – | 0.0595 | 0.0119 | – | – | – |
| 7 | – | – | 0.0729 | 0.0107 | – | – | – |
| 8 | – | – | 0.0023 | 0.0069 | – | – | – |
| 9 | – | – | 0.0022 | 0.0065 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
