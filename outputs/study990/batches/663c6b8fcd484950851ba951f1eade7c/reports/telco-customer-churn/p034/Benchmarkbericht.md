# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.59596 | 0.60185 |
| 2 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 3 | telco-customer-churn | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.57235 | 0.57700 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69589 | 0.71824 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69057 | 0.71966 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69057 | 0.71966 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69589 | 0.71824 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71650 | 0.75586 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69589 | 0.71824 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69589 | 0.71824 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69589 | 0.71824 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68740 | 0.71611 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.73510 | 0.78992 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69057 | 0.71966 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69589 | 0.71824 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69954 | 0.72037 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68142 | 0.70972 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68142 | 0.70972 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69954 | 0.72037 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71688 | 0.75515 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69954 | 0.72037 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69954 | 0.72037 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69954 | 0.72037 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68546 | 0.71043 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.72145 | 0.77644 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68142 | 0.70972 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69954 | 0.72037 |
| 6 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 7 | telco-customer-churn | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67148 | 0.69269 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69455 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67148 | 0.69269 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67148 | 0.69269 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69455 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68889 | 0.75798 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69455 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69455 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69455 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69478 | 0.74095 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67032 | 0.76224 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69455 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69455 | 0.71966 |
| 9 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.09275 | -0.10575 |
| 3 | – | 2 | paired | -0.11661 | -0.13272 |
| 4 | backward_elimination | 2 | paired | +0.00692 | +0.00852 |
| 4 | best_party | 2 | paired | +0.00161 | +0.00994 |
| 4 | cost_aware | 2 | paired | +0.00161 | +0.00994 |
| 4 | diversity_selection | 2 | paired | +0.00692 | +0.00852 |
| 4 | dynamic_selection | 2 | paired | +0.02753 | +0.04613 |
| 4 | equal_weights | 2 | paired | +0.00692 | +0.00852 |
| 4 | exhaustive_selection | 2 | paired | +0.00692 | +0.00852 |
| 4 | forward_selection | 2 | paired | +0.00692 | +0.00852 |
| 4 | learned_weights | 2 | paired | -0.00156 | +0.00639 |
| 4 | stacking | 2 | paired | +0.04613 | +0.08020 |
| 4 | threshold | 2 | paired | +0.00161 | +0.00994 |
| 4 | top_k | 2 | paired | +0.00692 | +0.00852 |
| 5 | backward_elimination | 9 | paired | +0.01082 | +0.01278 |
| 5 | best_party | 9 | paired | -0.00730 | +0.00213 |
| 5 | cost_aware | 9 | paired | -0.00730 | +0.00213 |
| 5 | diversity_selection | 9 | paired | +0.01082 | +0.01278 |
| 5 | dynamic_selection | 9 | paired | +0.02817 | +0.04755 |
| 5 | equal_weights | 9 | paired | +0.01082 | +0.01278 |
| 5 | exhaustive_selection | 9 | paired | +0.01082 | +0.01278 |
| 5 | forward_selection | 9 | paired | +0.01082 | +0.01278 |
| 5 | learned_weights | 9 | paired | -0.00325 | +0.00284 |
| 5 | stacking | 9 | paired | +0.03274 | +0.06884 |
| 5 | threshold | 9 | paired | -0.00730 | +0.00213 |
| 5 | top_k | 9 | paired | +0.01082 | +0.01278 |
| 7 | – | 6 | paired | -0.01839 | -0.02058 |
| 8 | backward_elimination | 6 | paired | +0.00467 | +0.00639 |
| 8 | best_party | 6 | paired | -0.01839 | -0.02058 |
| 8 | cost_aware | 6 | paired | -0.01839 | -0.02058 |
| 8 | diversity_selection | 6 | paired | +0.00467 | +0.00639 |
| 8 | dynamic_selection | 6 | paired | -0.00098 | +0.04471 |
| 8 | equal_weights | 6 | paired | +0.00467 | +0.00639 |
| 8 | exhaustive_selection | 6 | paired | +0.00467 | +0.00639 |
| 8 | forward_selection | 6 | paired | +0.00467 | +0.00639 |
| 8 | learned_weights | 6 | paired | +0.00491 | +0.02768 |
| 8 | stacking | 6 | paired | -0.01955 | +0.04897 |
| 8 | threshold | 6 | paired | +0.00467 | +0.00639 |
| 8 | top_k | 6 | paired | +0.00467 | +0.00639 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00034 | +0.00615 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00803 | -0.00284 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01977 | +0.06600 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00003 | +0.01230 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07592 | -0.08635 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01824 | +0.04613 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00803 | -0.00284 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00747 | +0.00923 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0147 | 0.0183 | – | 184320 | – |
| 2 | – | – | 0.2209 | 0.0552 | – | – | – |
| 3 | – | – | 0.0148 | 0.0190 | – | 16384 | – |
| 4 | – | – | 0.2019 | – | backward_elimination 0.0593, best_party 0.0203, cost_aware 0.0146, diversity_selection 0.0477, dynamic_selection 0.0418, equal_weights 0.0344, exhaustive_selection 0.0504, forward_selection 0.0650, learned_weights 0.0478, stacking 0.0446, threshold 0.0258, top_k 0.0529 | 6438912 | – |
| 5 | – | – | 0.1389 | – | backward_elimination 0.0523, best_party 0.0162, cost_aware 0.0150, diversity_selection 0.0620, dynamic_selection 0.0531, equal_weights 0.0458, exhaustive_selection 0.0470, forward_selection 0.0916, learned_weights 0.0790, stacking 0.0593, threshold 0.0211, top_k 0.0459 | 4595712 | – |
| 6 | – | – | 0.1245 | 0.0550 | – | – | – |
| 7 | – | – | 0.0170 | 0.0197 | – | 204800 | – |
| 8 | – | – | 0.1789 | – | backward_elimination 0.0381, best_party 0.0350, cost_aware 0.0537, diversity_selection 0.0671, dynamic_selection 0.0408, equal_weights 0.1163, exhaustive_selection 0.0639, forward_selection 0.0480, learned_weights 0.0595, stacking 0.0621, threshold 0.0470, top_k 0.0466 | 6733824 | – |
| 9 | – | – | 0.1451 | 0.0295 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
