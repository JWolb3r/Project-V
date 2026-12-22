# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41783 | 0.74539 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41783 | 0.74539 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41783 | 0.74539 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41783 | 0.74539 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41783 | 0.74539 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.28971 | 0.67014 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22704 | 0.63704 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41783 | 0.74539 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41783 | 0.74539 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41783 | 0.74539 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.44514 | 0.75705 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41783 | 0.74539 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41783 | 0.74539 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.39032 | 0.74560 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41282 | 0.74403 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41282 | 0.74403 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41282 | 0.74403 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41282 | 0.74403 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.28098 | 0.65337 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.21010 | 0.61453 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41282 | 0.74403 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41282 | 0.74403 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41282 | 0.74403 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.43518 | 0.76100 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41282 | 0.74403 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41282 | 0.74403 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41282 | 0.74403 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37543 | 0.74472 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42321 | 0.74613 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38605 | 0.74375 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42321 | 0.74613 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42321 | 0.74613 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42321 | 0.74613 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42321 | 0.74613 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.29384 | 0.66210 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.26443 | 0.64607 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42321 | 0.74613 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42321 | 0.74613 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42321 | 0.74613 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.43680 | 0.75565 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42321 | 0.74613 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42321 | 0.74613 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | +0.04240 | +0.00067 |
| 2 | backward_elimination | 6 | paired | +0.04240 | +0.00067 |
| 2 | best_party | 6 | paired | +0.04240 | +0.00067 |
| 2 | cost_aware | 6 | paired | +0.04240 | +0.00067 |
| 2 | diversity_selection | 6 | paired | +0.04240 | +0.00067 |
| 2 | dynamic_selection | 6 | paired | -0.08572 | -0.07458 |
| 2 | equal_weights | 6 | paired | -0.14839 | -0.10768 |
| 2 | exhaustive_selection | 6 | paired | +0.04240 | +0.00067 |
| 2 | forward_selection | 6 | paired | +0.04240 | +0.00067 |
| 2 | learned_weights | 6 | paired | +0.04240 | +0.00067 |
| 2 | stacking | 6 | paired | +0.06970 | +0.01233 |
| 2 | threshold | 6 | paired | +0.04240 | +0.00067 |
| 2 | top_k | 6 | paired | +0.04240 | +0.00067 |
| 4 | backward_elimination | 8 | paired | +0.02677 | +0.00029 |
| 4 | best_party | 8 | paired | +0.02677 | +0.00029 |
| 4 | cost_aware | 8 | paired | +0.02677 | +0.00029 |
| 4 | diversity_selection | 8 | paired | +0.02677 | +0.00029 |
| 4 | dynamic_selection | 8 | paired | -0.10508 | -0.09038 |
| 4 | equal_weights | 8 | paired | -0.17595 | -0.12921 |
| 4 | exhaustive_selection | 8 | paired | +0.02677 | +0.00029 |
| 4 | forward_selection | 8 | paired | +0.02677 | +0.00029 |
| 4 | learned_weights | 8 | paired | +0.02677 | +0.00029 |
| 4 | stacking | 8 | paired | +0.04913 | +0.01725 |
| 4 | threshold | 8 | paired | +0.02677 | +0.00029 |
| 4 | top_k | 8 | paired | +0.02677 | +0.00029 |
| 5 | – | 8 | paired | +0.02677 | +0.00029 |
| 7 | – | 3 | paired | +0.03289 | +0.00054 |
| 9 | backward_elimination | 3 | paired | +0.03289 | +0.00054 |
| 9 | best_party | 3 | paired | +0.03289 | +0.00054 |
| 9 | cost_aware | 3 | paired | +0.03289 | +0.00054 |
| 9 | diversity_selection | 3 | paired | +0.03289 | +0.00054 |
| 9 | dynamic_selection | 3 | paired | -0.09649 | -0.08350 |
| 9 | equal_weights | 3 | paired | -0.12589 | -0.09953 |
| 9 | exhaustive_selection | 3 | paired | +0.03289 | +0.00054 |
| 9 | forward_selection | 3 | paired | +0.03289 | +0.00054 |
| 9 | learned_weights | 3 | paired | +0.03289 | +0.00054 |
| 9 | stacking | 3 | paired | +0.04648 | +0.01005 |
| 9 | threshold | 3 | paired | +0.03289 | +0.00054 |
| 9 | top_k | 3 | paired | +0.03289 | +0.00054 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03402 | +0.00050 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03402 | +0.00050 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03402 | +0.00050 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03402 | +0.00050 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03402 | +0.00050 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03402 | +0.00050 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03402 | +0.00050 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.15008 | -0.11214 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03402 | +0.00050 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.09576 | -0.08282 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.05510 | +0.01321 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03402 | +0.00050 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03402 | +0.00050 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0539 | 1.1791 | – | – | – |
| 2 | – | – | 16.7910 | – | backward_elimination 1.1525, best_party 1.0490, cost_aware 0.9950, diversity_selection 1.0205, dynamic_selection 4.5005, equal_weights 4.6273, exhaustive_selection 1.0191, forward_selection 1.0338, learned_weights 4.5352, stacking 4.6824, threshold 1.0768, top_k 1.0860 | – | – |
| 3 | – | – | 5.4942 | 1.1175 | – | – | – |
| 4 | – | – | 15.8605 | – | backward_elimination 1.1082, best_party 1.1011, cost_aware 1.1318, diversity_selection 1.1010, dynamic_selection 4.5861, equal_weights 4.4566, exhaustive_selection 1.0849, forward_selection 1.0758, learned_weights 4.3905, stacking 4.5447, threshold 1.0885, top_k 1.0788 | – | – |
| 5 | – | – | 0.0643 | 1.3573 | – | – | – |
| 6 | – | – | 6.0202 | 1.3584 | – | – | – |
| 7 | – | – | 0.0632 | 1.2549 | – | – | – |
| 8 | – | – | 5.9743 | 1.2410 | – | – | – |
| 9 | – | – | 19.0831 | – | backward_elimination 1.0842, best_party 1.0639, cost_aware 1.0655, diversity_selection 1.0788, dynamic_selection 4.9443, equal_weights 4.9542, exhaustive_selection 1.1009, forward_selection 1.0799, learned_weights 4.9350, stacking 5.0103, threshold 1.0608, top_k 1.0659 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
