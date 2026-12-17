# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89193 | 0.90019 |
| 2 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89298 | 0.90116 |
| 3 | unsw-nb15-binary | random_forest | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89068 | 0.89900 |
| 4 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89240 | 0.90054 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89112 | 0.89938 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89112 | 0.89938 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89112 | 0.89938 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89112 | 0.89938 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89467 | 0.90306 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89241 | 0.90083 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89112 | 0.89938 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89112 | 0.89938 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89112 | 0.89938 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89376 | 0.90210 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89241 | 0.90083 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89112 | 0.89938 |
| 6 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89281 | 0.90101 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89234 | 0.90066 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89193 | 0.90019 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89193 | 0.90019 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89234 | 0.90066 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89532 | 0.90360 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89234 | 0.90066 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89234 | 0.90066 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89234 | 0.90066 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89193 | 0.90019 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89641 | 0.90470 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89234 | 0.90066 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89234 | 0.90066 |
| 8 | unsw-nb15-binary | random_forest | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88349 | 0.89365 |
| 9 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89068 | 0.89900 |
| 9 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89068 | 0.89900 |
| 9 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89068 | 0.89900 |
| 9 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89068 | 0.89900 |
| 9 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89902 | 0.90750 |
| 9 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89744 | 0.90591 |
| 9 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89068 | 0.89900 |
| 9 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89068 | 0.89900 |
| 9 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89068 | 0.89900 |
| 9 | unsw-nb15-binary | random_forest | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89307 | 0.90143 |
| 9 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89744 | 0.90591 |
| 9 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89068 | 0.89900 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.00047 | -0.00035 |
| 3 | – | 2 | paired | -0.00230 | -0.00217 |
| 5 | backward_elimination | 6 | paired | -0.00168 | -0.00163 |
| 5 | best_party | 6 | paired | -0.00168 | -0.00163 |
| 5 | cost_aware | 6 | paired | -0.00168 | -0.00163 |
| 5 | diversity_selection | 6 | paired | -0.00168 | -0.00163 |
| 5 | dynamic_selection | 6 | paired | +0.00186 | +0.00205 |
| 5 | equal_weights | 6 | paired | -0.00040 | -0.00018 |
| 5 | exhaustive_selection | 6 | paired | -0.00168 | -0.00163 |
| 5 | forward_selection | 6 | paired | -0.00168 | -0.00163 |
| 5 | learned_weights | 6 | paired | -0.00168 | -0.00163 |
| 5 | stacking | 6 | paired | +0.00095 | +0.00109 |
| 5 | threshold | 6 | paired | -0.00040 | -0.00018 |
| 5 | top_k | 6 | paired | -0.00168 | -0.00163 |
| 7 | backward_elimination | 4 | paired | -0.00006 | +0.00013 |
| 7 | best_party | 4 | paired | -0.00047 | -0.00035 |
| 7 | cost_aware | 4 | paired | -0.00047 | -0.00035 |
| 7 | diversity_selection | 4 | paired | -0.00006 | +0.00013 |
| 7 | dynamic_selection | 4 | paired | +0.00293 | +0.00307 |
| 7 | equal_weights | 4 | paired | -0.00006 | +0.00013 |
| 7 | exhaustive_selection | 4 | paired | -0.00006 | +0.00013 |
| 7 | forward_selection | 4 | paired | -0.00006 | +0.00013 |
| 7 | learned_weights | 4 | paired | -0.00047 | -0.00035 |
| 7 | stacking | 4 | paired | +0.00401 | +0.00416 |
| 7 | threshold | 4 | paired | -0.00006 | +0.00013 |
| 7 | top_k | 4 | paired | -0.00006 | +0.00013 |
| 8 | – | 6 | paired | -0.00932 | -0.00736 |
| 9 | backward_elimination | 2 | paired | -0.00230 | -0.00217 |
| 9 | best_party | 2 | paired | -0.00230 | -0.00217 |
| 9 | cost_aware | 2 | paired | -0.00230 | -0.00217 |
| 9 | diversity_selection | 2 | paired | -0.00230 | -0.00217 |
| 9 | dynamic_selection | 2 | paired | +0.00603 | +0.00634 |
| 9 | equal_weights | 2 | paired | +0.00445 | +0.00475 |
| 9 | exhaustive_selection | 2 | paired | -0.00230 | -0.00217 |
| 9 | forward_selection | 2 | paired | -0.00230 | -0.00217 |
| 9 | learned_weights | 2 | paired | -0.00230 | -0.00217 |
| 9 | stacking | 2 | paired | +0.00009 | +0.00026 |
| 9 | threshold | 2 | paired | +0.00445 | +0.00475 |
| 9 | top_k | 2 | paired | -0.00230 | -0.00217 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00361 | +0.00382 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00135 | -0.00122 |
| random_forest | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00135 | -0.00122 |
| random_forest | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00149 | -0.00138 |
| random_forest | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00133 | +0.00156 |
| random_forest | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00135 | -0.00122 |
| random_forest | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00133 | +0.00156 |
| random_forest | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00149 | -0.00138 |
| random_forest | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00135 | -0.00122 |
| random_forest | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00135 | -0.00122 |
| random_forest | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00149 | -0.00138 |
| random_forest | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00168 | +0.00184 |
| random_forest | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00403 | -0.00329 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2213 | 3.2477 | – | 4018176 | – |
| 2 | – | – | 10.1877 | 3.4713 | – | – | – |
| 3 | – | – | 0.1542 | 3.1703 | – | 3330048 | – |
| 4 | – | – | 12.1351 | 3.5910 | – | – | – |
| 5 | – | – | 15.6129 | – | backward_elimination 3.1988, best_party 3.1557, cost_aware 3.2275, diversity_selection 2.9572, dynamic_selection 5.8822, equal_weights 6.4281, exhaustive_selection 2.8259, forward_selection 3.2194, learned_weights 5.3560, stacking 6.4183, threshold 5.9276, top_k 2.6446 | 24330240 | – |
| 6 | – | – | 10.6666 | 3.3133 | – | – | – |
| 7 | – | – | 15.3474 | – | backward_elimination 6.4468, best_party 2.2107, cost_aware 2.6702, diversity_selection 5.9516, dynamic_selection 5.8298, equal_weights 5.1595, exhaustive_selection 5.0658, forward_selection 4.8957, learned_weights 4.4584, stacking 5.0350, threshold 4.8945, top_k 4.8548 | 27070464 | – |
| 8 | – | – | 0.0899 | 3.0427 | – | 4927488 | – |
| 9 | – | – | 14.9024 | – | backward_elimination 2.3901, best_party 2.3532, cost_aware 2.3171, diversity_selection 2.2477, dynamic_selection 4.5928, equal_weights 4.6450, exhaustive_selection 2.3613, forward_selection 2.2578, learned_weights 4.5014, stacking 4.4222, threshold 4.3053, top_k 2.3628 | 26058752 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
