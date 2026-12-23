# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88068 | 0.88943 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88068 | 0.88943 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88068 | 0.88943 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88068 | 0.88943 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88449 | 0.89344 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88542 | 0.89427 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88068 | 0.88943 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88068 | 0.88943 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88094 | 0.88968 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88276 | 0.89154 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88542 | 0.89427 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88068 | 0.88943 |
| 3 | unsw-nb15-binary | neural_network | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88041 | 0.88896 |
| 4 | unsw-nb15-binary | neural_network | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87981 | 0.88893 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88347 | 0.89256 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87981 | 0.88893 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87981 | 0.88893 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88347 | 0.89256 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88315 | 0.89226 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88347 | 0.89256 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88347 | 0.89256 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88347 | 0.89256 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87982 | 0.88893 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88121 | 0.89032 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87981 | 0.88893 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88347 | 0.89256 |
| 6 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88585 | 0.89427 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88041 | 0.88896 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88041 | 0.88896 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88585 | 0.89427 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88662 | 0.89510 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88585 | 0.89427 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88585 | 0.89427 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88585 | 0.89427 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88065 | 0.88919 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88255 | 0.89107 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88585 | 0.89427 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88585 | 0.89427 |
| 8 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |
| 9 | unsw-nb15-binary | neural_network | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88068 | 0.88943 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | +0.00765 | +0.00798 |
| 2 | best_party | 8 | paired | +0.00765 | +0.00798 |
| 2 | cost_aware | 8 | paired | +0.00765 | +0.00798 |
| 2 | diversity_selection | 8 | paired | +0.00765 | +0.00798 |
| 2 | dynamic_selection | 8 | paired | +0.01145 | +0.01199 |
| 2 | equal_weights | 8 | paired | +0.01239 | +0.01283 |
| 2 | exhaustive_selection | 8 | paired | +0.00765 | +0.00798 |
| 2 | forward_selection | 8 | paired | +0.00765 | +0.00798 |
| 2 | learned_weights | 8 | paired | +0.00791 | +0.00824 |
| 2 | stacking | 8 | paired | +0.00973 | +0.01009 |
| 2 | threshold | 8 | paired | +0.01239 | +0.01283 |
| 2 | top_k | 8 | paired | +0.00765 | +0.00798 |
| 3 | – | 6 | paired | +0.00347 | +0.00347 |
| 4 | – | 1 | paired | +0.00040 | +0.00092 |
| 5 | backward_elimination | 1 | paired | +0.00405 | +0.00456 |
| 5 | best_party | 1 | paired | +0.00040 | +0.00092 |
| 5 | cost_aware | 1 | paired | +0.00040 | +0.00092 |
| 5 | diversity_selection | 1 | paired | +0.00405 | +0.00456 |
| 5 | dynamic_selection | 1 | paired | +0.00374 | +0.00425 |
| 5 | equal_weights | 1 | paired | +0.00405 | +0.00456 |
| 5 | exhaustive_selection | 1 | paired | +0.00405 | +0.00456 |
| 5 | forward_selection | 1 | paired | +0.00405 | +0.00456 |
| 5 | learned_weights | 1 | paired | +0.00040 | +0.00093 |
| 5 | stacking | 1 | paired | +0.00180 | +0.00232 |
| 5 | threshold | 1 | paired | +0.00040 | +0.00092 |
| 5 | top_k | 1 | paired | +0.00405 | +0.00456 |
| 7 | backward_elimination | 6 | paired | +0.00891 | +0.00878 |
| 7 | best_party | 6 | paired | +0.00347 | +0.00347 |
| 7 | cost_aware | 6 | paired | +0.00347 | +0.00347 |
| 7 | diversity_selection | 6 | paired | +0.00891 | +0.00878 |
| 7 | dynamic_selection | 6 | paired | +0.00968 | +0.00960 |
| 7 | equal_weights | 6 | paired | +0.00891 | +0.00878 |
| 7 | exhaustive_selection | 6 | paired | +0.00891 | +0.00878 |
| 7 | forward_selection | 6 | paired | +0.00891 | +0.00878 |
| 7 | learned_weights | 6 | paired | +0.00371 | +0.00370 |
| 7 | stacking | 6 | paired | +0.00561 | +0.00558 |
| 7 | threshold | 6 | paired | +0.00891 | +0.00878 |
| 7 | top_k | 6 | paired | +0.00891 | +0.00878 |
| 9 | – | 8 | paired | +0.00765 | +0.00798 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00723 | +0.00751 |
| neural_network | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00401 | +0.00429 |
| neural_network | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00845 | +0.00872 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00829 | +0.00862 |
| neural_network | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00687 | +0.00711 |
| neural_network | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00384 | +0.00413 |
| neural_network | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00571 | +0.00600 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00687 | +0.00711 |
| neural_network | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00687 | +0.00711 |
| neural_network | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00384 | +0.00413 |
| neural_network | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00687 | +0.00711 |
| neural_network | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00687 | +0.00711 |
| neural_network | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00384 | +0.00413 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 115.0745 | 1.6387 | – | – | – |
| 2 | – | – | 255.0868 | – | backward_elimination 2.3045, best_party 1.7174, cost_aware 1.8067, diversity_selection 1.7224, dynamic_selection 2.3924, equal_weights 2.2618, exhaustive_selection 1.5566, forward_selection 1.2846, learned_weights 2.0563, stacking 2.3632, threshold 2.5915, top_k 1.8694 | 26210304 | – |
| 3 | – | – | 0.1061 | 0.6183 | – | 4886528 | – |
| 4 | – | – | 0.1721 | 2.1533 | – | 3272704 | – |
| 5 | – | – | 247.2415 | – | backward_elimination 2.7203, best_party 1.6943, cost_aware 1.8702, diversity_selection 2.1542, dynamic_selection 3.3158, equal_weights 2.6857, exhaustive_selection 2.1843, forward_selection 1.5286, learned_weights 2.3055, stacking 2.8923, threshold 1.2261, top_k 3.0265 | 25284608 | – |
| 6 | – | – | 169.0860 | 1.9035 | – | – | – |
| 7 | – | – | 204.2745 | – | backward_elimination 2.4092, best_party 0.6500, cost_aware 0.4867, diversity_selection 3.0648, dynamic_selection 2.8842, equal_weights 3.2500, exhaustive_selection 2.3539, forward_selection 2.7309, learned_weights 2.2025, stacking 2.0979, threshold 2.2749, top_k 2.4688 | 24182784 | – |
| 8 | – | – | 154.7810 | 1.7851 | – | – | – |
| 9 | – | – | 0.0832 | 1.5508 | – | 2674688 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
