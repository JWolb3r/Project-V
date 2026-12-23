# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.22403 | 0.42103 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.19441 | 0.41720 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20677 | 0.45178 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.22403 | 0.42103 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.22403 | 0.42103 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20677 | 0.45178 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.23442 | 0.49869 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20677 | 0.45178 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20677 | 0.45178 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20677 | 0.45178 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.22699 | 0.42846 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.22002 | 0.63443 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20677 | 0.45178 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20677 | 0.45178 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20641 | 0.47408 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20649 | 0.47368 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.19441 | 0.41720 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.19441 | 0.41720 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20649 | 0.47368 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.23673 | 0.53104 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20649 | 0.47368 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20649 | 0.47368 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20649 | 0.47368 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.19452 | 0.41739 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.25184 | 0.63510 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.19441 | 0.41720 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20649 | 0.47368 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.24200 | 0.49486 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.24200 | 0.49486 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.24200 | 0.49486 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.24200 | 0.49486 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.23392 | 0.53529 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20522 | 0.47667 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.24200 | 0.49486 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.24200 | 0.49486 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.24257 | 0.49938 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.26291 | 0.65406 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.24200 | 0.49486 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.24200 | 0.49486 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.01067 | -0.10470 |
| 3 | – | 7 | paired | -0.01749 | -0.10804 |
| 4 | backward_elimination | 1 | paired | -0.00659 | -0.07395 |
| 4 | best_party | 1 | paired | +0.01067 | -0.10470 |
| 4 | cost_aware | 1 | paired | +0.01067 | -0.10470 |
| 4 | diversity_selection | 1 | paired | -0.00659 | -0.07395 |
| 4 | dynamic_selection | 1 | paired | +0.02106 | -0.02704 |
| 4 | equal_weights | 1 | paired | -0.00659 | -0.07395 |
| 4 | exhaustive_selection | 1 | paired | -0.00659 | -0.07395 |
| 4 | forward_selection | 1 | paired | -0.00659 | -0.07395 |
| 4 | learned_weights | 1 | paired | +0.01363 | -0.09727 |
| 4 | stacking | 1 | paired | +0.00666 | +0.10870 |
| 4 | threshold | 1 | paired | -0.00659 | -0.07395 |
| 4 | top_k | 1 | paired | -0.00659 | -0.07395 |
| 5 | – | 9 | paired | -0.00487 | -0.05483 |
| 6 | backward_elimination | 7 | paired | -0.00541 | -0.05156 |
| 6 | best_party | 7 | paired | -0.01749 | -0.10804 |
| 6 | cost_aware | 7 | paired | -0.01749 | -0.10804 |
| 6 | diversity_selection | 7 | paired | -0.00541 | -0.05156 |
| 6 | dynamic_selection | 7 | paired | +0.02483 | +0.00581 |
| 6 | equal_weights | 7 | paired | -0.00541 | -0.05156 |
| 6 | exhaustive_selection | 7 | paired | -0.00541 | -0.05156 |
| 6 | forward_selection | 7 | paired | -0.00541 | -0.05156 |
| 6 | learned_weights | 7 | paired | -0.01738 | -0.10784 |
| 6 | stacking | 7 | paired | +0.03994 | +0.10987 |
| 6 | threshold | 7 | paired | -0.01749 | -0.10804 |
| 6 | top_k | 7 | paired | -0.00541 | -0.05156 |
| 8 | backward_elimination | 9 | paired | +0.03072 | -0.03405 |
| 8 | best_party | 9 | paired | +0.03072 | -0.03405 |
| 8 | cost_aware | 9 | paired | +0.03072 | -0.03405 |
| 8 | diversity_selection | 9 | paired | +0.03072 | -0.03405 |
| 8 | dynamic_selection | 9 | paired | +0.02264 | +0.00638 |
| 8 | equal_weights | 9 | paired | -0.00607 | -0.05224 |
| 8 | exhaustive_selection | 9 | paired | +0.03072 | -0.03405 |
| 8 | forward_selection | 9 | paired | +0.03072 | -0.03405 |
| 8 | learned_weights | 9 | paired | +0.03128 | -0.02954 |
| 8 | stacking | 9 | paired | +0.05163 | +0.12515 |
| 8 | threshold | 9 | paired | +0.03072 | -0.03405 |
| 8 | top_k | 9 | paired | +0.03072 | -0.03405 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02284 | -0.00495 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00624 | -0.05318 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00624 | -0.05318 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00624 | -0.05318 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03274 | +0.11457 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00624 | -0.05318 |
| naive_bayes | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00624 | -0.05318 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00221 | -0.07201 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00797 | -0.08226 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00918 | -0.07822 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00797 | -0.08226 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00602 | -0.05925 |
| naive_bayes | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00390 | -0.08919 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1948 | 9.5616 | – | – | – |
| 2 | – | – | 0.1084 | 1.4356 | – | 3448832 | – |
| 3 | – | – | 0.0998 | 9.0325 | – | 3375104 | – |
| 4 | – | – | 1.1128 | – | backward_elimination 10.7736, best_party 1.8685, cost_aware 1.2237, diversity_selection 10.6707, dynamic_selection 10.2079, equal_weights 11.4639, exhaustive_selection 10.7516, forward_selection 9.8107, learned_weights 10.2380, stacking 9.5661, threshold 11.2492, top_k 9.5551 | 23588864 | – |
| 5 | – | – | 0.0427 | 7.9085 | – | 3158016 | – |
| 6 | – | – | 1.3883 | – | backward_elimination 10.4009, best_party 7.1662, cost_aware 7.6596, diversity_selection 9.9208, dynamic_selection 10.1991, equal_weights 8.6265, exhaustive_selection 9.6842, forward_selection 9.6308, learned_weights 8.0796, stacking 9.5023, threshold 8.8357, top_k 10.2557 | 24813568 | – |
| 7 | – | – | 1.1025 | 9.8022 | – | – | – |
| 8 | – | – | 1.0891 | – | backward_elimination 2.2575, best_party 1.8205, cost_aware 1.7775, diversity_selection 1.9961, dynamic_selection 11.6994, equal_weights 10.7886, exhaustive_selection 1.7626, forward_selection 1.9923, learned_weights 11.3953, stacking 11.1649, threshold 1.9706, top_k 1.8748 | 26828800 | – |
| 9 | – | – | 1.0884 | 9.8530 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
