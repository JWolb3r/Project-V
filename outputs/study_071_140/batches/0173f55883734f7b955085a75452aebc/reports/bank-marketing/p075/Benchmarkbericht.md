# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60789 | 0.89218 |
| 2 | bank-marketing | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55696 | 0.88632 |
| 3 | bank-marketing | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59896 | 0.89063 |
| 3 | bank-marketing | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59896 | 0.89063 |
| 3 | bank-marketing | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59896 | 0.89063 |
| 3 | bank-marketing | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59896 | 0.89063 |
| 3 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49402 | 0.88488 |
| 3 | bank-marketing | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52911 | 0.88776 |
| 3 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59896 | 0.89063 |
| 3 | bank-marketing | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59896 | 0.89063 |
| 3 | bank-marketing | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53240 | 0.88809 |
| 3 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.61308 | 0.89041 |
| 3 | bank-marketing | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.58540 | 0.89307 |
| 3 | bank-marketing | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59896 | 0.89063 |
| 4 | bank-marketing | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53723 | 0.88223 |
| 5 | bank-marketing | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59428 | 0.89097 |
| 5 | bank-marketing | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59428 | 0.89097 |
| 5 | bank-marketing | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59428 | 0.89097 |
| 5 | bank-marketing | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59428 | 0.89097 |
| 5 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52300 | 0.88787 |
| 5 | bank-marketing | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55564 | 0.89074 |
| 5 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59428 | 0.89097 |
| 5 | bank-marketing | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59428 | 0.89097 |
| 5 | bank-marketing | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55314 | 0.89030 |
| 5 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.61400 | 0.89074 |
| 5 | bank-marketing | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57070 | 0.89108 |
| 5 | bank-marketing | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59428 | 0.89097 |
| 6 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60049 | 0.89052 |
| 7 | bank-marketing | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59785 | 0.89063 |
| 7 | bank-marketing | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59785 | 0.89063 |
| 7 | bank-marketing | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59785 | 0.89063 |
| 7 | bank-marketing | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59785 | 0.89063 |
| 7 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52572 | 0.88732 |
| 7 | bank-marketing | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54323 | 0.88787 |
| 7 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59785 | 0.89063 |
| 7 | bank-marketing | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59785 | 0.89063 |
| 7 | bank-marketing | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56938 | 0.89041 |
| 7 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.61900 | 0.89152 |
| 7 | bank-marketing | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59785 | 0.89063 |
| 7 | bank-marketing | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59785 | 0.89063 |
| 8 | bank-marketing | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52672 | 0.88146 |
| 9 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.61986 | 0.89461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.05093 | -0.00586 |
| 3 | backward_elimination | 9 | paired | -0.02090 | -0.00398 |
| 3 | best_party | 9 | paired | -0.02090 | -0.00398 |
| 3 | cost_aware | 9 | paired | -0.02090 | -0.00398 |
| 3 | diversity_selection | 9 | paired | -0.02090 | -0.00398 |
| 3 | dynamic_selection | 9 | paired | -0.12584 | -0.00973 |
| 3 | equal_weights | 9 | paired | -0.09075 | -0.00686 |
| 3 | exhaustive_selection | 9 | paired | -0.02090 | -0.00398 |
| 3 | forward_selection | 9 | paired | -0.02090 | -0.00398 |
| 3 | learned_weights | 9 | paired | -0.08746 | -0.00652 |
| 3 | stacking | 9 | paired | -0.00678 | -0.00420 |
| 3 | threshold | 9 | paired | -0.03446 | -0.00155 |
| 3 | top_k | 9 | paired | -0.02090 | -0.00398 |
| 4 | – | 9 | paired | -0.08263 | -0.01239 |
| 5 | backward_elimination | 1 | paired | -0.01361 | -0.00122 |
| 5 | best_party | 1 | paired | -0.01361 | -0.00122 |
| 5 | cost_aware | 1 | paired | -0.01361 | -0.00122 |
| 5 | diversity_selection | 1 | paired | -0.01361 | -0.00122 |
| 5 | dynamic_selection | 1 | paired | -0.08489 | -0.00431 |
| 5 | equal_weights | 1 | paired | -0.05225 | -0.00144 |
| 5 | exhaustive_selection | 1 | paired | -0.01361 | -0.00122 |
| 5 | forward_selection | 1 | paired | -0.01361 | -0.00122 |
| 5 | learned_weights | 1 | paired | -0.05475 | -0.00188 |
| 5 | stacking | 1 | paired | +0.00611 | -0.00144 |
| 5 | threshold | 1 | paired | -0.03719 | -0.00111 |
| 5 | top_k | 1 | paired | -0.01361 | -0.00122 |
| 7 | backward_elimination | 6 | paired | -0.00264 | +0.00011 |
| 7 | best_party | 6 | paired | -0.00264 | +0.00011 |
| 7 | cost_aware | 6 | paired | -0.00264 | +0.00011 |
| 7 | diversity_selection | 6 | paired | -0.00264 | +0.00011 |
| 7 | dynamic_selection | 6 | paired | -0.07477 | -0.00321 |
| 7 | equal_weights | 6 | paired | -0.05726 | -0.00265 |
| 7 | exhaustive_selection | 6 | paired | -0.00264 | +0.00011 |
| 7 | forward_selection | 6 | paired | -0.00264 | +0.00011 |
| 7 | learned_weights | 6 | paired | -0.03111 | -0.00011 |
| 7 | stacking | 6 | paired | +0.01851 | +0.00100 |
| 7 | threshold | 6 | paired | -0.00264 | +0.00011 |
| 7 | top_k | 6 | paired | -0.00264 | +0.00011 |
| 8 | – | 6 | paired | -0.07377 | -0.00907 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01238 | -0.00170 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01238 | -0.00170 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01238 | -0.00170 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06675 | -0.00365 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02476 | -0.00085 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01238 | -0.00170 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06911 | -0.00910 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09516 | -0.00575 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00595 | -0.00155 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05777 | -0.00284 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01238 | -0.00170 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01238 | -0.00170 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01238 | -0.00170 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0154 | 0.0589 | – | – | – |
| 2 | – | – | 0.0203 | 0.0612 | – | – | – |
| 3 | – | – | 1.8636 | – | backward_elimination 0.0520, best_party 0.0490, cost_aware 0.0493, diversity_selection 0.0501, dynamic_selection 0.1566, equal_weights 0.1564, exhaustive_selection 0.0503, forward_selection 0.0495, learned_weights 0.1552, stacking 0.1547, threshold 0.1151, top_k 0.0484 | – | – |
| 4 | – | – | 0.0171 | 0.0535 | – | – | – |
| 5 | – | – | 1.8876 | – | backward_elimination 0.0534, best_party 0.0518, cost_aware 0.0525, diversity_selection 0.0521, dynamic_selection 0.1609, equal_weights 0.1599, exhaustive_selection 0.0524, forward_selection 0.0523, learned_weights 0.1602, stacking 0.1579, threshold 0.1053, top_k 0.0698 | – | – |
| 6 | – | – | 1.0006 | 0.0607 | – | – | – |
| 7 | – | – | 1.9155 | – | backward_elimination 0.0587, best_party 0.0621, cost_aware 0.0584, diversity_selection 0.0571, dynamic_selection 0.1672, equal_weights 0.1637, exhaustive_selection 0.0567, forward_selection 0.0577, learned_weights 0.1645, stacking 0.1589, threshold 0.0585, top_k 0.0579 | – | – |
| 8 | – | – | 0.0230 | 0.0594 | – | – | – |
| 9 | – | – | 0.9894 | 0.0597 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
