# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 2 | unsw-nb15-binary | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85871 | 0.86879 |
| 3 | unsw-nb15-binary | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85920 | 0.86850 |
| 4 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89074 | 0.89970 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87830 | 0.88972 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86725 | 0.87616 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89074 | 0.89970 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89575 | 0.90485 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89144 | 0.90026 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89074 | 0.89970 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89074 | 0.89970 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88547 | 0.89568 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89718 | 0.90610 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89144 | 0.90026 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89074 | 0.89970 |
| 6 | unsw-nb15-binary | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84225 | 0.85284 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88791 | 0.89685 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85920 | 0.86850 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85920 | 0.86850 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88791 | 0.89685 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89141 | 0.90054 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88786 | 0.89670 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88791 | 0.89685 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88791 | 0.89685 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86640 | 0.87543 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89181 | 0.90068 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88414 | 0.89280 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88791 | 0.89685 |
| 8 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88096 | 0.88973 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86399 | 0.87333 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86399 | 0.87333 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88096 | 0.88973 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89086 | 0.89995 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88534 | 0.89429 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88096 | 0.88973 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88096 | 0.88973 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87263 | 0.88162 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89038 | 0.89933 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88534 | 0.89429 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88096 | 0.88973 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.00639 | -0.00542 |
| 3 | – | 4 | paired | -0.00646 | -0.00628 |
| 5 | backward_elimination | 8 | paired | +0.02484 | +0.02471 |
| 5 | best_party | 8 | paired | +0.01241 | +0.01474 |
| 5 | cost_aware | 8 | paired | +0.00136 | +0.00117 |
| 5 | diversity_selection | 8 | paired | +0.02484 | +0.02471 |
| 5 | dynamic_selection | 8 | paired | +0.02986 | +0.02987 |
| 5 | equal_weights | 8 | paired | +0.02555 | +0.02528 |
| 5 | exhaustive_selection | 8 | paired | +0.02484 | +0.02471 |
| 5 | forward_selection | 8 | paired | +0.02484 | +0.02471 |
| 5 | learned_weights | 8 | paired | +0.01957 | +0.02070 |
| 5 | stacking | 8 | paired | +0.03129 | +0.03111 |
| 5 | threshold | 8 | paired | +0.02555 | +0.02528 |
| 5 | top_k | 8 | paired | +0.02484 | +0.02471 |
| 6 | – | 8 | paired | -0.02365 | -0.02215 |
| 7 | backward_elimination | 4 | paired | +0.02225 | +0.02207 |
| 7 | best_party | 4 | paired | -0.00646 | -0.00628 |
| 7 | cost_aware | 4 | paired | -0.00646 | -0.00628 |
| 7 | diversity_selection | 4 | paired | +0.02225 | +0.02207 |
| 7 | dynamic_selection | 4 | paired | +0.02575 | +0.02577 |
| 7 | equal_weights | 4 | paired | +0.02220 | +0.02192 |
| 7 | exhaustive_selection | 4 | paired | +0.02225 | +0.02207 |
| 7 | forward_selection | 4 | paired | +0.02225 | +0.02207 |
| 7 | learned_weights | 4 | paired | +0.00074 | +0.00065 |
| 7 | stacking | 4 | paired | +0.02615 | +0.02591 |
| 7 | threshold | 4 | paired | +0.01848 | +0.01803 |
| 7 | top_k | 4 | paired | +0.02225 | +0.02207 |
| 9 | backward_elimination | 1 | paired | +0.01586 | +0.01552 |
| 9 | best_party | 1 | paired | -0.00111 | -0.00088 |
| 9 | cost_aware | 1 | paired | -0.00111 | -0.00088 |
| 9 | diversity_selection | 1 | paired | +0.01586 | +0.01552 |
| 9 | dynamic_selection | 1 | paired | +0.02576 | +0.02574 |
| 9 | equal_weights | 1 | paired | +0.02024 | +0.02008 |
| 9 | exhaustive_selection | 1 | paired | +0.01586 | +0.01552 |
| 9 | forward_selection | 1 | paired | +0.01586 | +0.01552 |
| 9 | learned_weights | 1 | paired | +0.00753 | +0.00741 |
| 9 | stacking | 1 | paired | +0.02528 | +0.02512 |
| 9 | threshold | 1 | paired | +0.02024 | +0.02008 |
| 9 | top_k | 1 | paired | +0.01586 | +0.01552 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00928 | +0.00959 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02266 | +0.02243 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00161 | +0.00253 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02098 | +0.02077 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01216 | -0.01128 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02757 | +0.02738 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02098 | +0.02077 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02098 | +0.02077 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02712 | +0.02712 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02142 | +0.02113 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02098 | +0.02077 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00207 | -0.00200 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02098 | +0.02077 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0488 | 274.6724 | – | – | – |
| 2 | – | – | 0.1952 | 92.5313 | – | 4014080 | – |
| 3 | – | – | 0.0837 | 53.1062 | – | 4870144 | – |
| 4 | – | – | 0.4215 | 248.0933 | – | – | – |
| 5 | – | – | 1.0937 | – | backward_elimination 281.5518, best_party 96.1992, cost_aware 175.0590, diversity_selection 266.9294, dynamic_selection 401.9921, equal_weights 406.9390, exhaustive_selection 264.1852, forward_selection 261.1282, learned_weights 424.8678, stacking 430.8638, threshold 436.7345, top_k 271.8417 | 24322048 | – |
| 6 | – | – | 0.0693 | 67.3661 | – | 3297280 | – |
| 7 | – | – | 2.2021 | – | backward_elimination 258.1530, best_party 71.8550, cost_aware 77.5610, diversity_selection 252.3759, dynamic_selection 409.3240, equal_weights 452.3204, exhaustive_selection 294.5588, forward_selection 243.7530, learned_weights 393.0007, stacking 408.5075, threshold 331.6370, top_k 263.8670 | 25964544 | – |
| 8 | – | – | 0.5109 | 166.5428 | – | – | – |
| 9 | – | – | 1.3924 | – | backward_elimination 340.5690, best_party 80.7704, cost_aware 90.6388, diversity_selection 362.5393, dynamic_selection 429.4895, equal_weights 438.2235, exhaustive_selection 348.4944, forward_selection 354.1353, learned_weights 436.5497, stacking 452.5217, threshold 469.4872, top_k 389.3468 | 24428544 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
