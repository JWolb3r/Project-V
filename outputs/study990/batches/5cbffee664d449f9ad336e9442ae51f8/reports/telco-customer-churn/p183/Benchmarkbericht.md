# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66861 | 0.74947 |
| 2 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 3 | telco-customer-churn | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67151 | 0.76508 |
| 3 | telco-customer-churn | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67151 | 0.76508 |
| 3 | telco-customer-churn | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67151 | 0.76508 |
| 3 | telco-customer-churn | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67151 | 0.76508 |
| 3 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62601 | 0.77289 |
| 3 | telco-customer-churn | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66887 | 0.78211 |
| 3 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67151 | 0.76508 |
| 3 | telco-customer-churn | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67151 | 0.76508 |
| 3 | telco-customer-churn | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68058 | 0.77573 |
| 3 | telco-customer-churn | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66046 | 0.77857 |
| 3 | telco-customer-churn | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66887 | 0.78211 |
| 3 | telco-customer-churn | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67151 | 0.76508 |
| 4 | telco-customer-churn | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69172 | 0.77289 |
| 4 | telco-customer-churn | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69172 | 0.77289 |
| 4 | telco-customer-churn | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69172 | 0.77289 |
| 4 | telco-customer-churn | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69172 | 0.77289 |
| 4 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62524 | 0.77076 |
| 4 | telco-customer-churn | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66220 | 0.78141 |
| 4 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69172 | 0.77289 |
| 4 | telco-customer-churn | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69172 | 0.77289 |
| 4 | telco-customer-churn | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69202 | 0.78495 |
| 4 | telco-customer-churn | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66198 | 0.77928 |
| 4 | telco-customer-churn | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66220 | 0.78141 |
| 4 | telco-customer-churn | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69172 | 0.77289 |
| 5 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 6 | telco-customer-churn | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64497 | 0.74237 |
| 7 | telco-customer-churn | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69126 | 0.77573 |
| 7 | telco-customer-churn | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69126 | 0.77573 |
| 7 | telco-customer-churn | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69126 | 0.77573 |
| 7 | telco-customer-churn | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69126 | 0.77573 |
| 7 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64098 | 0.77786 |
| 7 | telco-customer-churn | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67102 | 0.78353 |
| 7 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69126 | 0.77573 |
| 7 | telco-customer-churn | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69126 | 0.77573 |
| 7 | telco-customer-churn | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69406 | 0.78566 |
| 7 | telco-customer-churn | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67169 | 0.78424 |
| 7 | telco-customer-churn | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67102 | 0.78353 |
| 7 | telco-customer-churn | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69126 | 0.77573 |
| 8 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 9 | telco-customer-churn | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69126 | 0.77573 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.03984 | -0.02910 |
| 3 | backward_elimination | 8 | paired | -0.03693 | -0.01348 |
| 3 | best_party | 8 | paired | -0.03693 | -0.01348 |
| 3 | cost_aware | 8 | paired | -0.03693 | -0.01348 |
| 3 | diversity_selection | 8 | paired | -0.03693 | -0.01348 |
| 3 | dynamic_selection | 8 | paired | -0.08243 | -0.00568 |
| 3 | equal_weights | 8 | paired | -0.03958 | +0.00355 |
| 3 | exhaustive_selection | 8 | paired | -0.03693 | -0.01348 |
| 3 | forward_selection | 8 | paired | -0.03693 | -0.01348 |
| 3 | learned_weights | 8 | paired | -0.02786 | -0.00284 |
| 3 | stacking | 8 | paired | -0.04798 | +0.00000 |
| 3 | threshold | 8 | paired | -0.03958 | +0.00355 |
| 3 | top_k | 8 | paired | -0.03693 | -0.01348 |
| 4 | backward_elimination | 5 | paired | -0.01024 | -0.00284 |
| 4 | best_party | 5 | paired | -0.01024 | -0.00284 |
| 4 | cost_aware | 5 | paired | -0.01024 | -0.00284 |
| 4 | diversity_selection | 5 | paired | -0.01024 | -0.00284 |
| 4 | dynamic_selection | 5 | paired | -0.07671 | -0.00497 |
| 4 | equal_weights | 5 | paired | -0.03975 | +0.00568 |
| 4 | exhaustive_selection | 5 | paired | -0.01024 | -0.00284 |
| 4 | forward_selection | 5 | paired | -0.01024 | -0.00284 |
| 4 | learned_weights | 5 | paired | -0.00994 | +0.00923 |
| 4 | stacking | 5 | paired | -0.03997 | +0.00355 |
| 4 | threshold | 5 | paired | -0.03975 | +0.00568 |
| 4 | top_k | 5 | paired | -0.01024 | -0.00284 |
| 6 | – | 5 | paired | -0.05698 | -0.03336 |
| 7 | backward_elimination | 2 | paired | -0.00454 | +0.01136 |
| 7 | best_party | 2 | paired | -0.00454 | +0.01136 |
| 7 | cost_aware | 2 | paired | -0.00454 | +0.01136 |
| 7 | diversity_selection | 2 | paired | -0.00454 | +0.01136 |
| 7 | dynamic_selection | 2 | paired | -0.05481 | +0.01348 |
| 7 | equal_weights | 2 | paired | -0.02477 | +0.01916 |
| 7 | exhaustive_selection | 2 | paired | -0.00454 | +0.01136 |
| 7 | forward_selection | 2 | paired | -0.00454 | +0.01136 |
| 7 | learned_weights | 2 | paired | -0.00173 | +0.02129 |
| 7 | stacking | 2 | paired | -0.02410 | +0.01987 |
| 7 | threshold | 2 | paired | -0.02477 | +0.01916 |
| 7 | top_k | 2 | paired | -0.00454 | +0.01136 |
| 9 | – | 2 | paired | -0.00454 | +0.01136 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01723 | -0.00166 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01723 | -0.00166 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01318 | +0.00923 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03470 | +0.00946 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01723 | -0.00166 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03379 | -0.01703 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03735 | +0.00781 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01723 | -0.00166 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03470 | +0.00946 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01723 | -0.00166 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07132 | +0.00095 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01723 | -0.00166 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01723 | -0.00166 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0348 | 0.0856 | – | 90112 | – |
| 2 | – | – | 0.1105 | 0.0912 | – | – | – |
| 3 | – | – | 0.1152 | – | backward_elimination 0.2509, best_party 0.0470, cost_aware 0.0465, diversity_selection 0.0505, dynamic_selection 0.0940, equal_weights 0.1381, exhaustive_selection 0.0637, forward_selection 0.0672, learned_weights 0.1268, stacking 0.1391, threshold 0.1273, top_k 0.0730 | 6377472 | – |
| 4 | – | – | 0.1472 | – | backward_elimination 0.0730, best_party 0.0697, cost_aware 0.0696, diversity_selection 0.0764, dynamic_selection 0.1094, equal_weights 0.1075, exhaustive_selection 0.0596, forward_selection 0.0495, learned_weights 0.1096, stacking 0.1179, threshold 0.1157, top_k 0.0623 | 6418432 | – |
| 5 | – | – | 0.0964 | 0.0656 | – | – | – |
| 6 | – | – | 0.0379 | 0.2285 | – | 20480 | – |
| 7 | – | – | 0.1158 | – | backward_elimination 0.0470, best_party 0.0443, cost_aware 0.0491, diversity_selection 0.0438, dynamic_selection 0.0902, equal_weights 0.1037, exhaustive_selection 0.0548, forward_selection 0.0489, learned_weights 0.0933, stacking 0.1093, threshold 0.0925, top_k 0.0443 | 6766592 | – |
| 8 | – | – | 0.1639 | 0.0928 | – | – | – |
| 9 | – | – | 0.0222 | 0.0650 | – | 184320 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
