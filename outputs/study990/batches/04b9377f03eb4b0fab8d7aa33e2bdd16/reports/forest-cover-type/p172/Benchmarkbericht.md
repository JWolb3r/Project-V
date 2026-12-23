# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | neural_network | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40832 | 0.67757 |
| 1 | forest-cover-type | neural_network | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40832 | 0.67757 |
| 1 | forest-cover-type | neural_network | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40832 | 0.67757 |
| 1 | forest-cover-type | neural_network | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40832 | 0.67757 |
| 1 | forest-cover-type | neural_network | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33236 | 0.67491 |
| 1 | forest-cover-type | neural_network | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.25882 | 0.62514 |
| 1 | forest-cover-type | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40832 | 0.67757 |
| 1 | forest-cover-type | neural_network | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40832 | 0.67757 |
| 1 | forest-cover-type | neural_network | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40734 | 0.67771 |
| 1 | forest-cover-type | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49498 | 0.69663 |
| 1 | forest-cover-type | neural_network | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40832 | 0.67757 |
| 1 | forest-cover-type | neural_network | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40832 | 0.67757 |
| 2 | forest-cover-type | neural_network | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.24840 | 0.56851 |
| 3 | forest-cover-type | neural_network | 123 | central | identity / 1 | 0.34535 | 0.74567 |
| 4 | forest-cover-type | neural_network | 42 | central | identity / 1 | 0.46518 | 0.80623 |
| 5 | forest-cover-type | neural_network | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.28956 | 0.56330 |
| 6 | forest-cover-type | neural_network | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.20407 | 0.53695 |
| 7 | forest-cover-type | neural_network | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37120 | 0.69109 |
| 7 | forest-cover-type | neural_network | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37120 | 0.69109 |
| 7 | forest-cover-type | neural_network | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37120 | 0.69109 |
| 7 | forest-cover-type | neural_network | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37120 | 0.69109 |
| 7 | forest-cover-type | neural_network | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32211 | 0.68782 |
| 7 | forest-cover-type | neural_network | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27228 | 0.64102 |
| 7 | forest-cover-type | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37120 | 0.69109 |
| 7 | forest-cover-type | neural_network | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37120 | 0.69109 |
| 7 | forest-cover-type | neural_network | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37016 | 0.69161 |
| 7 | forest-cover-type | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42848 | 0.70895 |
| 7 | forest-cover-type | neural_network | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37120 | 0.69109 |
| 7 | forest-cover-type | neural_network | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37120 | 0.69109 |
| 8 | forest-cover-type | neural_network | 456 | central | identity / 1 | 0.09365 | 0.48760 |
| 9 | forest-cover-type | neural_network | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32536 | 0.68352 |
| 9 | forest-cover-type | neural_network | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29897 | 0.68494 |
| 9 | forest-cover-type | neural_network | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32536 | 0.68352 |
| 9 | forest-cover-type | neural_network | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32536 | 0.68352 |
| 9 | forest-cover-type | neural_network | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31491 | 0.68533 |
| 9 | forest-cover-type | neural_network | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.25406 | 0.62843 |
| 9 | forest-cover-type | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32536 | 0.68352 |
| 9 | forest-cover-type | neural_network | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32536 | 0.68352 |
| 9 | forest-cover-type | neural_network | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31966 | 0.68767 |
| 9 | forest-cover-type | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47631 | 0.70846 |
| 9 | forest-cover-type | neural_network | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32536 | 0.68352 |
| 9 | forest-cover-type | neural_network | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32536 | 0.68352 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.05686 | -0.12865 |
| 1 | best_party | 4 | paired | -0.05686 | -0.12865 |
| 1 | cost_aware | 4 | paired | -0.05686 | -0.12865 |
| 1 | diversity_selection | 4 | paired | -0.05686 | -0.12865 |
| 1 | dynamic_selection | 4 | paired | -0.13282 | -0.13131 |
| 1 | equal_weights | 4 | paired | -0.20636 | -0.18109 |
| 1 | exhaustive_selection | 4 | paired | -0.05686 | -0.12865 |
| 1 | forward_selection | 4 | paired | -0.05686 | -0.12865 |
| 1 | learned_weights | 4 | paired | -0.05784 | -0.12852 |
| 1 | stacking | 4 | paired | +0.02980 | -0.10959 |
| 1 | threshold | 4 | paired | -0.05686 | -0.12865 |
| 1 | top_k | 4 | paired | -0.05686 | -0.12865 |
| 2 | – | 4 | paired | -0.21678 | -0.23772 |
| 5 | – | 3 | paired | -0.05579 | -0.18237 |
| 6 | – | 8 | paired | +0.11042 | +0.04934 |
| 7 | backward_elimination | 8 | paired | +0.27755 | +0.20349 |
| 7 | best_party | 8 | paired | +0.27755 | +0.20349 |
| 7 | cost_aware | 8 | paired | +0.27755 | +0.20349 |
| 7 | diversity_selection | 8 | paired | +0.27755 | +0.20349 |
| 7 | dynamic_selection | 8 | paired | +0.22846 | +0.20022 |
| 7 | equal_weights | 8 | paired | +0.17863 | +0.15341 |
| 7 | exhaustive_selection | 8 | paired | +0.27755 | +0.20349 |
| 7 | forward_selection | 8 | paired | +0.27755 | +0.20349 |
| 7 | learned_weights | 8 | paired | +0.27651 | +0.20401 |
| 7 | stacking | 8 | paired | +0.33483 | +0.22135 |
| 7 | threshold | 8 | paired | +0.27755 | +0.20349 |
| 7 | top_k | 8 | paired | +0.27755 | +0.20349 |
| 9 | backward_elimination | 3 | paired | -0.01999 | -0.06215 |
| 9 | best_party | 3 | paired | -0.04639 | -0.06073 |
| 9 | cost_aware | 3 | paired | -0.01999 | -0.06215 |
| 9 | diversity_selection | 3 | paired | -0.01999 | -0.06215 |
| 9 | dynamic_selection | 3 | paired | -0.03045 | -0.06034 |
| 9 | equal_weights | 3 | paired | -0.09129 | -0.11724 |
| 9 | exhaustive_selection | 3 | paired | -0.01999 | -0.06215 |
| 9 | forward_selection | 3 | paired | -0.01999 | -0.06215 |
| 9 | learned_weights | 3 | paired | -0.02570 | -0.05800 |
| 9 | stacking | 3 | paired | +0.13096 | -0.03721 |
| 9 | threshold | 3 | paired | -0.01999 | -0.06215 |
| 9 | top_k | 3 | paired | -0.01999 | -0.06215 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06690 | +0.00423 |
| neural_network | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16520 | +0.02485 |
| neural_network | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06690 | +0.00423 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02173 | +0.00285 |
| neural_network | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06690 | +0.00423 |
| neural_network | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06690 | +0.00423 |
| neural_network | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06433 | +0.00583 |
| neural_network | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05405 | -0.12358 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06690 | +0.00423 |
| neural_network | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06690 | +0.00423 |
| neural_network | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05810 | +0.00470 |
| neural_network | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06690 | +0.00423 |
| neural_network | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03967 | -0.04831 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3707.6484 | – | backward_elimination 0.3915, best_party 0.3049, cost_aware 0.3255, diversity_selection 0.2612, dynamic_selection 1.5379, equal_weights 1.5035, exhaustive_selection 0.2924, forward_selection 0.3129, learned_weights 1.4535, stacking 1.4757, threshold 0.3096, top_k 0.2962 | 20492288 | – |
| 2 | – | – | 0.1513 | 0.6033 | – | 16441344 | – |
| 3 | – | – | 480.2437 | 0.8114 | – | – | – |
| 4 | – | – | 582.2851 | 0.7603 | – | – | – |
| 5 | – | – | 0.1490 | 0.5429 | – | 15228928 | – |
| 6 | – | – | 0.2890 | 1.1663 | – | 14979072 | – |
| 7 | – | – | 2098.4446 | – | backward_elimination 0.3678, best_party 0.2801, cost_aware 0.3071, diversity_selection 0.3281, dynamic_selection 1.6697, equal_weights 1.3599, exhaustive_selection 0.3757, forward_selection 0.3805, learned_weights 1.5151, stacking 1.5045, threshold 0.2850, top_k 0.3092 | 18706432 | – |
| 8 | – | – | 21.2466 | 1.9543 | – | – | – |
| 9 | – | – | 2090.3202 | – | backward_elimination 0.7183, best_party 0.3188, cost_aware 0.6688, diversity_selection 0.6812, dynamic_selection 1.4792, equal_weights 1.5628, exhaustive_selection 0.6101, forward_selection 0.6119, learned_weights 1.5210, stacking 1.4602, threshold 0.5931, top_k 0.6014 | 20697088 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
