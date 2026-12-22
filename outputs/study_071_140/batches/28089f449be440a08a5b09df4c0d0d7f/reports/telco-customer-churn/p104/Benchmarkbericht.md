# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67956 | 0.77928 |
| 1 | telco-customer-churn | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67956 | 0.77928 |
| 1 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67956 | 0.77928 |
| 1 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67956 | 0.77928 |
| 1 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.51255 | 0.75515 |
| 1 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58773 | 0.77005 |
| 1 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67956 | 0.77928 |
| 1 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67956 | 0.77928 |
| 1 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68193 | 0.78992 |
| 1 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70412 | 0.79134 |
| 1 | telco-customer-churn | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68263 | 0.79489 |
| 1 | telco-customer-churn | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67956 | 0.77928 |
| 2 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70284 | 0.79205 |
| 4 | telco-customer-churn | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66333 | 0.76650 |
| 5 | telco-customer-churn | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64502 | 0.76437 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69473 | 0.78566 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69473 | 0.78566 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69473 | 0.78566 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69742 | 0.79134 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65111 | 0.77928 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68189 | 0.78495 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69473 | 0.78566 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69473 | 0.78566 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69108 | 0.78992 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71628 | 0.79560 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68189 | 0.78495 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69473 | 0.78566 |
| 7 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 8 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70284 | 0.79205 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70284 | 0.79205 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70284 | 0.79205 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70638 | 0.80199 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66514 | 0.79134 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70047 | 0.80341 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70284 | 0.79205 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70284 | 0.79205 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70355 | 0.80128 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.73230 | 0.81121 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70047 | 0.80341 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70284 | 0.79205 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.04263 | -0.02058 |
| 1 | best_party | 2 | paired | -0.04263 | -0.02058 |
| 1 | cost_aware | 2 | paired | -0.04263 | -0.02058 |
| 1 | diversity_selection | 2 | paired | -0.04263 | -0.02058 |
| 1 | dynamic_selection | 2 | paired | -0.20964 | -0.04471 |
| 1 | equal_weights | 2 | paired | -0.13447 | -0.02981 |
| 1 | exhaustive_selection | 2 | paired | -0.04263 | -0.02058 |
| 1 | forward_selection | 2 | paired | -0.04263 | -0.02058 |
| 1 | learned_weights | 2 | paired | -0.04026 | -0.00994 |
| 1 | stacking | 2 | paired | -0.01807 | -0.00852 |
| 1 | threshold | 2 | paired | -0.03956 | -0.00497 |
| 1 | top_k | 2 | paired | -0.04263 | -0.02058 |
| 3 | – | 7 | paired | -0.03887 | -0.02129 |
| 4 | – | 8 | paired | -0.07586 | -0.04116 |
| 5 | – | 2 | paired | -0.07717 | -0.03549 |
| 6 | backward_elimination | 8 | paired | -0.04445 | -0.02200 |
| 6 | best_party | 8 | paired | -0.04445 | -0.02200 |
| 6 | cost_aware | 8 | paired | -0.04445 | -0.02200 |
| 6 | diversity_selection | 8 | paired | -0.04176 | -0.01632 |
| 6 | dynamic_selection | 8 | paired | -0.08807 | -0.02839 |
| 6 | equal_weights | 8 | paired | -0.05729 | -0.02271 |
| 6 | exhaustive_selection | 8 | paired | -0.04445 | -0.02200 |
| 6 | forward_selection | 8 | paired | -0.04445 | -0.02200 |
| 6 | learned_weights | 8 | paired | -0.04810 | -0.01774 |
| 6 | stacking | 8 | paired | -0.02290 | -0.01207 |
| 6 | threshold | 8 | paired | -0.05729 | -0.02271 |
| 6 | top_k | 8 | paired | -0.04445 | -0.02200 |
| 9 | backward_elimination | 7 | paired | -0.03887 | -0.02129 |
| 9 | best_party | 7 | paired | -0.03887 | -0.02129 |
| 9 | cost_aware | 7 | paired | -0.03887 | -0.02129 |
| 9 | diversity_selection | 7 | paired | -0.03533 | -0.01136 |
| 9 | dynamic_selection | 7 | paired | -0.07658 | -0.02200 |
| 9 | equal_weights | 7 | paired | -0.04125 | -0.00994 |
| 9 | exhaustive_selection | 7 | paired | -0.03887 | -0.02129 |
| 9 | forward_selection | 7 | paired | -0.03887 | -0.02129 |
| 9 | learned_weights | 7 | paired | -0.03817 | -0.01207 |
| 9 | stacking | 7 | paired | -0.00941 | -0.00213 |
| 9 | threshold | 7 | paired | -0.04125 | -0.00994 |
| 9 | top_k | 7 | paired | -0.03887 | -0.02129 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04198 | -0.02129 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01679 | -0.00757 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04218 | -0.01325 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04198 | -0.02129 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04198 | -0.02129 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04198 | -0.02129 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06396 | -0.03265 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12476 | -0.03170 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07767 | -0.02082 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04603 | -0.01254 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03991 | -0.01609 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04198 | -0.02129 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04198 | -0.02129 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0905 | – | backward_elimination 0.0061, best_party 0.0051, cost_aware 0.0045, diversity_selection 0.0042, dynamic_selection 0.0133, equal_weights 0.0138, exhaustive_selection 0.0041, forward_selection 0.0044, learned_weights 0.0136, stacking 0.0134, threshold 0.0088, top_k 0.0044 | – | – |
| 2 | – | – | 0.0659 | 0.0126 | – | – | – |
| 3 | – | – | 0.0027 | 0.0068 | – | – | – |
| 4 | – | – | 0.0023 | 0.0067 | – | – | – |
| 5 | – | – | 0.0030 | 0.0087 | – | – | – |
| 6 | – | – | 0.0668 | – | backward_elimination 0.0045, best_party 0.0044, cost_aware 0.0047, diversity_selection 0.0087, dynamic_selection 0.0137, equal_weights 0.0138, exhaustive_selection 0.0040, forward_selection 0.0045, learned_weights 0.0135, stacking 0.0140, threshold 0.0150, top_k 0.0045 | – | – |
| 7 | – | – | 0.0683 | 0.0136 | – | – | – |
| 8 | – | – | 0.0613 | 0.0121 | – | – | – |
| 9 | – | – | 0.0700 | – | backward_elimination 0.0053, best_party 0.0048, cost_aware 0.0048, diversity_selection 0.0088, dynamic_selection 0.0135, equal_weights 0.0132, exhaustive_selection 0.0047, forward_selection 0.0047, learned_weights 0.0140, stacking 0.0130, threshold 0.0135, top_k 0.0048 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
