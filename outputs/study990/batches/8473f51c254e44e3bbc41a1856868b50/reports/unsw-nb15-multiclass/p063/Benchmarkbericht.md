# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.05275 | 0.32151 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38584 | 0.74403 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41698 | 0.74734 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41698 | 0.74734 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41698 | 0.74734 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41698 | 0.74734 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35946 | 0.70726 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32284 | 0.71554 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41698 | 0.74734 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41698 | 0.74734 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41698 | 0.74734 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44121 | 0.75873 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41698 | 0.74734 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41698 | 0.74734 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.05237 | 0.32188 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37582 | 0.74523 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.38038 | 0.74496 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41698 | 0.74734 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41667 | 0.74787 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41667 | 0.74787 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41667 | 0.74787 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41667 | 0.74787 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37494 | 0.70808 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32690 | 0.71339 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41667 | 0.74787 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41667 | 0.74787 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41667 | 0.74787 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.43414 | 0.75836 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41667 | 0.74787 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41667 | 0.74787 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41220 | 0.74810 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41220 | 0.74810 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41220 | 0.74810 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41220 | 0.74810 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34291 | 0.70977 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31853 | 0.71958 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41220 | 0.74810 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41220 | 0.74810 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41220 | 0.74810 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.43593 | 0.75994 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41220 | 0.74810 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41220 | 0.74810 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.32307 | -0.42372 |
| 3 | backward_elimination | 6 | paired | +0.03659 | +0.00238 |
| 3 | best_party | 6 | paired | +0.03659 | +0.00238 |
| 3 | cost_aware | 6 | paired | +0.03659 | +0.00238 |
| 3 | diversity_selection | 6 | paired | +0.03659 | +0.00238 |
| 3 | dynamic_selection | 6 | paired | -0.02092 | -0.03770 |
| 3 | equal_weights | 6 | paired | -0.05754 | -0.02942 |
| 3 | exhaustive_selection | 6 | paired | +0.03659 | +0.00238 |
| 3 | forward_selection | 6 | paired | +0.03659 | +0.00238 |
| 3 | learned_weights | 6 | paired | +0.03659 | +0.00238 |
| 3 | stacking | 6 | paired | +0.06083 | +0.01377 |
| 3 | threshold | 6 | paired | +0.03659 | +0.00238 |
| 3 | top_k | 6 | paired | +0.03659 | +0.00238 |
| 4 | – | 2 | paired | -0.33347 | -0.42215 |
| 7 | – | 6 | paired | +0.03659 | +0.00238 |
| 8 | backward_elimination | 2 | paired | +0.03083 | +0.00384 |
| 8 | best_party | 2 | paired | +0.03083 | +0.00384 |
| 8 | cost_aware | 2 | paired | +0.03083 | +0.00384 |
| 8 | diversity_selection | 2 | paired | +0.03083 | +0.00384 |
| 8 | dynamic_selection | 2 | paired | -0.01090 | -0.03595 |
| 8 | equal_weights | 2 | paired | -0.05894 | -0.03064 |
| 8 | exhaustive_selection | 2 | paired | +0.03083 | +0.00384 |
| 8 | forward_selection | 2 | paired | +0.03083 | +0.00384 |
| 8 | learned_weights | 2 | paired | +0.03083 | +0.00384 |
| 8 | stacking | 2 | paired | +0.04829 | +0.01433 |
| 8 | threshold | 2 | paired | +0.03083 | +0.00384 |
| 8 | top_k | 2 | paired | +0.03083 | +0.00384 |
| 9 | backward_elimination | 5 | paired | +0.03638 | +0.00287 |
| 9 | best_party | 5 | paired | +0.03638 | +0.00287 |
| 9 | cost_aware | 5 | paired | +0.03638 | +0.00287 |
| 9 | diversity_selection | 5 | paired | +0.03638 | +0.00287 |
| 9 | dynamic_selection | 5 | paired | -0.03291 | -0.03546 |
| 9 | equal_weights | 5 | paired | -0.05729 | -0.02565 |
| 9 | exhaustive_selection | 5 | paired | +0.03638 | +0.00287 |
| 9 | forward_selection | 5 | paired | +0.03638 | +0.00287 |
| 9 | learned_weights | 5 | paired | +0.03638 | +0.00287 |
| 9 | stacking | 5 | paired | +0.06011 | +0.01470 |
| 9 | threshold | 5 | paired | +0.03638 | +0.00287 |
| 9 | top_k | 5 | paired | +0.03638 | +0.00287 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03460 | +0.00303 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03460 | +0.00303 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03460 | +0.00303 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02158 | -0.03637 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05792 | -0.02857 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03460 | +0.00303 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03460 | +0.00303 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03460 | +0.00303 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03460 | +0.00303 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03460 | +0.00303 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03460 | +0.00303 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.20665 | -0.28117 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05641 | +0.01427 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1513 | 4.3165 | – | 3715072 | – |
| 2 | – | – | 11.5862 | 5.8048 | – | – | – |
| 3 | – | – | 17.6022 | – | backward_elimination 4.0423, best_party 3.7397, cost_aware 4.5864, diversity_selection 4.2882, dynamic_selection 6.5966, equal_weights 7.0935, exhaustive_selection 4.8579, forward_selection 3.8499, learned_weights 7.9016, stacking 7.3738, threshold 3.9906, top_k 5.2951 | 23838720 | – |
| 4 | – | – | 0.1984 | 3.3988 | – | 4968448 | – |
| 5 | – | – | 11.4184 | 5.7851 | – | – | – |
| 6 | – | – | 12.4053 | 5.0264 | – | – | – |
| 7 | – | – | 0.3816 | 3.6414 | – | 4452352 | – |
| 8 | – | – | 16.2068 | – | backward_elimination 3.7581, best_party 4.2532, cost_aware 3.4814, diversity_selection 4.1047, dynamic_selection 7.0440, equal_weights 6.1223, exhaustive_selection 3.6146, forward_selection 4.1613, learned_weights 6.5097, stacking 7.2609, threshold 4.3535, top_k 3.8099 | 24875008 | – |
| 9 | – | – | 15.6149 | – | backward_elimination 3.8478, best_party 4.6745, cost_aware 3.6806, diversity_selection 3.3550, dynamic_selection 6.1169, equal_weights 6.2276, exhaustive_selection 3.2090, forward_selection 3.6068, learned_weights 6.6556, stacking 6.6998, threshold 3.6583, top_k 3.2939 | 24989696 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
