# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87203 | 0.88435 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89750 | 0.90589 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88686 | 0.89632 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89730 | 0.90605 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89750 | 0.90589 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90000 | 0.90939 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89616 | 0.90564 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89750 | 0.90589 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89750 | 0.90589 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89659 | 0.90506 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89850 | 0.90691 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89616 | 0.90564 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89750 | 0.90589 |
| 3 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89219 | 0.90034 |
| 4 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89308 | 0.90127 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89243 | 0.90146 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87888 | 0.88817 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89521 | 0.90447 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89433 | 0.90311 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89796 | 0.90692 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89696 | 0.90597 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89243 | 0.90146 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89433 | 0.90311 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88886 | 0.89761 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89570 | 0.90460 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89696 | 0.90597 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89433 | 0.90311 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89666 | 0.90549 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87690 | 0.88543 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90084 | 0.91019 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89666 | 0.90549 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89990 | 0.90975 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89717 | 0.90711 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89666 | 0.90549 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89666 | 0.90549 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87690 | 0.88543 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89961 | 0.90807 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89717 | 0.90711 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90084 | 0.91019 |
| 7 | unsw-nb15-binary | random_forest | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87706 | 0.89097 |
| 8 | unsw-nb15-binary | random_forest | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90142 | 0.90981 |
| 9 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89296 | 0.90115 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.02016 | -0.01599 |
| 2 | backward_elimination | 4 | paired | +0.00442 | +0.00463 |
| 2 | best_party | 4 | paired | -0.00622 | -0.00495 |
| 2 | cost_aware | 4 | paired | +0.00422 | +0.00478 |
| 2 | diversity_selection | 4 | paired | +0.00442 | +0.00463 |
| 2 | dynamic_selection | 4 | paired | +0.00692 | +0.00812 |
| 2 | equal_weights | 4 | paired | +0.00308 | +0.00437 |
| 2 | exhaustive_selection | 4 | paired | +0.00442 | +0.00463 |
| 2 | forward_selection | 4 | paired | +0.00442 | +0.00463 |
| 2 | learned_weights | 4 | paired | +0.00351 | +0.00380 |
| 2 | stacking | 4 | paired | +0.00542 | +0.00564 |
| 2 | threshold | 4 | paired | +0.00308 | +0.00437 |
| 2 | top_k | 4 | paired | +0.00442 | +0.00463 |
| 5 | backward_elimination | 3 | paired | +0.00023 | +0.00112 |
| 5 | best_party | 3 | paired | -0.01331 | -0.01217 |
| 5 | cost_aware | 3 | paired | +0.00302 | +0.00413 |
| 5 | diversity_selection | 3 | paired | +0.00213 | +0.00278 |
| 5 | dynamic_selection | 3 | paired | +0.00576 | +0.00658 |
| 5 | equal_weights | 3 | paired | +0.00477 | +0.00563 |
| 5 | exhaustive_selection | 3 | paired | +0.00023 | +0.00112 |
| 5 | forward_selection | 3 | paired | +0.00213 | +0.00278 |
| 5 | learned_weights | 3 | paired | -0.00333 | -0.00273 |
| 5 | stacking | 3 | paired | +0.00350 | +0.00426 |
| 5 | threshold | 3 | paired | +0.00477 | +0.00563 |
| 5 | top_k | 3 | paired | +0.00213 | +0.00278 |
| 6 | backward_elimination | 9 | paired | +0.00370 | +0.00434 |
| 6 | best_party | 9 | paired | -0.01605 | -0.01572 |
| 6 | cost_aware | 9 | paired | +0.00788 | +0.00903 |
| 6 | diversity_selection | 9 | paired | +0.00370 | +0.00434 |
| 6 | dynamic_selection | 9 | paired | +0.00694 | +0.00859 |
| 6 | equal_weights | 9 | paired | +0.00421 | +0.00596 |
| 6 | exhaustive_selection | 9 | paired | +0.00370 | +0.00434 |
| 6 | forward_selection | 9 | paired | +0.00370 | +0.00434 |
| 6 | learned_weights | 9 | paired | -0.01605 | -0.01572 |
| 6 | stacking | 9 | paired | +0.00665 | +0.00692 |
| 6 | threshold | 9 | paired | +0.00421 | +0.00596 |
| 6 | top_k | 9 | paired | +0.00788 | +0.00903 |
| 7 | – | 9 | paired | -0.01590 | -0.01018 |
| 8 | – | 4 | paired | +0.00834 | +0.00854 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01186 | -0.01095 |
| random_forest | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00529 | -0.00488 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00278 | +0.00336 |
| random_forest | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00278 | +0.00336 |
| random_forest | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00924 | -0.00588 |
| random_forest | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00481 | +0.00548 |
| random_forest | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00402 | +0.00532 |
| random_forest | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00342 | +0.00391 |
| random_forest | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00402 | +0.00532 |
| random_forest | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00519 | +0.00561 |
| random_forest | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00342 | +0.00391 |
| random_forest | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00504 | +0.00598 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00654 | +0.00777 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0265 | 0.8402 | – | – | – |
| 2 | – | – | 11.1282 | – | backward_elimination 2.2308, best_party 0.7783, cost_aware 1.4574, diversity_selection 2.1517, dynamic_selection 3.6811, equal_weights 3.7178, exhaustive_selection 2.1582, forward_selection 2.1671, learned_weights 3.5290, stacking 3.6541, threshold 3.4431, top_k 2.1270 | – | – |
| 3 | – | – | 3.7275 | 0.8772 | – | – | – |
| 4 | – | – | 3.8065 | 0.8853 | – | – | – |
| 5 | – | – | 11.3403 | – | backward_elimination 1.5597, best_party 0.6401, cost_aware 1.5590, diversity_selection 2.1193, dynamic_selection 3.7452, equal_weights 3.6140, exhaustive_selection 1.5427, forward_selection 2.2363, learned_weights 3.5987, stacking 3.7831, threshold 3.7303, top_k 2.2463 | – | – |
| 6 | – | – | 11.1324 | – | backward_elimination 2.1310, best_party 0.6776, cost_aware 1.4115, diversity_selection 2.2421, dynamic_selection 3.6175, equal_weights 3.6841, exhaustive_selection 2.2584, forward_selection 2.1296, learned_weights 3.5874, stacking 3.5116, threshold 3.5096, top_k 1.3999 | – | – |
| 7 | – | – | 0.0250 | 0.7731 | – | – | – |
| 8 | – | – | 0.0261 | 0.7851 | – | – | – |
| 9 | – | – | 3.9942 | 0.8881 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
