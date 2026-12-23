# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48830 | 0.91893 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48830 | 0.91893 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48830 | 0.91893 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48830 | 0.91893 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47895 | 0.91919 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48830 | 0.91893 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48830 | 0.91893 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48330 | 0.91911 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49074 | 0.91880 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47895 | 0.91919 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48830 | 0.91893 |
| 2 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 3 | home-credit-default-risk | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49543 | 0.91756 |
| 4 | home-credit-default-risk | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49691 | 0.91254 |
| 5 | home-credit-default-risk | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48830 | 0.91893 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49543 | 0.91756 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49543 | 0.91756 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49543 | 0.91756 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49543 | 0.91756 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47917 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49543 | 0.91756 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49543 | 0.91756 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47917 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49256 | 0.91904 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47917 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49543 | 0.91756 |
| 7 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 8 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50724 | 0.91469 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50724 | 0.91469 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50724 | 0.91469 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50724 | 0.91469 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48078 | 0.91930 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48255 | 0.91922 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50724 | 0.91469 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50724 | 0.91469 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49110 | 0.91740 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49711 | 0.91652 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48255 | 0.91922 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50724 | 0.91469 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.01975 | +0.00150 |
| 1 | best_party | 2 | paired | -0.01975 | +0.00150 |
| 1 | cost_aware | 2 | paired | -0.01975 | +0.00150 |
| 1 | diversity_selection | 2 | paired | -0.01975 | +0.00150 |
| 1 | dynamic_selection | 2 | paired | -0.02908 | +0.00184 |
| 1 | equal_weights | 2 | paired | -0.02910 | +0.00176 |
| 1 | exhaustive_selection | 2 | paired | -0.01975 | +0.00150 |
| 1 | forward_selection | 2 | paired | -0.01975 | +0.00150 |
| 1 | learned_weights | 2 | paired | -0.02475 | +0.00167 |
| 1 | stacking | 2 | paired | -0.01731 | +0.00137 |
| 1 | threshold | 2 | paired | -0.02910 | +0.00176 |
| 1 | top_k | 2 | paired | -0.01975 | +0.00150 |
| 3 | – | 7 | paired | -0.01224 | +0.00161 |
| 4 | – | 8 | paired | -0.00914 | -0.00566 |
| 5 | – | 2 | paired | -0.01975 | +0.00150 |
| 6 | backward_elimination | 7 | paired | -0.01224 | +0.00161 |
| 6 | best_party | 7 | paired | -0.01224 | +0.00161 |
| 6 | cost_aware | 7 | paired | -0.01224 | +0.00161 |
| 6 | diversity_selection | 7 | paired | -0.01224 | +0.00161 |
| 6 | dynamic_selection | 7 | paired | -0.02870 | +0.00330 |
| 6 | equal_weights | 7 | paired | -0.02850 | +0.00332 |
| 6 | exhaustive_selection | 7 | paired | -0.01224 | +0.00161 |
| 6 | forward_selection | 7 | paired | -0.01224 | +0.00161 |
| 6 | learned_weights | 7 | paired | -0.02850 | +0.00332 |
| 6 | stacking | 7 | paired | -0.01511 | +0.00309 |
| 6 | threshold | 7 | paired | -0.02850 | +0.00332 |
| 6 | top_k | 7 | paired | -0.01224 | +0.00161 |
| 9 | backward_elimination | 8 | paired | +0.00119 | -0.00351 |
| 9 | best_party | 8 | paired | +0.00119 | -0.00351 |
| 9 | cost_aware | 8 | paired | +0.00119 | -0.00351 |
| 9 | diversity_selection | 8 | paired | +0.00119 | -0.00351 |
| 9 | dynamic_selection | 8 | paired | -0.02527 | +0.00111 |
| 9 | equal_weights | 8 | paired | -0.02351 | +0.00102 |
| 9 | exhaustive_selection | 8 | paired | +0.00119 | -0.00351 |
| 9 | forward_selection | 8 | paired | +0.00119 | -0.00351 |
| 9 | learned_weights | 8 | paired | -0.01495 | -0.00080 |
| 9 | stacking | 8 | paired | -0.00894 | -0.00167 |
| 9 | threshold | 8 | paired | -0.02351 | +0.00102 |
| 9 | top_k | 8 | paired | +0.00119 | -0.00351 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01026 | -0.00014 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01026 | -0.00014 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02704 | +0.00203 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02769 | +0.00208 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01026 | -0.00014 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02273 | +0.00140 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01026 | -0.00014 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01371 | -0.00085 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02704 | +0.00203 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01026 | -0.00014 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01379 | +0.00093 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01026 | -0.00014 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01026 | -0.00014 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 422.7693 | – | backward_elimination 1.3953, best_party 0.8456, cost_aware 1.2796, diversity_selection 1.4468, dynamic_selection 1.6546, equal_weights 1.2067, exhaustive_selection 0.7129, forward_selection 0.8719, learned_weights 1.3733, stacking 2.4951, threshold 2.1982, top_k 0.8610 | 24354816 | – |
| 2 | – | – | 474.5910 | 1.7225 | – | – | – |
| 3 | – | – | 0.2323 | 1.3283 | – | 7462912 | – |
| 4 | – | – | 0.1007 | 0.9556 | – | 7618560 | – |
| 5 | – | – | 0.1196 | 1.0749 | – | 7815168 | – |
| 6 | – | – | 775.8792 | – | backward_elimination 1.1839, best_party 1.4734, cost_aware 0.7191, diversity_selection 0.7669, dynamic_selection 1.5521, equal_weights 1.4105, exhaustive_selection 0.8066, forward_selection 1.0397, learned_weights 1.6937, stacking 2.1874, threshold 1.6900, top_k 1.1473 | 35176448 | – |
| 7 | – | – | 448.4024 | 1.3016 | – | – | – |
| 8 | – | – | 515.4111 | 1.0966 | – | – | – |
| 9 | – | – | 748.6895 | – | backward_elimination 0.6988, best_party 0.7623, cost_aware 0.7338, diversity_selection 0.4936, dynamic_selection 2.0868, equal_weights 1.7543, exhaustive_selection 0.8988, forward_selection 0.6668, learned_weights 1.8594, stacking 1.9253, threshold 1.1881, top_k 0.7928 | 34656256 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
