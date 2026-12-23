# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20509 | 0.51706 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.19847 | 0.51630 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.19847 | 0.51630 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20509 | 0.51706 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.18695 | 0.52071 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20509 | 0.51706 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20509 | 0.51706 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20509 | 0.51706 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.19848 | 0.51633 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.25311 | 0.63858 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.19847 | 0.51630 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20509 | 0.51706 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20749 | 0.52251 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20784 | 0.52021 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20784 | 0.52021 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20749 | 0.52251 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.18786 | 0.52088 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20749 | 0.52251 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20749 | 0.52251 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20749 | 0.52251 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20785 | 0.52022 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24676 | 0.64218 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20784 | 0.52021 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20749 | 0.52251 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.17732 | 0.41343 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20362 | 0.51994 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.19336 | 0.41613 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.19336 | 0.41613 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20362 | 0.51994 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.18791 | 0.52288 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20362 | 0.51994 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20362 | 0.51994 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20362 | 0.51994 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.18100 | 0.51279 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.25139 | 0.62337 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20362 | 0.51994 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20362 | 0.51994 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14440 | 0.35542 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.18099 | 0.51279 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.00827 | -0.00867 |
| 1 | best_party | 3 | paired | -0.01488 | -0.00943 |
| 1 | cost_aware | 3 | paired | -0.01488 | -0.00943 |
| 1 | diversity_selection | 3 | paired | -0.00827 | -0.00867 |
| 1 | dynamic_selection | 3 | paired | -0.02641 | -0.00502 |
| 1 | equal_weights | 3 | paired | -0.00827 | -0.00867 |
| 1 | exhaustive_selection | 3 | paired | -0.00827 | -0.00867 |
| 1 | forward_selection | 3 | paired | -0.00827 | -0.00867 |
| 1 | learned_weights | 3 | paired | -0.01488 | -0.00940 |
| 1 | stacking | 3 | paired | +0.03975 | +0.11285 |
| 1 | threshold | 3 | paired | -0.01488 | -0.00943 |
| 1 | top_k | 3 | paired | -0.00827 | -0.00867 |
| 2 | backward_elimination | 8 | paired | -0.00441 | -0.00273 |
| 2 | best_party | 8 | paired | -0.00406 | -0.00502 |
| 2 | cost_aware | 8 | paired | -0.00406 | -0.00502 |
| 2 | diversity_selection | 8 | paired | -0.00441 | -0.00273 |
| 2 | dynamic_selection | 8 | paired | -0.02404 | -0.00435 |
| 2 | equal_weights | 8 | paired | -0.00441 | -0.00273 |
| 2 | exhaustive_selection | 8 | paired | -0.00441 | -0.00273 |
| 2 | forward_selection | 8 | paired | -0.00441 | -0.00273 |
| 2 | learned_weights | 8 | paired | -0.00405 | -0.00501 |
| 2 | stacking | 8 | paired | +0.03487 | +0.11695 |
| 2 | threshold | 8 | paired | -0.00406 | -0.00502 |
| 2 | top_k | 8 | paired | -0.00441 | -0.00273 |
| 4 | – | 3 | paired | -0.03604 | -0.11230 |
| 5 | backward_elimination | 9 | paired | -0.00766 | -0.00898 |
| 5 | best_party | 9 | paired | -0.01793 | -0.11279 |
| 5 | cost_aware | 9 | paired | -0.01793 | -0.11279 |
| 5 | diversity_selection | 9 | paired | -0.00766 | -0.00898 |
| 5 | dynamic_selection | 9 | paired | -0.02337 | -0.00603 |
| 5 | equal_weights | 9 | paired | -0.00766 | -0.00898 |
| 5 | exhaustive_selection | 9 | paired | -0.00766 | -0.00898 |
| 5 | forward_selection | 9 | paired | -0.00766 | -0.00898 |
| 5 | learned_weights | 9 | paired | -0.03029 | -0.01612 |
| 5 | stacking | 9 | paired | +0.04010 | +0.09446 |
| 5 | threshold | 9 | paired | -0.00766 | -0.00898 |
| 5 | top_k | 9 | paired | -0.00766 | -0.00898 |
| 6 | – | 8 | paired | -0.06749 | -0.16982 |
| 7 | – | 9 | paired | -0.03029 | -0.01612 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00678 | -0.00679 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03824 | +0.10808 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01229 | -0.04241 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00678 | -0.00679 |
| naive_bayes | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04461 | -0.09941 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00887 | -0.00781 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02461 | -0.00514 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00678 | -0.00679 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01641 | -0.01018 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00678 | -0.00679 |
| naive_bayes | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00678 | -0.00679 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01229 | -0.04241 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00678 | -0.00679 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.4185 | – | backward_elimination 11.1512, best_party 5.6052, cost_aware 5.3929, diversity_selection 12.0672, dynamic_selection 11.0587, equal_weights 9.2708, exhaustive_selection 11.5614, forward_selection 10.9516, learned_weights 10.4462, stacking 11.1041, threshold 4.9072, top_k 9.9850 | 23736320 | – |
| 2 | – | – | 1.4584 | – | backward_elimination 10.7908, best_party 4.7305, cost_aware 5.4547, diversity_selection 10.3897, dynamic_selection 10.8243, equal_weights 10.7205, exhaustive_selection 10.5779, forward_selection 9.8103, learned_weights 10.0713, stacking 9.6938, threshold 4.7445, top_k 10.8073 | 25468928 | – |
| 3 | – | – | 0.9939 | 7.8270 | – | – | – |
| 4 | – | – | 0.1901 | 5.7359 | – | 4354048 | – |
| 5 | – | – | 1.0918 | – | backward_elimination 11.2410, best_party 5.0778, cost_aware 5.4906, diversity_selection 10.2795, dynamic_selection 11.4493, equal_weights 11.3663, exhaustive_selection 11.0045, forward_selection 12.6232, learned_weights 10.9481, stacking 12.0773, threshold 11.6992, top_k 10.1269 | 25972736 | – |
| 6 | – | – | 0.1122 | 5.0433 | – | 3190784 | – |
| 7 | – | – | 0.1071 | 4.6284 | – | 5128192 | – |
| 8 | – | – | 1.0539 | 9.2481 | – | – | – |
| 9 | – | – | 1.3621 | 9.0697 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
