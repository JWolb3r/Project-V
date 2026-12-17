# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73331 | 0.80767 |
| 1 | telco-customer-churn | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73331 | 0.80767 |
| 1 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73331 | 0.80767 |
| 1 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73331 | 0.80767 |
| 1 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.72418 | 0.80979 |
| 1 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73518 | 0.81121 |
| 1 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73331 | 0.80767 |
| 1 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73331 | 0.80767 |
| 1 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73518 | 0.81121 |
| 1 | telco-customer-churn | random_forest | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73124 | 0.81192 |
| 1 | telco-customer-churn | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73518 | 0.81121 |
| 1 | telco-customer-churn | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73331 | 0.80767 |
| 2 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.71113 | 0.79276 |
| 3 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.70686 | 0.79418 |
| 4 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71813 | 0.80057 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70759 | 0.79560 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70759 | 0.79560 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70759 | 0.79560 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70759 | 0.79560 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68372 | 0.79347 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70962 | 0.79702 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70759 | 0.79560 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70759 | 0.79560 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71349 | 0.79773 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71170 | 0.79915 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70962 | 0.79702 |
| 5 | telco-customer-churn | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70759 | 0.79560 |
| 6 | telco-customer-churn | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73331 | 0.80767 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71059 | 0.79347 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71059 | 0.79347 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71059 | 0.79347 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71059 | 0.79347 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70153 | 0.79347 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71311 | 0.79418 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71059 | 0.79347 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71059 | 0.79347 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71311 | 0.79418 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70481 | 0.79205 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71311 | 0.79418 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71059 | 0.79347 |
| 8 | telco-customer-churn | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70759 | 0.79560 |
| 9 | telco-customer-churn | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71080 | 0.78992 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.01518 | +0.00710 |
| 1 | best_party | 4 | paired | +0.01518 | +0.00710 |
| 1 | cost_aware | 4 | paired | +0.01518 | +0.00710 |
| 1 | diversity_selection | 4 | paired | +0.01518 | +0.00710 |
| 1 | dynamic_selection | 4 | paired | +0.00605 | +0.00923 |
| 1 | equal_weights | 4 | paired | +0.01705 | +0.01065 |
| 1 | exhaustive_selection | 4 | paired | +0.01518 | +0.00710 |
| 1 | forward_selection | 4 | paired | +0.01518 | +0.00710 |
| 1 | learned_weights | 4 | paired | +0.01705 | +0.01065 |
| 1 | stacking | 4 | paired | +0.01311 | +0.01136 |
| 1 | threshold | 4 | paired | +0.01705 | +0.01065 |
| 1 | top_k | 4 | paired | +0.01518 | +0.00710 |
| 5 | backward_elimination | 3 | paired | +0.00073 | +0.00142 |
| 5 | best_party | 3 | paired | +0.00073 | +0.00142 |
| 5 | cost_aware | 3 | paired | +0.00073 | +0.00142 |
| 5 | diversity_selection | 3 | paired | +0.00073 | +0.00142 |
| 5 | dynamic_selection | 3 | paired | -0.02314 | -0.00071 |
| 5 | equal_weights | 3 | paired | +0.00276 | +0.00284 |
| 5 | exhaustive_selection | 3 | paired | +0.00073 | +0.00142 |
| 5 | forward_selection | 3 | paired | +0.00073 | +0.00142 |
| 5 | learned_weights | 3 | paired | +0.00663 | +0.00355 |
| 5 | stacking | 3 | paired | +0.00484 | +0.00497 |
| 5 | threshold | 3 | paired | +0.00276 | +0.00284 |
| 5 | top_k | 3 | paired | +0.00073 | +0.00142 |
| 6 | – | 4 | paired | +0.01518 | +0.00710 |
| 7 | backward_elimination | 2 | paired | -0.00054 | +0.00071 |
| 7 | best_party | 2 | paired | -0.00054 | +0.00071 |
| 7 | cost_aware | 2 | paired | -0.00054 | +0.00071 |
| 7 | diversity_selection | 2 | paired | -0.00054 | +0.00071 |
| 7 | dynamic_selection | 2 | paired | -0.00960 | +0.00071 |
| 7 | equal_weights | 2 | paired | +0.00198 | +0.00142 |
| 7 | exhaustive_selection | 2 | paired | -0.00054 | +0.00071 |
| 7 | forward_selection | 2 | paired | -0.00054 | +0.00071 |
| 7 | learned_weights | 2 | paired | +0.00198 | +0.00142 |
| 7 | stacking | 2 | paired | -0.00633 | -0.00071 |
| 7 | threshold | 2 | paired | +0.00198 | +0.00142 |
| 7 | top_k | 2 | paired | -0.00054 | +0.00071 |
| 8 | – | 3 | paired | +0.00073 | +0.00142 |
| 9 | – | 2 | paired | -0.00034 | -0.00284 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00890 | +0.00308 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00512 | +0.00308 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00388 | +0.00520 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00726 | +0.00497 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00512 | +0.00308 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00512 | +0.00308 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00726 | +0.00497 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00512 | +0.00308 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00512 | +0.00308 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00512 | +0.00308 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00519 | +0.00189 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00512 | +0.00308 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00855 | +0.00520 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1887 | – | backward_elimination 0.0491, best_party 0.0524, cost_aware 0.0520, diversity_selection 0.0466, dynamic_selection 0.1168, equal_weights 0.1536, exhaustive_selection 0.0488, forward_selection 0.0481, learned_weights 0.1157, stacking 0.1088, threshold 0.1089, top_k 0.0503 | 6385664 | – |
| 2 | – | – | 0.7562 | 0.1552 | – | – | – |
| 3 | – | – | 0.7171 | 0.0689 | – | – | – |
| 4 | – | – | 0.5700 | 0.0652 | – | – | – |
| 5 | – | – | 1.4087 | – | backward_elimination 0.0560, best_party 0.0529, cost_aware 0.0549, diversity_selection 0.0559, dynamic_selection 0.1082, equal_weights 0.1194, exhaustive_selection 0.0585, forward_selection 0.0543, learned_weights 0.1170, stacking 0.1110, threshold 0.1075, top_k 0.0534 | 6647808 | – |
| 6 | – | – | 0.1611 | 0.0485 | – | 131072 | – |
| 7 | – | – | 1.1458 | – | backward_elimination 0.0419, best_party 0.0482, cost_aware 0.0531, diversity_selection 0.0564, dynamic_selection 0.1067, equal_weights 0.1001, exhaustive_selection 0.0507, forward_selection 0.0436, learned_weights 0.1019, stacking 0.1170, threshold 0.1207, top_k 0.0647 | 6025216 | – |
| 8 | – | – | 0.2014 | 0.0931 | – | 172032 | – |
| 9 | – | – | 0.1072 | 0.0660 | – | 77824 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
