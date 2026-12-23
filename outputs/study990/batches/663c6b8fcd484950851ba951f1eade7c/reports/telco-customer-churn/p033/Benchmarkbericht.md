# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69455 | 0.71966 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68655 | 0.71895 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68655 | 0.71895 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69455 | 0.71966 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71019 | 0.75089 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69455 | 0.71966 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69455 | 0.71966 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69455 | 0.71966 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68487 | 0.71327 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.72124 | 0.77715 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68655 | 0.71895 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69455 | 0.71966 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71299 | 0.75089 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71299 | 0.75089 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71299 | 0.75089 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71299 | 0.75089 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.73184 | 0.77360 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69954 | 0.72037 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71299 | 0.75089 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71299 | 0.75089 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71370 | 0.74947 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.72682 | 0.78353 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71299 | 0.75089 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71299 | 0.75089 |
| 4 | telco-customer-churn | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60484 | 0.61107 |
| 5 | telco-customer-churn | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.53621 | 0.53726 |
| 6 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 7 | telco-customer-churn | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51359 | 0.51384 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69589 | 0.71824 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68934 | 0.71895 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68934 | 0.71895 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69589 | 0.71824 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.72802 | 0.76650 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69589 | 0.71824 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69589 | 0.71824 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69589 | 0.71824 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68955 | 0.71753 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.73214 | 0.78637 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68934 | 0.71895 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69589 | 0.71824 |
| 9 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | +0.00467 | +0.00639 |
| 2 | best_party | 6 | paired | -0.00333 | +0.00568 |
| 2 | cost_aware | 6 | paired | -0.00333 | +0.00568 |
| 2 | diversity_selection | 6 | paired | +0.00467 | +0.00639 |
| 2 | dynamic_selection | 6 | paired | +0.02031 | +0.03762 |
| 2 | equal_weights | 6 | paired | +0.00467 | +0.00639 |
| 2 | exhaustive_selection | 6 | paired | +0.00467 | +0.00639 |
| 2 | forward_selection | 6 | paired | +0.00467 | +0.00639 |
| 2 | learned_weights | 6 | paired | -0.00501 | +0.00000 |
| 2 | stacking | 6 | paired | +0.03136 | +0.06388 |
| 2 | threshold | 6 | paired | -0.00333 | +0.00568 |
| 2 | top_k | 6 | paired | +0.00467 | +0.00639 |
| 3 | backward_elimination | 9 | paired | +0.02427 | +0.04329 |
| 3 | best_party | 9 | paired | +0.02427 | +0.04329 |
| 3 | cost_aware | 9 | paired | +0.02427 | +0.04329 |
| 3 | diversity_selection | 9 | paired | +0.02427 | +0.04329 |
| 3 | dynamic_selection | 9 | paired | +0.04313 | +0.06600 |
| 3 | equal_weights | 9 | paired | +0.01082 | +0.01278 |
| 3 | exhaustive_selection | 9 | paired | +0.02427 | +0.04329 |
| 3 | forward_selection | 9 | paired | +0.02427 | +0.04329 |
| 3 | learned_weights | 9 | paired | +0.02499 | +0.04187 |
| 3 | stacking | 9 | paired | +0.03811 | +0.07594 |
| 3 | threshold | 9 | paired | +0.02427 | +0.04329 |
| 3 | top_k | 9 | paired | +0.02427 | +0.04329 |
| 4 | – | 9 | paired | -0.08388 | -0.09652 |
| 5 | – | 6 | paired | -0.15366 | -0.17601 |
| 7 | – | 1 | paired | -0.17538 | -0.19588 |
| 8 | backward_elimination | 1 | paired | +0.00692 | +0.00852 |
| 8 | best_party | 1 | paired | +0.00037 | +0.00923 |
| 8 | cost_aware | 1 | paired | +0.00037 | +0.00923 |
| 8 | diversity_selection | 1 | paired | +0.00692 | +0.00852 |
| 8 | dynamic_selection | 1 | paired | +0.03905 | +0.05678 |
| 8 | equal_weights | 1 | paired | +0.00692 | +0.00852 |
| 8 | exhaustive_selection | 1 | paired | +0.00692 | +0.00852 |
| 8 | forward_selection | 1 | paired | +0.00692 | +0.00852 |
| 8 | learned_weights | 1 | paired | +0.00058 | +0.00781 |
| 8 | stacking | 1 | paired | +0.04318 | +0.07665 |
| 8 | threshold | 1 | paired | +0.00037 | +0.00923 |
| 8 | top_k | 1 | paired | +0.00692 | +0.00852 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01196 | +0.01940 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01196 | +0.01940 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03417 | +0.05347 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00711 | +0.01940 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01196 | +0.01940 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00711 | +0.01940 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00711 | +0.01940 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.13764 | -0.15614 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01196 | +0.01940 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00686 | +0.01656 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01196 | +0.01940 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03755 | +0.07216 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1259 | 0.0444 | – | – | – |
| 2 | – | – | 0.1116 | – | backward_elimination 0.0381, best_party 0.0489, cost_aware 0.0296, diversity_selection 0.0682, dynamic_selection 0.0706, equal_weights 0.0702, exhaustive_selection 0.0498, forward_selection 0.1026, learned_weights 0.0592, stacking 0.0659, threshold 0.0321, top_k 0.0366 | 6549504 | – |
| 3 | – | – | 0.0731 | – | backward_elimination 0.0968, best_party 0.0263, cost_aware 0.0289, diversity_selection 0.0385, dynamic_selection 0.0471, equal_weights 0.0575, exhaustive_selection 0.0259, forward_selection 0.0199, learned_weights 0.0633, stacking 0.0560, threshold 0.0242, top_k 0.0254 | 4816896 | – |
| 4 | – | – | 0.0130 | 0.0189 | – | 20480 | – |
| 5 | – | – | 0.0160 | 0.0206 | – | 69632 | – |
| 6 | – | – | 0.1966 | 0.0292 | – | – | – |
| 7 | – | – | 0.0203 | 0.0202 | – | 20480 | – |
| 8 | – | – | 0.1435 | – | backward_elimination 0.0797, best_party 0.0371, cost_aware 0.0175, diversity_selection 0.0504, dynamic_selection 0.0824, equal_weights 0.0534, exhaustive_selection 0.0756, forward_selection 0.0632, learned_weights 0.0556, stacking 0.0726, threshold 0.0284, top_k 0.0885 | 6496256 | – |
| 9 | – | – | 0.1291 | 0.0268 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
