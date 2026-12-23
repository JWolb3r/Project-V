# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70122 | 0.72250 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70122 | 0.72250 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70122 | 0.72250 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70122 | 0.72250 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70705 | 0.73031 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69954 | 0.72037 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70122 | 0.72250 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70122 | 0.72250 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70235 | 0.72321 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74758 | 0.79489 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69954 | 0.72037 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70122 | 0.72250 |
| 2 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 3 | telco-customer-churn | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68149 | 0.70334 |
| 4 | telco-customer-churn | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70122 | 0.72250 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69589 | 0.71824 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68362 | 0.70405 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68362 | 0.70405 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69589 | 0.71824 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70901 | 0.73598 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69589 | 0.71824 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69589 | 0.71824 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69589 | 0.71824 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68581 | 0.70759 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73771 | 0.79773 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69589 | 0.71824 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69589 | 0.71824 |
| 6 | telco-customer-churn | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69737 | 0.72250 |
| 7 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69737 | 0.72250 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69737 | 0.72250 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69737 | 0.72250 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69455 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70596 | 0.73385 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69455 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69737 | 0.72250 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69737 | 0.72250 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69572 | 0.72037 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71506 | 0.77005 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69455 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69737 | 0.72250 |
| 9 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.01251 | +0.01490 |
| 1 | best_party | 9 | paired | +0.01251 | +0.01490 |
| 1 | cost_aware | 9 | paired | +0.01251 | +0.01490 |
| 1 | diversity_selection | 9 | paired | +0.01251 | +0.01490 |
| 1 | dynamic_selection | 9 | paired | +0.01833 | +0.02271 |
| 1 | equal_weights | 9 | paired | +0.01082 | +0.01278 |
| 1 | exhaustive_selection | 9 | paired | +0.01251 | +0.01490 |
| 1 | forward_selection | 9 | paired | +0.01251 | +0.01490 |
| 1 | learned_weights | 9 | paired | +0.01363 | +0.01561 |
| 1 | stacking | 9 | paired | +0.05886 | +0.08730 |
| 1 | threshold | 9 | paired | +0.01082 | +0.01278 |
| 1 | top_k | 9 | paired | +0.01251 | +0.01490 |
| 3 | – | 2 | paired | -0.00747 | -0.00639 |
| 4 | – | 9 | paired | +0.01251 | +0.01490 |
| 5 | backward_elimination | 2 | paired | +0.00692 | +0.00852 |
| 5 | best_party | 2 | paired | -0.00534 | -0.00568 |
| 5 | cost_aware | 2 | paired | -0.00534 | -0.00568 |
| 5 | diversity_selection | 2 | paired | +0.00692 | +0.00852 |
| 5 | dynamic_selection | 2 | paired | +0.02004 | +0.02626 |
| 5 | equal_weights | 2 | paired | +0.00692 | +0.00852 |
| 5 | exhaustive_selection | 2 | paired | +0.00692 | +0.00852 |
| 5 | forward_selection | 2 | paired | +0.00692 | +0.00852 |
| 5 | learned_weights | 2 | paired | -0.00315 | -0.00213 |
| 5 | stacking | 2 | paired | +0.04875 | +0.08801 |
| 5 | threshold | 2 | paired | +0.00692 | +0.00852 |
| 5 | top_k | 2 | paired | +0.00692 | +0.00852 |
| 6 | – | 7 | paired | +0.00750 | +0.00923 |
| 8 | backward_elimination | 7 | paired | +0.00750 | +0.00923 |
| 8 | best_party | 7 | paired | +0.00750 | +0.00923 |
| 8 | cost_aware | 7 | paired | +0.00750 | +0.00923 |
| 8 | diversity_selection | 7 | paired | +0.00467 | +0.00639 |
| 8 | dynamic_selection | 7 | paired | +0.01608 | +0.02058 |
| 8 | equal_weights | 7 | paired | +0.00467 | +0.00639 |
| 8 | exhaustive_selection | 7 | paired | +0.00750 | +0.00923 |
| 8 | forward_selection | 7 | paired | +0.00750 | +0.00923 |
| 8 | learned_weights | 7 | paired | +0.00585 | +0.00710 |
| 8 | stacking | 7 | paired | +0.02518 | +0.05678 |
| 8 | threshold | 7 | paired | +0.00467 | +0.00639 |
| 8 | top_k | 7 | paired | +0.00750 | +0.00923 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.04426 | +0.07736 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00897 | +0.01088 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00897 | +0.01088 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00897 | +0.01088 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00418 | +0.00591 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01815 | +0.02318 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00803 | +0.00994 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00544 | +0.00686 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00489 | +0.00615 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00489 | +0.00615 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00897 | +0.01088 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1022 | – | backward_elimination 0.0466, best_party 0.0368, cost_aware 0.0225, diversity_selection 0.0423, dynamic_selection 0.0782, equal_weights 0.0812, exhaustive_selection 0.0398, forward_selection 0.0465, learned_weights 0.1073, stacking 0.0797, threshold 0.1274, top_k 0.0498 | 6438912 | – |
| 2 | – | – | 0.2747 | 0.0449 | – | – | – |
| 3 | – | – | 0.0251 | 0.0269 | – | 155648 | – |
| 4 | – | – | 0.0289 | 0.1418 | – | 192512 | – |
| 5 | – | – | 0.1221 | – | backward_elimination 0.1099, best_party 0.0358, cost_aware 0.0907, diversity_selection 0.0698, dynamic_selection 0.0777, equal_weights 0.0745, exhaustive_selection 0.0656, forward_selection 0.0809, learned_weights 0.0815, stacking 0.0766, threshold 0.0780, top_k 0.0735 | 5787648 | – |
| 6 | – | – | 0.0221 | 0.0453 | – | 36864 | – |
| 7 | – | – | 0.1987 | 0.0533 | – | – | – |
| 8 | – | – | 0.1386 | – | backward_elimination 0.0396, best_party 0.0426, cost_aware 0.0437, diversity_selection 0.1441, dynamic_selection 0.0782, equal_weights 0.0991, exhaustive_selection 0.0414, forward_selection 0.0437, learned_weights 0.0965, stacking 0.0711, threshold 0.1010, top_k 0.0262 | 6684672 | – |
| 9 | – | – | 0.1737 | 0.0642 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
