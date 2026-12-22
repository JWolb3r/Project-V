# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35383 | 0.72100 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41065 | 0.76363 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41065 | 0.76363 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41065 | 0.76363 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31965 | 0.68724 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35128 | 0.72478 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41065 | 0.76363 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41065 | 0.76363 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41065 | 0.76363 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41946 | 0.76699 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.36392 | 0.73664 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41065 | 0.76363 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41490 | 0.77037 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41490 | 0.77037 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41490 | 0.77037 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41490 | 0.77037 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33852 | 0.71504 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.34951 | 0.73320 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41490 | 0.77037 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41490 | 0.77037 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37111 | 0.74865 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42124 | 0.76133 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37010 | 0.74221 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41490 | 0.77037 |
| 3 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33134 | 0.70230 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.39032 | 0.74560 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38350 | 0.74763 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38350 | 0.74763 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38350 | 0.74763 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38350 | 0.74763 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33950 | 0.71972 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.34614 | 0.73254 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38350 | 0.74763 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38350 | 0.74763 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37054 | 0.74536 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.40980 | 0.75324 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37540 | 0.74270 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38350 | 0.74763 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30286 | 0.68408 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29523 | 0.71193 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37543 | 0.74472 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38605 | 0.74375 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.03222 | -0.02275 |
| 1 | best_party | 9 | paired | +0.02459 | +0.01988 |
| 1 | cost_aware | 9 | paired | +0.02459 | +0.01988 |
| 1 | diversity_selection | 9 | paired | +0.02459 | +0.01988 |
| 1 | dynamic_selection | 9 | paired | -0.06640 | -0.05651 |
| 1 | equal_weights | 9 | paired | -0.03477 | -0.01897 |
| 1 | exhaustive_selection | 9 | paired | +0.02459 | +0.01988 |
| 1 | forward_selection | 9 | paired | +0.02459 | +0.01988 |
| 1 | learned_weights | 9 | paired | +0.02459 | +0.01988 |
| 1 | stacking | 9 | paired | +0.03341 | +0.02324 |
| 1 | threshold | 9 | paired | -0.02213 | -0.00711 |
| 1 | top_k | 9 | paired | +0.02459 | +0.01988 |
| 2 | backward_elimination | 4 | paired | +0.02458 | +0.02477 |
| 2 | best_party | 4 | paired | +0.02458 | +0.02477 |
| 2 | cost_aware | 4 | paired | +0.02458 | +0.02477 |
| 2 | diversity_selection | 4 | paired | +0.02458 | +0.02477 |
| 2 | dynamic_selection | 4 | paired | -0.05180 | -0.03056 |
| 2 | equal_weights | 4 | paired | -0.04081 | -0.01240 |
| 2 | exhaustive_selection | 4 | paired | +0.02458 | +0.02477 |
| 2 | forward_selection | 4 | paired | +0.02458 | +0.02477 |
| 2 | learned_weights | 4 | paired | -0.01921 | +0.00305 |
| 2 | stacking | 4 | paired | +0.03092 | +0.01574 |
| 2 | threshold | 4 | paired | -0.02022 | -0.00339 |
| 2 | top_k | 4 | paired | +0.02458 | +0.02477 |
| 3 | – | 9 | paired | -0.05471 | -0.04144 |
| 5 | backward_elimination | 8 | paired | +0.00807 | +0.00291 |
| 5 | best_party | 8 | paired | +0.00807 | +0.00291 |
| 5 | cost_aware | 8 | paired | +0.00807 | +0.00291 |
| 5 | diversity_selection | 8 | paired | +0.00807 | +0.00291 |
| 5 | dynamic_selection | 8 | paired | -0.03594 | -0.02500 |
| 5 | equal_weights | 8 | paired | -0.02929 | -0.01218 |
| 5 | exhaustive_selection | 8 | paired | +0.00807 | +0.00291 |
| 5 | forward_selection | 8 | paired | +0.00807 | +0.00291 |
| 5 | learned_weights | 8 | paired | -0.00489 | +0.00064 |
| 5 | stacking | 8 | paired | +0.03437 | +0.00852 |
| 5 | threshold | 8 | paired | -0.00003 | -0.00202 |
| 5 | top_k | 8 | paired | +0.00807 | +0.00291 |
| 6 | – | 8 | paired | -0.07257 | -0.06064 |
| 7 | – | 4 | paired | -0.09509 | -0.03367 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01908 | +0.01585 |
| random_forest | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03290 | +0.01583 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05138 | -0.03735 |
| random_forest | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00016 | +0.00786 |
| random_forest | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01908 | +0.01585 |
| random_forest | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01908 | +0.01585 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01908 | +0.01585 |
| random_forest | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00014 | +0.00164 |
| random_forest | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01908 | +0.01585 |
| random_forest | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07413 | -0.04525 |
| random_forest | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01908 | +0.01585 |
| random_forest | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03496 | -0.01451 |
| random_forest | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01413 | -0.00417 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 16.0527 | – | backward_elimination 3.1794, best_party 0.9669, cost_aware 0.9238, diversity_selection 0.9204, dynamic_selection 4.9564, equal_weights 5.1478, exhaustive_selection 0.9040, forward_selection 0.9397, learned_weights 4.9878, stacking 5.0922, threshold 1.9451, top_k 0.9124 | – | – |
| 2 | – | – | 15.7563 | – | backward_elimination 0.8787, best_party 0.8114, cost_aware 0.7795, diversity_selection 0.7978, dynamic_selection 4.8925, equal_weights 4.8965, exhaustive_selection 0.8116, forward_selection 0.7839, learned_weights 4.8076, stacking 4.7085, threshold 1.8164, top_k 0.7880 | – | – |
| 3 | – | – | 0.0431 | 1.1661 | – | – | – |
| 4 | – | – | 5.1335 | 1.1014 | – | – | – |
| 5 | – | – | 15.9071 | – | backward_elimination 0.9734, best_party 0.9748, cost_aware 0.9608, diversity_selection 0.9861, dynamic_selection 5.3374, equal_weights 5.1394, exhaustive_selection 0.9728, forward_selection 1.0020, learned_weights 5.1402, stacking 5.1544, threshold 2.0415, top_k 1.0193 | – | – |
| 6 | – | – | 0.0439 | 1.0930 | – | – | – |
| 7 | – | – | 0.0341 | 1.0527 | – | – | – |
| 8 | – | – | 5.3864 | 1.1682 | – | – | – |
| 9 | – | – | 5.4680 | 1.1569 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
