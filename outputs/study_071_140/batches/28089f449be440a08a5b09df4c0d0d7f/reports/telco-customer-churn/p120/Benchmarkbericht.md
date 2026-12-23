# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70604 | 0.79134 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69859 | 0.78353 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69859 | 0.78353 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69859 | 0.78353 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69014 | 0.79844 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49313 | 0.74947 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.56939 | 0.76721 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69859 | 0.78353 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69859 | 0.78353 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69145 | 0.79418 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72110 | 0.80483 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69014 | 0.79844 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69859 | 0.78353 |
| 4 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70493 | 0.79489 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68512 | 0.78211 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68512 | 0.78211 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70493 | 0.79489 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.55620 | 0.76437 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.60706 | 0.77715 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70493 | 0.79489 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70493 | 0.79489 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70430 | 0.79773 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71665 | 0.79844 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68453 | 0.79347 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70493 | 0.79489 |
| 6 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 7 | telco-customer-churn | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70878 | 0.79418 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70878 | 0.79418 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52797 | 0.75586 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59558 | 0.76650 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70878 | 0.79418 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70878 | 0.79418 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70153 | 0.79347 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72797 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68181 | 0.79063 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70878 | 0.79418 |
| 9 | telco-customer-churn | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70176 | 0.78424 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.03567 | -0.02200 |
| 3 | backward_elimination | 4 | paired | -0.04313 | -0.02981 |
| 3 | best_party | 4 | paired | -0.04313 | -0.02981 |
| 3 | cost_aware | 4 | paired | -0.04313 | -0.02981 |
| 3 | diversity_selection | 4 | paired | -0.05158 | -0.01490 |
| 3 | dynamic_selection | 4 | paired | -0.24858 | -0.06388 |
| 3 | equal_weights | 4 | paired | -0.17232 | -0.04613 |
| 3 | exhaustive_selection | 4 | paired | -0.04313 | -0.02981 |
| 3 | forward_selection | 4 | paired | -0.04313 | -0.02981 |
| 3 | learned_weights | 4 | paired | -0.05026 | -0.01916 |
| 3 | stacking | 4 | paired | -0.02061 | -0.00852 |
| 3 | threshold | 4 | paired | -0.05158 | -0.01490 |
| 3 | top_k | 4 | paired | -0.04313 | -0.02981 |
| 5 | backward_elimination | 1 | paired | -0.01726 | -0.00497 |
| 5 | best_party | 1 | paired | -0.03707 | -0.01774 |
| 5 | cost_aware | 1 | paired | -0.03707 | -0.01774 |
| 5 | diversity_selection | 1 | paired | -0.01726 | -0.00497 |
| 5 | dynamic_selection | 1 | paired | -0.16599 | -0.03549 |
| 5 | equal_weights | 1 | paired | -0.11513 | -0.02271 |
| 5 | exhaustive_selection | 1 | paired | -0.01726 | -0.00497 |
| 5 | forward_selection | 1 | paired | -0.01726 | -0.00497 |
| 5 | learned_weights | 1 | paired | -0.01789 | -0.00213 |
| 5 | stacking | 1 | paired | -0.00554 | -0.00142 |
| 5 | threshold | 1 | paired | -0.03766 | -0.00639 |
| 5 | top_k | 1 | paired | -0.01726 | -0.00497 |
| 7 | – | 6 | paired | -0.02695 | -0.01987 |
| 8 | backward_elimination | 6 | paired | -0.03040 | -0.01348 |
| 8 | best_party | 6 | paired | -0.02695 | -0.01987 |
| 8 | cost_aware | 6 | paired | -0.02695 | -0.01987 |
| 8 | diversity_selection | 6 | paired | -0.03040 | -0.01348 |
| 8 | dynamic_selection | 6 | paired | -0.21121 | -0.05181 |
| 8 | equal_weights | 6 | paired | -0.14360 | -0.04116 |
| 8 | exhaustive_selection | 6 | paired | -0.03040 | -0.01348 |
| 8 | forward_selection | 6 | paired | -0.03040 | -0.01348 |
| 8 | learned_weights | 6 | paired | -0.03765 | -0.01419 |
| 8 | stacking | 6 | paired | -0.01122 | -0.00426 |
| 8 | threshold | 6 | paired | -0.05737 | -0.01703 |
| 8 | top_k | 6 | paired | -0.03040 | -0.01348 |
| 9 | – | 1 | paired | -0.02043 | -0.01561 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03026 | -0.01609 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.14368 | -0.03667 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.20859 | -0.05039 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03026 | -0.01609 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03571 | -0.02247 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03527 | -0.01183 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04887 | -0.01278 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02768 | -0.01916 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03026 | -0.01609 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03308 | -0.01112 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01246 | -0.00473 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03571 | -0.02247 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03026 | -0.01609 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0586 | 0.0111 | – | – | – |
| 2 | – | – | 0.0022 | 0.0058 | – | – | – |
| 3 | – | – | 0.1033 | – | backward_elimination 0.0049, best_party 0.0038, cost_aware 0.0036, diversity_selection 0.0070, dynamic_selection 0.0170, equal_weights 0.0163, exhaustive_selection 0.0036, forward_selection 0.0037, learned_weights 0.0168, stacking 0.0174, threshold 0.0072, top_k 0.0035 | – | – |
| 4 | – | – | 0.0560 | 0.0113 | – | – | – |
| 5 | – | – | 0.0962 | – | backward_elimination 0.0074, best_party 0.0033, cost_aware 0.0034, diversity_selection 0.0067, dynamic_selection 0.0171, equal_weights 0.0163, exhaustive_selection 0.0071, forward_selection 0.0066, learned_weights 0.0175, stacking 0.0165, threshold 0.0102, top_k 0.0069 | – | – |
| 6 | – | – | 0.0563 | 0.0125 | – | – | – |
| 7 | – | – | 0.0020 | 0.0053 | – | – | – |
| 8 | – | – | 0.1003 | – | backward_elimination 0.0072, best_party 0.0038, cost_aware 0.0040, diversity_selection 0.0069, dynamic_selection 0.0165, equal_weights 0.0166, exhaustive_selection 0.0067, forward_selection 0.0067, learned_weights 0.0162, stacking 0.0176, threshold 0.0104, top_k 0.0069 | – | – |
| 9 | – | – | 0.0021 | 0.0054 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
