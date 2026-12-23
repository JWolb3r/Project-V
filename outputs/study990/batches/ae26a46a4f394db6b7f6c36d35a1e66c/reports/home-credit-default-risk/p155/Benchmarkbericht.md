# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 2 | home-credit-default-risk | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50546 | 0.91452 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50898 | 0.91478 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50898 | 0.91478 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50898 | 0.91478 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50898 | 0.91478 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48233 | 0.91917 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48737 | 0.91901 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50898 | 0.91478 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50898 | 0.91478 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48923 | 0.91885 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49473 | 0.91804 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48737 | 0.91901 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50898 | 0.91478 |
| 4 | home-credit-default-risk | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51457 | 0.91048 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51457 | 0.91048 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51457 | 0.91048 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51457 | 0.91048 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51457 | 0.91048 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48273 | 0.91917 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48428 | 0.91909 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51457 | 0.91048 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51457 | 0.91048 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48388 | 0.91908 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48737 | 0.91851 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48428 | 0.91909 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51457 | 0.91048 |
| 6 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 7 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50683 | 0.91316 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50683 | 0.91316 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50683 | 0.91316 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50683 | 0.91316 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50683 | 0.91316 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50683 | 0.91316 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50683 | 0.91316 |
| 9 | home-credit-default-risk | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50683 | 0.91316 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.00221 | -0.00143 |
| 3 | backward_elimination | 6 | paired | +0.00131 | -0.00117 |
| 3 | best_party | 6 | paired | +0.00131 | -0.00117 |
| 3 | cost_aware | 6 | paired | +0.00131 | -0.00117 |
| 3 | diversity_selection | 6 | paired | +0.00131 | -0.00117 |
| 3 | dynamic_selection | 6 | paired | -0.02534 | +0.00322 |
| 3 | equal_weights | 6 | paired | -0.02030 | +0.00306 |
| 3 | exhaustive_selection | 6 | paired | +0.00131 | -0.00117 |
| 3 | forward_selection | 6 | paired | +0.00131 | -0.00117 |
| 3 | learned_weights | 6 | paired | -0.01844 | +0.00289 |
| 3 | stacking | 6 | paired | -0.01294 | +0.00208 |
| 3 | threshold | 6 | paired | -0.02030 | +0.00306 |
| 3 | top_k | 6 | paired | +0.00131 | -0.00117 |
| 4 | – | 7 | paired | +0.00851 | -0.00772 |
| 5 | backward_elimination | 7 | paired | +0.00851 | -0.00772 |
| 5 | best_party | 7 | paired | +0.00851 | -0.00772 |
| 5 | cost_aware | 7 | paired | +0.00851 | -0.00772 |
| 5 | diversity_selection | 7 | paired | +0.00851 | -0.00772 |
| 5 | dynamic_selection | 7 | paired | -0.02332 | +0.00098 |
| 5 | equal_weights | 7 | paired | -0.02177 | +0.00089 |
| 5 | exhaustive_selection | 7 | paired | +0.00851 | -0.00772 |
| 5 | forward_selection | 7 | paired | +0.00851 | -0.00772 |
| 5 | learned_weights | 7 | paired | -0.02217 | +0.00088 |
| 5 | stacking | 7 | paired | -0.01868 | +0.00031 |
| 5 | threshold | 7 | paired | -0.02177 | +0.00089 |
| 5 | top_k | 7 | paired | +0.00851 | -0.00772 |
| 8 | backward_elimination | 1 | paired | -0.00122 | -0.00428 |
| 8 | best_party | 1 | paired | -0.00122 | -0.00428 |
| 8 | cost_aware | 1 | paired | -0.00122 | -0.00428 |
| 8 | diversity_selection | 1 | paired | -0.00122 | -0.00428 |
| 8 | dynamic_selection | 1 | paired | -0.02908 | +0.00184 |
| 8 | equal_weights | 1 | paired | -0.02908 | +0.00184 |
| 8 | exhaustive_selection | 1 | paired | -0.00122 | -0.00428 |
| 8 | forward_selection | 1 | paired | -0.00122 | -0.00428 |
| 8 | learned_weights | 1 | paired | -0.02908 | +0.00184 |
| 8 | stacking | 1 | paired | -0.02908 | +0.00184 |
| 8 | threshold | 1 | paired | -0.02908 | +0.00184 |
| 8 | top_k | 1 | paired | -0.00122 | -0.00428 |
| 9 | – | 1 | paired | -0.00122 | -0.00428 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00287 | -0.00439 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00170 | -0.00448 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00287 | -0.00439 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02591 | +0.00201 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00287 | -0.00439 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02372 | +0.00193 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02023 | +0.00141 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00287 | -0.00439 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02323 | +0.00187 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00287 | -0.00439 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00287 | -0.00439 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00287 | -0.00439 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02372 | +0.00193 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 561.3343 | 1.4528 | – | – | – |
| 2 | – | – | 0.1862 | 1.4945 | – | 9007104 | – |
| 3 | – | – | 816.0892 | – | backward_elimination 1.1390, best_party 0.8319, cost_aware 0.9132, diversity_selection 0.5814, dynamic_selection 1.6758, equal_weights 1.8733, exhaustive_selection 0.6918, forward_selection 0.8885, learned_weights 1.6682, stacking 1.5539, threshold 1.2799, top_k 0.9206 | 34963456 | – |
| 4 | – | – | 0.1138 | 0.8562 | – | 7680000 | – |
| 5 | – | – | 736.3978 | – | backward_elimination 0.9730, best_party 0.7455, cost_aware 0.6704, diversity_selection 0.6867, dynamic_selection 2.0620, equal_weights 1.3753, exhaustive_selection 0.5644, forward_selection 0.7028, learned_weights 1.4588, stacking 1.9178, threshold 1.3231, top_k 0.7459 | 34390016 | – |
| 6 | – | – | 572.9805 | 1.7442 | – | – | – |
| 7 | – | – | 556.3646 | 2.2847 | – | – | – |
| 8 | – | – | 375.0979 | – | backward_elimination 0.8887, best_party 1.0550, cost_aware 0.8928, diversity_selection 1.3544, dynamic_selection 1.5665, equal_weights 2.7903, exhaustive_selection 0.8388, forward_selection 0.8521, learned_weights 1.7211, stacking 2.3152, threshold 1.9578, top_k 0.7439 | 20656128 | – |
| 9 | – | – | 0.0910 | 1.0177 | – | 7651328 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
