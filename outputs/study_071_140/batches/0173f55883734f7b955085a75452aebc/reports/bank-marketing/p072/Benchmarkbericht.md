# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60789 | 0.89218 |
| 2 | bank-marketing | random_forest | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49048 | 0.88101 |
| 3 | bank-marketing | random_forest | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56332 | 0.88356 |
| 4 | bank-marketing | random_forest | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60055 | 0.89152 |
| 4 | bank-marketing | random_forest | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60055 | 0.89152 |
| 4 | bank-marketing | random_forest | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60055 | 0.89152 |
| 4 | bank-marketing | random_forest | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60055 | 0.89152 |
| 4 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47750 | 0.88367 |
| 4 | bank-marketing | random_forest | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49121 | 0.88444 |
| 4 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60055 | 0.89152 |
| 4 | bank-marketing | random_forest | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60055 | 0.89152 |
| 4 | bank-marketing | random_forest | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56947 | 0.88986 |
| 4 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61928 | 0.89174 |
| 4 | bank-marketing | random_forest | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57662 | 0.89185 |
| 4 | bank-marketing | random_forest | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60055 | 0.89152 |
| 5 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60049 | 0.89052 |
| 6 | bank-marketing | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60317 | 0.89141 |
| 6 | bank-marketing | random_forest | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60317 | 0.89141 |
| 6 | bank-marketing | random_forest | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60317 | 0.89141 |
| 6 | bank-marketing | random_forest | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60317 | 0.89141 |
| 6 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50415 | 0.88632 |
| 6 | bank-marketing | random_forest | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51598 | 0.88687 |
| 6 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60317 | 0.89141 |
| 6 | bank-marketing | random_forest | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60317 | 0.89141 |
| 6 | bank-marketing | random_forest | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57168 | 0.89141 |
| 6 | bank-marketing | random_forest | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60923 | 0.89196 |
| 6 | bank-marketing | random_forest | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60317 | 0.89141 |
| 6 | bank-marketing | random_forest | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60317 | 0.89141 |
| 7 | bank-marketing | random_forest | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60055 | 0.89152 |
| 8 | bank-marketing | random_forest | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59441 | 0.89008 |
| 8 | bank-marketing | random_forest | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59441 | 0.89008 |
| 8 | bank-marketing | random_forest | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59441 | 0.89008 |
| 8 | bank-marketing | random_forest | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59441 | 0.89008 |
| 8 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49034 | 0.88444 |
| 8 | bank-marketing | random_forest | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51671 | 0.88676 |
| 8 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59441 | 0.89008 |
| 8 | bank-marketing | random_forest | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59441 | 0.89008 |
| 8 | bank-marketing | random_forest | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.52717 | 0.88721 |
| 8 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60935 | 0.89119 |
| 8 | bank-marketing | random_forest | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56980 | 0.89019 |
| 8 | bank-marketing | random_forest | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59441 | 0.89008 |
| 9 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.61986 | 0.89461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.11001 | -0.00951 |
| 3 | – | 1 | paired | -0.04457 | -0.00863 |
| 4 | backward_elimination | 9 | paired | -0.01931 | -0.00310 |
| 4 | best_party | 9 | paired | -0.01931 | -0.00310 |
| 4 | cost_aware | 9 | paired | -0.01931 | -0.00310 |
| 4 | diversity_selection | 9 | paired | -0.01931 | -0.00310 |
| 4 | dynamic_selection | 9 | paired | -0.14236 | -0.01095 |
| 4 | equal_weights | 9 | paired | -0.12865 | -0.01017 |
| 4 | exhaustive_selection | 9 | paired | -0.01931 | -0.00310 |
| 4 | forward_selection | 9 | paired | -0.01931 | -0.00310 |
| 4 | learned_weights | 9 | paired | -0.05039 | -0.00476 |
| 4 | stacking | 9 | paired | -0.00058 | -0.00288 |
| 4 | threshold | 9 | paired | -0.04324 | -0.00276 |
| 4 | top_k | 9 | paired | -0.01931 | -0.00310 |
| 6 | backward_elimination | 5 | paired | +0.00268 | +0.00088 |
| 6 | best_party | 5 | paired | +0.00268 | +0.00088 |
| 6 | cost_aware | 5 | paired | +0.00268 | +0.00088 |
| 6 | diversity_selection | 5 | paired | +0.00268 | +0.00088 |
| 6 | dynamic_selection | 5 | paired | -0.09634 | -0.00420 |
| 6 | equal_weights | 5 | paired | -0.08451 | -0.00365 |
| 6 | exhaustive_selection | 5 | paired | +0.00268 | +0.00088 |
| 6 | forward_selection | 5 | paired | +0.00268 | +0.00088 |
| 6 | learned_weights | 5 | paired | -0.02881 | +0.00088 |
| 6 | stacking | 5 | paired | +0.00874 | +0.00144 |
| 6 | threshold | 5 | paired | +0.00268 | +0.00088 |
| 6 | top_k | 5 | paired | +0.00268 | +0.00088 |
| 7 | – | 9 | paired | -0.01931 | -0.00310 |
| 8 | backward_elimination | 1 | paired | -0.01348 | -0.00210 |
| 8 | best_party | 1 | paired | -0.01348 | -0.00210 |
| 8 | cost_aware | 1 | paired | -0.01348 | -0.00210 |
| 8 | diversity_selection | 1 | paired | -0.01348 | -0.00210 |
| 8 | dynamic_selection | 1 | paired | -0.11755 | -0.00774 |
| 8 | equal_weights | 1 | paired | -0.09118 | -0.00542 |
| 8 | exhaustive_selection | 1 | paired | -0.01348 | -0.00210 |
| 8 | forward_selection | 1 | paired | -0.01348 | -0.00210 |
| 8 | learned_weights | 1 | paired | -0.08072 | -0.00498 |
| 8 | stacking | 1 | paired | +0.00146 | -0.00100 |
| 8 | threshold | 1 | paired | -0.03809 | -0.00199 |
| 8 | top_k | 1 | paired | -0.01348 | -0.00210 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00320 | -0.00081 |
| random_forest | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01004 | -0.00144 |
| random_forest | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01004 | -0.00144 |
| random_forest | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01004 | -0.00144 |
| random_forest | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01004 | -0.00144 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01004 | -0.00144 |
| random_forest | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02622 | -0.00129 |
| random_forest | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01004 | -0.00144 |
| random_forest | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05330 | -0.00295 |
| random_forest | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01004 | -0.00144 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11875 | -0.00763 |
| random_forest | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10145 | -0.00641 |
| random_forest | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05796 | -0.00708 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9057 | 0.0592 | – | – | – |
| 2 | – | – | 0.0230 | 0.0536 | – | – | – |
| 3 | – | – | 0.0197 | 0.0546 | – | – | – |
| 4 | – | – | 1.5913 | – | backward_elimination 0.0491, best_party 0.0477, cost_aware 0.0466, diversity_selection 0.0473, dynamic_selection 0.1344, equal_weights 0.1334, exhaustive_selection 0.0454, forward_selection 0.0461, learned_weights 0.1328, stacking 0.1505, threshold 0.0842, top_k 0.0477 | – | – |
| 5 | – | – | 0.9406 | 0.0559 | – | – | – |
| 6 | – | – | 1.6620 | – | backward_elimination 0.0322, best_party 0.0316, cost_aware 0.0319, diversity_selection 0.0322, dynamic_selection 0.1243, equal_weights 0.1233, exhaustive_selection 0.0307, forward_selection 0.0311, learned_weights 0.1215, stacking 0.1216, threshold 0.0313, top_k 0.0310 | – | – |
| 7 | – | – | 0.0199 | 0.0514 | – | – | – |
| 8 | – | – | 1.5887 | – | backward_elimination 0.0501, best_party 0.0490, cost_aware 0.0497, diversity_selection 0.0507, dynamic_selection 0.1442, equal_weights 0.1439, exhaustive_selection 0.0496, forward_selection 0.0501, learned_weights 0.1448, stacking 0.1478, threshold 0.1112, top_k 0.0505 | – | – |
| 9 | – | – | 0.9094 | 0.0555 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
