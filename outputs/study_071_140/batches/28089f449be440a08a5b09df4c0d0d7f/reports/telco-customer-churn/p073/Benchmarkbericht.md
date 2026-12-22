# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65785 | 0.77289 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.67821 | 0.76721 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.67821 | 0.76721 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65785 | 0.77289 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63535 | 0.77502 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65785 | 0.77289 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65785 | 0.77289 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.67821 | 0.76721 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65656 | 0.77147 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66320 | 0.76721 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65785 | 0.77289 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65785 | 0.77289 |
| 3 | telco-customer-churn | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63301 | 0.71256 |
| 4 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69201 | 0.77928 |
| 4 | telco-customer-churn | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69201 | 0.77928 |
| 4 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69201 | 0.77928 |
| 4 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69201 | 0.77928 |
| 4 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62694 | 0.77147 |
| 4 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66835 | 0.77715 |
| 4 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69201 | 0.77928 |
| 4 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69201 | 0.77928 |
| 4 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.67838 | 0.77644 |
| 4 | telco-customer-churn | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68265 | 0.78495 |
| 4 | telco-customer-churn | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70065 | 0.78637 |
| 4 | telco-customer-churn | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69201 | 0.77928 |
| 5 | telco-customer-churn | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64284 | 0.73740 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70553 | 0.79347 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70553 | 0.79347 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70553 | 0.79347 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71027 | 0.79702 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66258 | 0.78566 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69532 | 0.79134 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70553 | 0.79347 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70553 | 0.79347 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71736 | 0.80554 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72330 | 0.80767 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71027 | 0.79702 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70553 | 0.79347 |
| 7 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 8 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 9 | telco-customer-churn | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61092 | 0.71824 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.05219 | -0.02129 |
| 2 | best_party | 7 | paired | -0.03183 | -0.02697 |
| 2 | cost_aware | 7 | paired | -0.03183 | -0.02697 |
| 2 | diversity_selection | 7 | paired | -0.05219 | -0.02129 |
| 2 | dynamic_selection | 7 | paired | -0.07469 | -0.01916 |
| 2 | equal_weights | 7 | paired | -0.05219 | -0.02129 |
| 2 | exhaustive_selection | 7 | paired | -0.05219 | -0.02129 |
| 2 | forward_selection | 7 | paired | -0.03183 | -0.02697 |
| 2 | learned_weights | 7 | paired | -0.05348 | -0.02271 |
| 2 | stacking | 7 | paired | -0.04684 | -0.02697 |
| 2 | threshold | 7 | paired | -0.05219 | -0.02129 |
| 2 | top_k | 7 | paired | -0.05219 | -0.02129 |
| 3 | – | 1 | paired | -0.07683 | -0.07949 |
| 4 | backward_elimination | 1 | paired | -0.01783 | -0.01278 |
| 4 | best_party | 1 | paired | -0.01783 | -0.01278 |
| 4 | cost_aware | 1 | paired | -0.01783 | -0.01278 |
| 4 | diversity_selection | 1 | paired | -0.01783 | -0.01278 |
| 4 | dynamic_selection | 1 | paired | -0.08290 | -0.02058 |
| 4 | equal_weights | 1 | paired | -0.04148 | -0.01490 |
| 4 | exhaustive_selection | 1 | paired | -0.01783 | -0.01278 |
| 4 | forward_selection | 1 | paired | -0.01783 | -0.01278 |
| 4 | learned_weights | 1 | paired | -0.03146 | -0.01561 |
| 4 | stacking | 1 | paired | -0.02719 | -0.00710 |
| 4 | threshold | 1 | paired | -0.00919 | -0.00568 |
| 4 | top_k | 1 | paired | -0.01783 | -0.01278 |
| 5 | – | 8 | paired | -0.07590 | -0.06317 |
| 6 | backward_elimination | 8 | paired | -0.01321 | -0.00710 |
| 6 | best_party | 8 | paired | -0.01321 | -0.00710 |
| 6 | cost_aware | 8 | paired | -0.01321 | -0.00710 |
| 6 | diversity_selection | 8 | paired | -0.00847 | -0.00355 |
| 6 | dynamic_selection | 8 | paired | -0.05616 | -0.01490 |
| 6 | equal_weights | 8 | paired | -0.02342 | -0.00923 |
| 6 | exhaustive_selection | 8 | paired | -0.01321 | -0.00710 |
| 6 | forward_selection | 8 | paired | -0.01321 | -0.00710 |
| 6 | learned_weights | 8 | paired | -0.00138 | +0.00497 |
| 6 | stacking | 8 | paired | +0.00457 | +0.00710 |
| 6 | threshold | 8 | paired | -0.00847 | -0.00355 |
| 6 | top_k | 8 | paired | -0.01321 | -0.00710 |
| 9 | – | 7 | paired | -0.09912 | -0.07594 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02095 | -0.01561 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03903 | -0.01514 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02315 | -0.00899 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02774 | -0.01372 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02774 | -0.01372 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02328 | -0.01017 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08395 | -0.07286 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07125 | -0.01822 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02095 | -0.01561 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02774 | -0.01372 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02095 | -0.01561 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02877 | -0.01112 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02616 | -0.01254 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2358 | 0.0224 | – | – | – |
| 2 | – | – | 0.6169 | – | backward_elimination 0.0485, best_party 0.0180, cost_aware 0.0169, diversity_selection 0.0473, dynamic_selection 0.0467, equal_weights 0.0468, exhaustive_selection 0.0465, forward_selection 0.0169, learned_weights 0.0475, stacking 0.0508, threshold 0.0483, top_k 0.0478 | – | – |
| 3 | – | – | 0.0194 | 0.0186 | – | – | – |
| 4 | – | – | 0.5991 | – | backward_elimination 0.0165, best_party 0.0168, cost_aware 0.0165, diversity_selection 0.0165, dynamic_selection 0.0547, equal_weights 0.0540, exhaustive_selection 0.0185, forward_selection 0.0182, learned_weights 0.0538, stacking 0.0544, threshold 0.0356, top_k 0.0175 | – | – |
| 5 | – | – | 0.0172 | 0.0190 | – | – | – |
| 6 | – | – | 0.6481 | – | backward_elimination 0.0189, best_party 0.0186, cost_aware 0.0188, diversity_selection 0.0347, dynamic_selection 0.0516, equal_weights 0.0510, exhaustive_selection 0.0184, forward_selection 0.0180, learned_weights 0.0528, stacking 0.0520, threshold 0.0353, top_k 0.0191 | – | – |
| 7 | – | – | 0.2647 | 0.0242 | – | – | – |
| 8 | – | – | 0.2533 | 0.0244 | – | – | – |
| 9 | – | – | 0.0200 | 0.0198 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
