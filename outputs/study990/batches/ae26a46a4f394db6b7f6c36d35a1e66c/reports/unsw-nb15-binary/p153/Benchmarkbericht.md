# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 2 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 3 | unsw-nb15-binary | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87223 | 0.88064 |
| 4 | unsw-nb15-binary | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87643 | 0.88500 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88151 | 0.88989 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88151 | 0.88989 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88151 | 0.88989 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88461 | 0.89305 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88151 | 0.88989 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88461 | 0.89305 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88151 | 0.88989 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88151 | 0.88989 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88152 | 0.88990 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88375 | 0.89218 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88151 | 0.88989 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88151 | 0.88989 |
| 6 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87223 | 0.88064 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87223 | 0.88064 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87223 | 0.88064 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87485 | 0.88332 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87223 | 0.88064 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87485 | 0.88332 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87223 | 0.88064 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87223 | 0.88064 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87224 | 0.88065 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87409 | 0.88254 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87223 | 0.88064 |
| 7 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87223 | 0.88064 |
| 8 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87643 | 0.88500 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87643 | 0.88500 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87643 | 0.88500 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87969 | 0.88831 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87643 | 0.88500 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87969 | 0.88831 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87643 | 0.88500 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87643 | 0.88500 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87643 | 0.88500 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87838 | 0.88698 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87643 | 0.88500 |
| 9 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87643 | 0.88500 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.47443 | -0.20738 |
| 3 | – | 6 | paired | -0.00471 | -0.00485 |
| 4 | – | 8 | paired | +0.00340 | +0.00355 |
| 5 | backward_elimination | 2 | paired | +0.00210 | +0.00189 |
| 5 | best_party | 2 | paired | +0.00210 | +0.00189 |
| 5 | cost_aware | 2 | paired | +0.00210 | +0.00189 |
| 5 | diversity_selection | 2 | paired | +0.00519 | +0.00505 |
| 5 | dynamic_selection | 2 | paired | +0.00210 | +0.00189 |
| 5 | equal_weights | 2 | paired | +0.00519 | +0.00505 |
| 5 | exhaustive_selection | 2 | paired | +0.00210 | +0.00189 |
| 5 | forward_selection | 2 | paired | +0.00210 | +0.00189 |
| 5 | learned_weights | 2 | paired | +0.00211 | +0.00190 |
| 5 | stacking | 2 | paired | +0.00434 | +0.00417 |
| 5 | threshold | 2 | paired | +0.00210 | +0.00189 |
| 5 | top_k | 2 | paired | +0.00210 | +0.00189 |
| 7 | backward_elimination | 6 | paired | -0.00471 | -0.00485 |
| 7 | best_party | 6 | paired | -0.00471 | -0.00485 |
| 7 | cost_aware | 6 | paired | -0.00471 | -0.00485 |
| 7 | diversity_selection | 6 | paired | -0.00209 | -0.00217 |
| 7 | dynamic_selection | 6 | paired | -0.00471 | -0.00485 |
| 7 | equal_weights | 6 | paired | -0.00209 | -0.00217 |
| 7 | exhaustive_selection | 6 | paired | -0.00471 | -0.00485 |
| 7 | forward_selection | 6 | paired | -0.00471 | -0.00485 |
| 7 | learned_weights | 6 | paired | -0.00470 | -0.00484 |
| 7 | stacking | 6 | paired | -0.00285 | -0.00295 |
| 7 | threshold | 6 | paired | -0.00471 | -0.00485 |
| 7 | top_k | 6 | paired | -0.00471 | -0.00485 |
| 9 | backward_elimination | 8 | paired | +0.00340 | +0.00355 |
| 9 | best_party | 8 | paired | +0.00340 | +0.00355 |
| 9 | cost_aware | 8 | paired | +0.00340 | +0.00355 |
| 9 | diversity_selection | 8 | paired | +0.00665 | +0.00686 |
| 9 | dynamic_selection | 8 | paired | +0.00340 | +0.00355 |
| 9 | equal_weights | 8 | paired | +0.00665 | +0.00686 |
| 9 | exhaustive_selection | 8 | paired | +0.00340 | +0.00355 |
| 9 | forward_selection | 8 | paired | +0.00340 | +0.00355 |
| 9 | learned_weights | 8 | paired | +0.00340 | +0.00355 |
| 9 | stacking | 8 | paired | +0.00535 | +0.00553 |
| 9 | threshold | 8 | paired | +0.00340 | +0.00355 |
| 9 | top_k | 8 | paired | +0.00340 | +0.00355 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00026 | +0.00019 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00026 | +0.00019 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00026 | +0.00019 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00325 | +0.00325 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00026 | +0.00019 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00026 | +0.00019 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.15858 | -0.06956 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00325 | +0.00325 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00026 | +0.00019 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00026 | +0.00019 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00228 | +0.00225 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00027 | +0.00020 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00026 | +0.00019 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0683 | 1.2254 | – | 3899392 | – |
| 2 | – | – | 124.9652 | 1.6515 | – | – | – |
| 3 | – | – | 0.0814 | 2.2034 | – | 4395008 | – |
| 4 | – | – | 0.2125 | 3.0305 | – | 3203072 | – |
| 5 | – | – | 92.0538 | – | backward_elimination 1.3512, best_party 1.3644, cost_aware 1.1619, diversity_selection 2.6527, dynamic_selection 2.0348, equal_weights 2.7154, exhaustive_selection 1.2621, forward_selection 1.4013, learned_weights 2.5861, stacking 2.9667, threshold 1.5332, top_k 1.4270 | 24690688 | – |
| 6 | – | – | 164.3595 | 1.9713 | – | – | – |
| 7 | – | – | 126.1288 | – | backward_elimination 1.4484, best_party 1.8048, cost_aware 1.4886, diversity_selection 3.1207, dynamic_selection 3.7338, equal_weights 3.0312, exhaustive_selection 1.7742, forward_selection 1.9389, learned_weights 3.4859, stacking 2.9462, threshold 1.9711, top_k 1.8093 | 25014272 | – |
| 8 | – | – | 151.7142 | 1.9227 | – | – | – |
| 9 | – | – | 144.7546 | – | backward_elimination 2.0615, best_party 1.4396, cost_aware 1.5703, diversity_selection 4.0860, dynamic_selection 3.1203, equal_weights 2.4927, exhaustive_selection 1.8322, forward_selection 2.1231, learned_weights 2.9274, stacking 3.2884, threshold 2.3869, top_k 1.6312 | 25743360 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
