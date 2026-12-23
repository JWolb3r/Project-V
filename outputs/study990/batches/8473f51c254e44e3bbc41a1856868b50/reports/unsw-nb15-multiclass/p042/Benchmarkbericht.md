# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 2 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.17929 | 0.34010 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.17566 | 0.32171 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21082 | 0.41305 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.17929 | 0.34010 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.17929 | 0.34010 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21287 | 0.43471 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24340 | 0.49912 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21287 | 0.43471 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21082 | 0.41305 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21287 | 0.43471 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.18264 | 0.34163 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.27263 | 0.63327 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21287 | 0.43471 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21287 | 0.43471 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21674 | 0.44492 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21674 | 0.44492 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21674 | 0.44492 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20972 | 0.43656 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21608 | 0.48509 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20453 | 0.42591 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21674 | 0.44492 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21674 | 0.44492 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20627 | 0.42213 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.26622 | 0.65799 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21674 | 0.44492 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21674 | 0.44492 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20794 | 0.44200 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.18768 | 0.44033 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21205 | 0.48304 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20794 | 0.44200 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21600 | 0.48319 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20794 | 0.44200 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20794 | 0.44200 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20794 | 0.44200 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.18881 | 0.35497 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.23769 | 0.63353 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21205 | 0.48304 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20794 | 0.44200 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.16279 | 0.31875 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.03200 | -0.18881 |
| 3 | – | 1 | paired | -0.03770 | -0.20402 |
| 5 | backward_elimination | 9 | paired | -0.00046 | -0.11586 |
| 5 | best_party | 9 | paired | -0.03200 | -0.18881 |
| 5 | cost_aware | 9 | paired | -0.03200 | -0.18881 |
| 5 | diversity_selection | 9 | paired | +0.00159 | -0.09420 |
| 5 | dynamic_selection | 9 | paired | +0.03211 | -0.02979 |
| 5 | equal_weights | 9 | paired | +0.00159 | -0.09420 |
| 5 | exhaustive_selection | 9 | paired | -0.00046 | -0.11586 |
| 5 | forward_selection | 9 | paired | +0.00159 | -0.09420 |
| 5 | learned_weights | 9 | paired | -0.02864 | -0.18729 |
| 5 | stacking | 9 | paired | +0.06134 | +0.10436 |
| 5 | threshold | 9 | paired | +0.00159 | -0.09420 |
| 5 | top_k | 9 | paired | +0.00159 | -0.09420 |
| 6 | backward_elimination | 1 | paired | +0.00338 | -0.08081 |
| 6 | best_party | 1 | paired | +0.00338 | -0.08081 |
| 6 | cost_aware | 1 | paired | +0.00338 | -0.08081 |
| 6 | diversity_selection | 1 | paired | -0.00364 | -0.08917 |
| 6 | dynamic_selection | 1 | paired | +0.00272 | -0.04064 |
| 6 | equal_weights | 1 | paired | -0.00883 | -0.09982 |
| 6 | exhaustive_selection | 1 | paired | +0.00338 | -0.08081 |
| 6 | forward_selection | 1 | paired | +0.00338 | -0.08081 |
| 6 | learned_weights | 1 | paired | -0.00709 | -0.10360 |
| 6 | stacking | 1 | paired | +0.05286 | +0.13226 |
| 6 | threshold | 1 | paired | +0.00338 | -0.08081 |
| 6 | top_k | 1 | paired | +0.00338 | -0.08081 |
| 7 | backward_elimination | 4 | paired | -0.00396 | -0.08323 |
| 7 | best_party | 4 | paired | -0.02422 | -0.08490 |
| 7 | cost_aware | 4 | paired | +0.00015 | -0.04219 |
| 7 | diversity_selection | 4 | paired | -0.00396 | -0.08323 |
| 7 | dynamic_selection | 4 | paired | +0.00410 | -0.04204 |
| 7 | equal_weights | 4 | paired | -0.00396 | -0.08323 |
| 7 | exhaustive_selection | 4 | paired | -0.00396 | -0.08323 |
| 7 | forward_selection | 4 | paired | -0.00396 | -0.08323 |
| 7 | learned_weights | 4 | paired | -0.02309 | -0.17026 |
| 7 | stacking | 4 | paired | +0.02579 | +0.10830 |
| 7 | threshold | 4 | paired | +0.00015 | -0.04219 |
| 7 | top_k | 4 | paired | -0.00396 | -0.08323 |
| 8 | – | 4 | paired | -0.04911 | -0.20648 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00035 | -0.09330 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00373 | -0.09242 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00949 | -0.10394 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00171 | -0.07240 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00034 | -0.08608 |
| naive_bayes | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04667 | +0.11497 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00035 | -0.09330 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01961 | -0.15372 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00200 | -0.08887 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01761 | -0.11817 |
| naive_bayes | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00034 | -0.08608 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01298 | -0.03749 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03960 | -0.19977 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2398 | 9.2874 | – | – | – |
| 2 | – | – | 0.2012 | 1.3882 | – | 4993024 | – |
| 3 | – | – | 0.0979 | 1.2034 | – | 3497984 | – |
| 4 | – | – | 0.9262 | 8.8559 | – | – | – |
| 5 | – | – | 1.5167 | – | backward_elimination 9.6102, best_party 1.1968, cost_aware 1.4216, diversity_selection 10.7791, dynamic_selection 11.3974, equal_weights 10.5016, exhaustive_selection 9.2632, forward_selection 11.3314, learned_weights 10.4785, stacking 11.5761, threshold 10.4161, top_k 11.5030 | 24387584 | – |
| 6 | – | – | 1.4655 | – | backward_elimination 1.9638, best_party 2.3208, cost_aware 1.8708, diversity_selection 8.8065, dynamic_selection 11.8674, equal_weights 10.2982, exhaustive_selection 2.3967, forward_selection 2.0383, learned_weights 9.8129, stacking 9.2915, threshold 1.9983, top_k 2.7089 | 22675456 | – |
| 7 | – | – | 1.9071 | – | backward_elimination 12.1370, best_party 6.8207, cost_aware 8.3109, diversity_selection 8.4454, dynamic_selection 11.2167, equal_weights 10.2890, exhaustive_selection 9.9411, forward_selection 8.9673, learned_weights 11.4499, stacking 10.3735, threshold 8.8382, top_k 9.7633 | 24272896 | – |
| 8 | – | – | 0.1121 | 1.9124 | – | 4079616 | – |
| 9 | – | – | 1.0792 | 9.6333 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
