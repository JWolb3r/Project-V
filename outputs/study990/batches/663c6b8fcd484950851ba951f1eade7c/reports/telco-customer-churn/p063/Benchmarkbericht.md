# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69266 | 0.77928 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69266 | 0.77928 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69266 | 0.77928 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69464 | 0.78070 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64528 | 0.77928 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69464 | 0.78070 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69266 | 0.77928 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69266 | 0.77928 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70001 | 0.78637 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69673 | 0.79134 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69464 | 0.78070 |
| 1 | telco-customer-churn | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69266 | 0.77928 |
| 2 | telco-customer-churn | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65180 | 0.74450 |
| 3 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.71113 | 0.79276 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70804 | 0.79276 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70804 | 0.79276 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70804 | 0.79276 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70804 | 0.79276 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64786 | 0.78211 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70835 | 0.79773 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70804 | 0.79276 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70804 | 0.79276 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71704 | 0.80199 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71183 | 0.80128 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70804 | 0.79276 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70804 | 0.79276 |
| 5 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.70686 | 0.79418 |
| 6 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71813 | 0.80057 |
| 7 | telco-customer-churn | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65599 | 0.73101 |
| 8 | telco-customer-churn | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68264 | 0.77644 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68264 | 0.77644 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68264 | 0.77644 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68264 | 0.77644 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68264 | 0.77644 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64725 | 0.77928 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68972 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68264 | 0.77644 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68264 | 0.77644 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69325 | 0.78992 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68036 | 0.78495 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68972 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68264 | 0.77644 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.01847 | -0.01348 |
| 1 | best_party | 3 | paired | -0.01847 | -0.01348 |
| 1 | cost_aware | 3 | paired | -0.01847 | -0.01348 |
| 1 | diversity_selection | 3 | paired | -0.01650 | -0.01207 |
| 1 | dynamic_selection | 3 | paired | -0.06586 | -0.01348 |
| 1 | equal_weights | 3 | paired | -0.01650 | -0.01207 |
| 1 | exhaustive_selection | 3 | paired | -0.01847 | -0.01348 |
| 1 | forward_selection | 3 | paired | -0.01847 | -0.01348 |
| 1 | learned_weights | 3 | paired | -0.01112 | -0.00639 |
| 1 | stacking | 3 | paired | -0.01441 | -0.00142 |
| 1 | threshold | 3 | paired | -0.01650 | -0.01207 |
| 1 | top_k | 3 | paired | -0.01847 | -0.01348 |
| 2 | – | 6 | paired | -0.06633 | -0.05607 |
| 4 | backward_elimination | 6 | paired | -0.01009 | -0.00781 |
| 4 | best_party | 6 | paired | -0.01009 | -0.00781 |
| 4 | cost_aware | 6 | paired | -0.01009 | -0.00781 |
| 4 | diversity_selection | 6 | paired | -0.01009 | -0.00781 |
| 4 | dynamic_selection | 6 | paired | -0.07027 | -0.01845 |
| 4 | equal_weights | 6 | paired | -0.00978 | -0.00284 |
| 4 | exhaustive_selection | 6 | paired | -0.01009 | -0.00781 |
| 4 | forward_selection | 6 | paired | -0.01009 | -0.00781 |
| 4 | learned_weights | 6 | paired | -0.00108 | +0.00142 |
| 4 | stacking | 6 | paired | -0.00630 | +0.00071 |
| 4 | threshold | 6 | paired | -0.01009 | -0.00781 |
| 4 | top_k | 6 | paired | -0.01009 | -0.00781 |
| 7 | – | 3 | paired | -0.05514 | -0.06175 |
| 8 | – | 5 | paired | -0.02422 | -0.01774 |
| 9 | backward_elimination | 5 | paired | -0.02422 | -0.01774 |
| 9 | best_party | 5 | paired | -0.02422 | -0.01774 |
| 9 | cost_aware | 5 | paired | -0.02422 | -0.01774 |
| 9 | diversity_selection | 5 | paired | -0.02422 | -0.01774 |
| 9 | dynamic_selection | 5 | paired | -0.05961 | -0.01490 |
| 9 | equal_weights | 5 | paired | -0.01714 | -0.00568 |
| 9 | exhaustive_selection | 5 | paired | -0.02422 | -0.01774 |
| 9 | forward_selection | 5 | paired | -0.02422 | -0.01774 |
| 9 | learned_weights | 5 | paired | -0.01362 | -0.00426 |
| 9 | stacking | 5 | paired | -0.02650 | -0.00923 |
| 9 | threshold | 5 | paired | -0.01714 | -0.00568 |
| 9 | top_k | 5 | paired | -0.02422 | -0.01774 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01574 | -0.00331 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01759 | -0.01301 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01693 | -0.01254 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00861 | -0.00308 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06525 | -0.01561 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01759 | -0.01301 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01457 | -0.00852 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01759 | -0.01301 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01759 | -0.01301 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01447 | -0.00686 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01759 | -0.01301 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04856 | -0.04519 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01759 | -0.01301 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3354 | – | backward_elimination 0.0573, best_party 0.0536, cost_aware 0.0419, diversity_selection 0.2186, dynamic_selection 0.1409, equal_weights 0.1030, exhaustive_selection 0.0529, forward_selection 0.0497, learned_weights 0.1065, stacking 0.0989, threshold 0.1049, top_k 0.0525 | 6381568 | – |
| 2 | – | – | 0.1211 | 0.1086 | – | 20480 | – |
| 3 | – | – | 0.7280 | 0.0998 | – | – | – |
| 4 | – | – | 1.6069 | – | backward_elimination 0.0500, best_party 0.0581, cost_aware 0.0409, diversity_selection 0.0642, dynamic_selection 0.1144, equal_weights 0.1115, exhaustive_selection 0.0593, forward_selection 0.0597, learned_weights 0.0831, stacking 0.1067, threshold 0.0554, top_k 0.0617 | 5599232 | – |
| 5 | – | – | 0.8129 | 0.1316 | – | – | – |
| 6 | – | – | 0.6478 | 0.0770 | – | – | – |
| 7 | – | – | 0.0921 | 0.0590 | – | 73728 | – |
| 8 | – | – | 0.1088 | 0.0588 | – | 28672 | – |
| 9 | – | – | 1.3820 | – | backward_elimination 0.0402, best_party 0.0466, cost_aware 0.0699, diversity_selection 0.0418, dynamic_selection 0.1137, equal_weights 0.0860, exhaustive_selection 0.0377, forward_selection 0.0378, learned_weights 0.0818, stacking 0.1035, threshold 0.0785, top_k 0.0396 | 6029312 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
