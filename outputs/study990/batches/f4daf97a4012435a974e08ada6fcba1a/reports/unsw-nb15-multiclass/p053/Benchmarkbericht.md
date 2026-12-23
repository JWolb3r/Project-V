# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.01170 | 0.00827 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26212 | 0.52737 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26212 | 0.52737 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26212 | 0.52737 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.25908 | 0.51380 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.25414 | 0.54496 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.05336 | 0.10650 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26212 | 0.52737 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26212 | 0.52737 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26264 | 0.52917 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24606 | 0.64339 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26212 | 0.52737 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26212 | 0.52737 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.22457 | 0.46913 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.22457 | 0.46913 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.22457 | 0.46913 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.22526 | 0.46624 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.20822 | 0.52513 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.05413 | 0.12643 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.22457 | 0.46913 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.22457 | 0.46913 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.22409 | 0.46962 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.25905 | 0.61300 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.22457 | 0.46913 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.22457 | 0.46913 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24529 | 0.52134 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24529 | 0.52134 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24529 | 0.52134 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24004 | 0.51591 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24896 | 0.54177 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.00928 | 0.01142 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24529 | 0.52134 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24529 | 0.52134 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24514 | 0.52118 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.25085 | 0.65102 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24529 | 0.52134 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24529 | 0.52134 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.01212 | 0.00811 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.07099 | 0.18636 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.20166 | -0.51746 |
| 3 | backward_elimination | 8 | paired | +0.04876 | +0.00164 |
| 3 | best_party | 8 | paired | +0.04876 | +0.00164 |
| 3 | cost_aware | 8 | paired | +0.04876 | +0.00164 |
| 3 | diversity_selection | 8 | paired | +0.04573 | -0.01193 |
| 3 | dynamic_selection | 8 | paired | +0.04079 | +0.01923 |
| 3 | equal_weights | 8 | paired | -0.16000 | -0.41923 |
| 3 | exhaustive_selection | 8 | paired | +0.04876 | +0.00164 |
| 3 | forward_selection | 8 | paired | +0.04876 | +0.00164 |
| 3 | learned_weights | 8 | paired | +0.04928 | +0.00344 |
| 3 | stacking | 8 | paired | +0.03271 | +0.11766 |
| 3 | threshold | 8 | paired | +0.04876 | +0.00164 |
| 3 | top_k | 8 | paired | +0.04876 | +0.00164 |
| 5 | backward_elimination | 4 | paired | +0.01329 | -0.05978 |
| 5 | best_party | 4 | paired | +0.01329 | -0.05978 |
| 5 | cost_aware | 4 | paired | +0.01329 | -0.05978 |
| 5 | diversity_selection | 4 | paired | +0.01397 | -0.06267 |
| 5 | dynamic_selection | 4 | paired | -0.00307 | -0.00379 |
| 5 | equal_weights | 4 | paired | -0.15716 | -0.40248 |
| 5 | exhaustive_selection | 4 | paired | +0.01329 | -0.05978 |
| 5 | forward_selection | 4 | paired | +0.01329 | -0.05978 |
| 5 | learned_weights | 4 | paired | +0.01280 | -0.05930 |
| 5 | stacking | 4 | paired | +0.04777 | +0.08409 |
| 5 | threshold | 4 | paired | +0.01329 | -0.05978 |
| 5 | top_k | 4 | paired | +0.01329 | -0.05978 |
| 6 | backward_elimination | 1 | paired | +0.03339 | -0.00389 |
| 6 | best_party | 1 | paired | +0.03339 | -0.00389 |
| 6 | cost_aware | 1 | paired | +0.03339 | -0.00389 |
| 6 | diversity_selection | 1 | paired | +0.02814 | -0.00932 |
| 6 | dynamic_selection | 1 | paired | +0.03707 | +0.01653 |
| 6 | equal_weights | 1 | paired | -0.20262 | -0.51381 |
| 6 | exhaustive_selection | 1 | paired | +0.03339 | -0.00389 |
| 6 | forward_selection | 1 | paired | +0.03339 | -0.00389 |
| 6 | learned_weights | 1 | paired | +0.03324 | -0.00405 |
| 6 | stacking | 1 | paired | +0.03895 | +0.12579 |
| 6 | threshold | 1 | paired | +0.03339 | -0.00389 |
| 6 | top_k | 1 | paired | +0.03339 | -0.00389 |
| 7 | – | 1 | paired | -0.19977 | -0.51712 |
| 9 | – | 4 | paired | -0.14030 | -0.34256 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03181 | -0.02068 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03181 | -0.02068 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03981 | +0.10918 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02493 | +0.01066 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03181 | -0.02068 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03181 | -0.02068 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18058 | -0.45905 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02928 | -0.02797 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.17326 | -0.44517 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03181 | -0.02068 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03181 | -0.02068 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03177 | -0.01997 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03181 | -0.02068 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.4173 | 10.0277 | – | – | – |
| 2 | – | – | 0.0810 | 2.5329 | – | 3997696 | – |
| 3 | – | – | 3.1393 | – | backward_elimination 2.1707, best_party 1.8631, cost_aware 1.8744, diversity_selection 3.3584, dynamic_selection 9.0096, equal_weights 8.0530, exhaustive_selection 1.5888, forward_selection 1.6625, learned_weights 8.4837, stacking 8.2956, threshold 1.8171, top_k 1.7726 | 24813568 | – |
| 4 | – | – | 1.3448 | 9.4916 | – | – | – |
| 5 | – | – | 2.0683 | – | backward_elimination 1.7684, best_party 1.6815, cost_aware 1.8651, diversity_selection 2.7992, dynamic_selection 7.4601, equal_weights 6.8287, exhaustive_selection 1.6207, forward_selection 1.4715, learned_weights 7.1914, stacking 7.7642, threshold 1.8448, top_k 1.3033 | 26533888 | – |
| 6 | – | – | 1.7336 | – | backward_elimination 1.3442, best_party 1.3053, cost_aware 1.2170, diversity_selection 2.4576, dynamic_selection 8.0356, equal_weights 7.3352, exhaustive_selection 1.6693, forward_selection 1.2891, learned_weights 7.4436, stacking 7.6672, threshold 1.6715, top_k 1.6879 | 24023040 | – |
| 7 | – | – | 0.1032 | 2.2794 | – | 5562368 | – |
| 8 | – | – | 0.8255 | 7.0172 | – | – | – |
| 9 | – | – | 0.0811 | 3.3751 | – | 3522560 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
