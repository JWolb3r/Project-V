# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 2 | home-credit-default-risk | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48155 | 0.91665 |
| 3 | home-credit-default-risk | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49393 | 0.91394 |
| 4 | home-credit-default-risk | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47908 | 0.91895 |
| 5 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50147 | 0.91314 |
| 5 | home-credit-default-risk | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50147 | 0.91314 |
| 5 | home-credit-default-risk | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50147 | 0.91314 |
| 5 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50147 | 0.91314 |
| 5 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50147 | 0.91314 |
| 5 | home-credit-default-risk | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50147 | 0.91314 |
| 5 | home-credit-default-risk | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50147 | 0.91314 |
| 6 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49393 | 0.91394 |
| 6 | home-credit-default-risk | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49393 | 0.91394 |
| 6 | home-credit-default-risk | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49393 | 0.91394 |
| 6 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49393 | 0.91394 |
| 6 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49393 | 0.91394 |
| 6 | home-credit-default-risk | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49393 | 0.91394 |
| 6 | home-credit-default-risk | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49393 | 0.91394 |
| 7 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 8 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |
| 9 | home-credit-default-risk | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49461 | 0.91204 |
| 9 | home-credit-default-risk | knn | 123 | party_local / best_party (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49631 | 0.91236 |
| 9 | home-credit-default-risk | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49631 | 0.91236 |
| 9 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49631 | 0.91236 |
| 9 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49631 | 0.91236 |
| 9 | home-credit-default-risk | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49631 | 0.91236 |
| 9 | home-credit-default-risk | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49631 | 0.91236 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.01788 | +0.00320 |
| 3 | – | 1 | paired | -0.00434 | +0.00073 |
| 4 | – | 7 | paired | -0.02182 | +0.00561 |
| 5 | backward_elimination | 8 | paired | +0.00205 | -0.00031 |
| 5 | best_party | 8 | paired | +0.00205 | -0.00031 |
| 5 | cost_aware | 8 | paired | +0.00205 | -0.00031 |
| 5 | diversity_selection | 8 | paired | +0.00205 | -0.00031 |
| 5 | dynamic_selection | 8 | paired | -0.02045 | +0.00582 |
| 5 | equal_weights | 8 | paired | -0.02045 | +0.00582 |
| 5 | exhaustive_selection | 8 | paired | +0.00205 | -0.00031 |
| 5 | forward_selection | 8 | paired | +0.00205 | -0.00031 |
| 5 | learned_weights | 8 | paired | -0.02045 | +0.00582 |
| 5 | stacking | 8 | paired | -0.02045 | +0.00582 |
| 5 | threshold | 8 | paired | -0.02045 | +0.00582 |
| 5 | top_k | 8 | paired | +0.00205 | -0.00031 |
| 6 | backward_elimination | 1 | paired | -0.00434 | +0.00073 |
| 6 | best_party | 1 | paired | -0.00434 | +0.00073 |
| 6 | cost_aware | 1 | paired | -0.00434 | +0.00073 |
| 6 | diversity_selection | 1 | paired | -0.00434 | +0.00073 |
| 6 | dynamic_selection | 1 | paired | -0.01930 | +0.00606 |
| 6 | equal_weights | 1 | paired | -0.01930 | +0.00606 |
| 6 | exhaustive_selection | 1 | paired | -0.00434 | +0.00073 |
| 6 | forward_selection | 1 | paired | -0.00434 | +0.00073 |
| 6 | learned_weights | 1 | paired | -0.01930 | +0.00606 |
| 6 | stacking | 1 | paired | -0.01930 | +0.00606 |
| 6 | threshold | 1 | paired | -0.01930 | +0.00606 |
| 6 | top_k | 1 | paired | -0.00434 | +0.00073 |
| 9 | backward_elimination | 7 | paired | -0.00629 | -0.00130 |
| 9 | best_party | 7 | paired | -0.00459 | -0.00098 |
| 9 | cost_aware | 7 | paired | -0.00459 | -0.00098 |
| 9 | diversity_selection | 7 | paired | -0.00459 | -0.00098 |
| 9 | dynamic_selection | 7 | paired | -0.02193 | +0.00593 |
| 9 | equal_weights | 7 | paired | -0.02193 | +0.00593 |
| 9 | exhaustive_selection | 7 | paired | -0.00459 | -0.00098 |
| 9 | forward_selection | 7 | paired | -0.00459 | -0.00098 |
| 9 | learned_weights | 7 | paired | -0.02193 | +0.00593 |
| 9 | stacking | 7 | paired | -0.02193 | +0.00593 |
| 9 | threshold | 7 | paired | -0.02193 | +0.00593 |
| 9 | top_k | 7 | paired | -0.00459 | -0.00098 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00229 | -0.00018 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00229 | -0.00018 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00229 | -0.00018 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00229 | -0.00018 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00286 | -0.00029 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00229 | -0.00018 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00229 | -0.00018 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01468 | +0.00318 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.6086 | 331.4290 | – | – | – |
| 2 | – | – | 0.2816 | 104.7709 | – | 7938048 | – |
| 3 | – | – | 0.3268 | 119.1053 | – | 8708096 | – |
| 4 | – | – | 0.4434 | 108.7168 | – | 7417856 | – |
| 5 | – | – | 6.8631 | – | backward_elimination 103.7885, best_party 109.0310, cost_aware 104.7690, diversity_selection 103.8317, dynamic_selection 511.6483, equal_weights 528.2659, exhaustive_selection 107.9016, forward_selection 101.0376, learned_weights 541.6760, stacking 481.6319, threshold 545.5979, top_k 113.0508 | 22376448 | – |
| 6 | – | – | 6.0121 | – | backward_elimination 104.3782, best_party 101.1300, cost_aware 100.5212, diversity_selection 104.1331, dynamic_selection 519.4936, equal_weights 509.0668, exhaustive_selection 103.3361, forward_selection 103.4221, learned_weights 503.0692, stacking 435.0018, threshold 389.5763, top_k 110.8703 | 35094528 | – |
| 7 | – | – | 7.5199 | 343.6731 | – | – | – |
| 8 | – | – | 8.1246 | 327.4554 | – | – | – |
| 9 | – | – | 6.5960 | – | backward_elimination 104.5841, best_party 100.9136, cost_aware 108.4453, diversity_selection 102.8937, dynamic_selection 488.8466, equal_weights 502.2463, exhaustive_selection 113.2956, forward_selection 112.5623, learned_weights 456.1111, stacking 544.6527, threshold 526.0936, top_k 100.4220 | 20889600 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
