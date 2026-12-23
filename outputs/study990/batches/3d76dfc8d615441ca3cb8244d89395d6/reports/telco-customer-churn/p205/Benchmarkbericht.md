# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69040 | 0.78921 |
| 2 | telco-customer-churn | knn | 42 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67160 | 0.77147 |
| 2 | telco-customer-churn | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67160 | 0.77147 |
| 2 | telco-customer-churn | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67160 | 0.77147 |
| 2 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62058 | 0.77573 |
| 2 | telco-customer-churn | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67017 | 0.78992 |
| 2 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67160 | 0.77147 |
| 2 | telco-customer-churn | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67160 | 0.77147 |
| 2 | telco-customer-churn | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67839 | 0.79134 |
| 2 | telco-customer-churn | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69715 | 0.79773 |
| 2 | telco-customer-churn | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66878 | 0.78566 |
| 2 | telco-customer-churn | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67160 | 0.77147 |
| 3 | telco-customer-churn | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63666 | 0.74237 |
| 4 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 5 | telco-customer-churn | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58834 | 0.71256 |
| 6 | telco-customer-churn | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71029 | 0.79063 |
| 6 | telco-customer-churn | knn | 456 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70249 | 0.78566 |
| 6 | telco-customer-churn | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70249 | 0.78566 |
| 6 | telco-customer-churn | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71029 | 0.79063 |
| 6 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65080 | 0.77999 |
| 6 | telco-customer-churn | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69060 | 0.78566 |
| 6 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70249 | 0.78566 |
| 6 | telco-customer-churn | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70249 | 0.78566 |
| 6 | telco-customer-churn | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70344 | 0.79063 |
| 6 | telco-customer-churn | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69676 | 0.78850 |
| 6 | telco-customer-churn | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71029 | 0.79063 |
| 6 | telco-customer-churn | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70249 | 0.78566 |
| 7 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 8 | telco-customer-churn | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67230 | 0.78141 |
| 8 | telco-customer-churn | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67790 | 0.77360 |
| 8 | telco-customer-churn | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67790 | 0.77360 |
| 8 | telco-customer-churn | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67790 | 0.77360 |
| 8 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63409 | 0.77715 |
| 8 | telco-customer-churn | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67230 | 0.78141 |
| 8 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.68372 | 0.78850 |
| 8 | telco-customer-churn | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67790 | 0.77360 |
| 8 | telco-customer-churn | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69741 | 0.79205 |
| 8 | telco-customer-churn | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69198 | 0.78637 |
| 8 | telco-customer-churn | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67777 | 0.78637 |
| 8 | telco-customer-churn | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67790 | 0.77360 |
| 9 | telco-customer-churn | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65037 | 0.73740 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.00539 | +0.02484 |
| 2 | best_party | 1 | paired | -0.02419 | +0.00710 |
| 2 | cost_aware | 1 | paired | -0.02419 | +0.00710 |
| 2 | diversity_selection | 1 | paired | -0.02419 | +0.00710 |
| 2 | dynamic_selection | 1 | paired | -0.07521 | +0.01136 |
| 2 | equal_weights | 1 | paired | -0.02562 | +0.02555 |
| 2 | exhaustive_selection | 1 | paired | -0.02419 | +0.00710 |
| 2 | forward_selection | 1 | paired | -0.02419 | +0.00710 |
| 2 | learned_weights | 1 | paired | -0.01740 | +0.02697 |
| 2 | stacking | 1 | paired | +0.00136 | +0.03336 |
| 2 | threshold | 1 | paired | -0.02701 | +0.02129 |
| 2 | top_k | 1 | paired | -0.02419 | +0.00710 |
| 3 | – | 1 | paired | -0.05913 | -0.02200 |
| 5 | – | 4 | paired | -0.11361 | -0.06317 |
| 6 | backward_elimination | 7 | paired | +0.00184 | +0.01207 |
| 6 | best_party | 7 | paired | -0.00596 | +0.00710 |
| 6 | cost_aware | 7 | paired | -0.00596 | +0.00710 |
| 6 | diversity_selection | 7 | paired | +0.00184 | +0.01207 |
| 6 | dynamic_selection | 7 | paired | -0.05764 | +0.00142 |
| 6 | equal_weights | 7 | paired | -0.01784 | +0.00710 |
| 6 | exhaustive_selection | 7 | paired | -0.00596 | +0.00710 |
| 6 | forward_selection | 7 | paired | -0.00596 | +0.00710 |
| 6 | learned_weights | 7 | paired | -0.00500 | +0.01207 |
| 6 | stacking | 7 | paired | -0.01168 | +0.00994 |
| 6 | threshold | 7 | paired | +0.00184 | +0.01207 |
| 6 | top_k | 7 | paired | -0.00596 | +0.00710 |
| 8 | backward_elimination | 4 | paired | -0.02965 | +0.00568 |
| 8 | best_party | 4 | paired | -0.02405 | -0.00213 |
| 8 | cost_aware | 4 | paired | -0.02405 | -0.00213 |
| 8 | diversity_selection | 4 | paired | -0.02405 | -0.00213 |
| 8 | dynamic_selection | 4 | paired | -0.06786 | +0.00142 |
| 8 | equal_weights | 4 | paired | -0.02965 | +0.00568 |
| 8 | exhaustive_selection | 4 | paired | -0.01824 | +0.01278 |
| 8 | forward_selection | 4 | paired | -0.02405 | -0.00213 |
| 8 | learned_weights | 4 | paired | -0.00455 | +0.01632 |
| 8 | stacking | 4 | paired | -0.00998 | +0.01065 |
| 8 | threshold | 4 | paired | -0.02419 | +0.01065 |
| 8 | top_k | 4 | paired | -0.02405 | -0.00213 |
| 9 | – | 7 | paired | -0.05808 | -0.04116 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01107 | +0.01419 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01806 | +0.00402 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00898 | +0.01845 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01806 | +0.00402 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01547 | +0.00568 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00677 | +0.01798 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01613 | +0.00899 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01645 | +0.01467 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01806 | +0.00402 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06691 | +0.00473 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02437 | +0.01278 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07694 | -0.04211 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01806 | +0.00402 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1925 | 0.0930 | – | – | – |
| 2 | – | – | 0.3227 | – | backward_elimination 0.0913, best_party 0.0291, cost_aware 0.0281, diversity_selection 0.0325, dynamic_selection 0.1484, equal_weights 0.1894, exhaustive_selection 0.0343, forward_selection 0.0368, learned_weights 0.2075, stacking 0.2990, threshold 0.2264, top_k 0.0535 | 6651904 | – |
| 3 | – | – | 0.0278 | 0.0485 | – | 126976 | – |
| 4 | – | – | 0.1745 | 0.0901 | – | – | – |
| 5 | – | – | 0.0460 | 0.0859 | – | 20480 | – |
| 6 | – | – | 0.3908 | – | backward_elimination 0.0806, best_party 0.0296, cost_aware 0.0301, diversity_selection 0.0796, dynamic_selection 0.2191, equal_weights 0.2893, exhaustive_selection 0.0636, forward_selection 0.0655, learned_weights 0.3995, stacking 0.3157, threshold 0.0750, top_k 0.0310 | 4554752 | – |
| 7 | – | – | 0.2273 | 0.1428 | – | – | – |
| 8 | – | – | 0.3087 | – | backward_elimination 0.1776, best_party 0.0250, cost_aware 0.0239, diversity_selection 0.0259, dynamic_selection 0.4201, equal_weights 0.4026, exhaustive_selection 0.1253, forward_selection 0.0329, learned_weights 0.2503, stacking 0.3752, threshold 0.1043, top_k 0.0225 | 6352896 | – |
| 9 | – | – | 0.0226 | 0.0646 | – | 102400 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
