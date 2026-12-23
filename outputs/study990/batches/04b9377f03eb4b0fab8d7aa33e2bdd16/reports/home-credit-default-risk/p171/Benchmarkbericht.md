# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48405 | 0.91843 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48405 | 0.91843 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48405 | 0.91843 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48405 | 0.91843 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48405 | 0.91843 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49776 | 0.91895 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48405 | 0.91843 |
| 2 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 3 | home-credit-default-risk | neural_network | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 5 | home-credit-default-risk | neural_network | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47957 | 0.91926 |
| 6 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49138 | 0.91851 |
| 6 | home-credit-default-risk | neural_network | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49138 | 0.91851 |
| 6 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49138 | 0.91851 |
| 6 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49138 | 0.91851 |
| 6 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49138 | 0.91851 |
| 6 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49138 | 0.91851 |
| 6 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47957 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49979 | 0.91859 |
| 6 | home-credit-default-risk | neural_network | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49138 | 0.91851 |
| 7 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 8 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49302 | 0.91755 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49302 | 0.91755 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49302 | 0.91755 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49302 | 0.91755 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49302 | 0.91755 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49302 | 0.91755 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49610 | 0.91781 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49302 | 0.91755 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.02870 | +0.00332 |
| 1 | best_party | 7 | paired | -0.02362 | +0.00247 |
| 1 | cost_aware | 7 | paired | -0.02362 | +0.00247 |
| 1 | diversity_selection | 7 | paired | -0.02362 | +0.00247 |
| 1 | dynamic_selection | 7 | paired | -0.02870 | +0.00332 |
| 1 | equal_weights | 7 | paired | -0.02870 | +0.00332 |
| 1 | exhaustive_selection | 7 | paired | -0.02362 | +0.00247 |
| 1 | forward_selection | 7 | paired | -0.02362 | +0.00247 |
| 1 | learned_weights | 7 | paired | -0.02870 | +0.00332 |
| 1 | stacking | 7 | paired | -0.00991 | +0.00299 |
| 1 | threshold | 7 | paired | -0.02870 | +0.00332 |
| 1 | top_k | 7 | paired | -0.02362 | +0.00247 |
| 3 | – | 7 | paired | -0.02870 | +0.00332 |
| 4 | – | 2 | paired | -0.02888 | +0.00185 |
| 5 | – | 8 | paired | -0.02649 | +0.00106 |
| 6 | backward_elimination | 8 | paired | -0.01467 | +0.00031 |
| 6 | best_party | 8 | paired | -0.01467 | +0.00031 |
| 6 | cost_aware | 8 | paired | -0.01467 | +0.00031 |
| 6 | diversity_selection | 8 | paired | -0.01467 | +0.00031 |
| 6 | dynamic_selection | 8 | paired | -0.02708 | +0.00107 |
| 6 | equal_weights | 8 | paired | -0.02708 | +0.00107 |
| 6 | exhaustive_selection | 8 | paired | -0.01467 | +0.00031 |
| 6 | forward_selection | 8 | paired | -0.01467 | +0.00031 |
| 6 | learned_weights | 8 | paired | -0.02648 | +0.00107 |
| 6 | stacking | 8 | paired | -0.00626 | +0.00039 |
| 6 | threshold | 8 | paired | -0.02708 | +0.00107 |
| 6 | top_k | 8 | paired | -0.01467 | +0.00031 |
| 9 | backward_elimination | 2 | paired | -0.01503 | +0.00011 |
| 9 | best_party | 2 | paired | -0.01503 | +0.00011 |
| 9 | cost_aware | 2 | paired | -0.01503 | +0.00011 |
| 9 | diversity_selection | 2 | paired | -0.01503 | +0.00011 |
| 9 | dynamic_selection | 2 | paired | -0.02908 | +0.00184 |
| 9 | equal_weights | 2 | paired | -0.02908 | +0.00184 |
| 9 | exhaustive_selection | 2 | paired | -0.01503 | +0.00011 |
| 9 | forward_selection | 2 | paired | -0.01503 | +0.00011 |
| 9 | learned_weights | 2 | paired | -0.02908 | +0.00184 |
| 9 | stacking | 2 | paired | -0.01195 | +0.00037 |
| 9 | threshold | 2 | paired | -0.02908 | +0.00184 |
| 9 | top_k | 2 | paired | -0.01503 | +0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02802 | +0.00208 |
| neural_network | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00938 | +0.00125 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01947 | +0.00125 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01777 | +0.00096 |
| neural_network | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02809 | +0.00208 |
| neural_network | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01777 | +0.00096 |
| neural_network | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01777 | +0.00096 |
| neural_network | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01777 | +0.00096 |
| neural_network | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01777 | +0.00096 |
| neural_network | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01777 | +0.00096 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1182.6981 | – | backward_elimination 0.4271, best_party 0.4530, cost_aware 0.8473, diversity_selection 0.9789, dynamic_selection 4.0531, equal_weights 3.5072, exhaustive_selection 1.0377, forward_selection 0.9726, learned_weights 3.7940, stacking 4.1668, threshold 4.2496, top_k 0.6603 | 34648064 | – |
| 2 | – | – | 555.1710 | 1.0963 | – | – | – |
| 3 | – | – | 0.1008 | 0.7114 | – | 7618560 | – |
| 4 | – | – | 0.1146 | 0.9085 | – | 7921664 | – |
| 5 | – | – | 0.1280 | 0.6812 | – | 7749632 | – |
| 6 | – | – | 1401.2690 | – | backward_elimination 0.7153, best_party 0.5402, cost_aware 0.4248, diversity_selection 0.4547, dynamic_selection 3.7042, equal_weights 2.1791, exhaustive_selection 0.5073, forward_selection 0.6574, learned_weights 2.7359, stacking 3.0769, threshold 3.3542, top_k 0.3366 | 34103296 | – |
| 7 | – | – | 530.4405 | 1.8623 | – | – | – |
| 8 | – | – | 516.6718 | 1.1133 | – | – | – |
| 9 | – | – | 1451.3937 | – | backward_elimination 0.5428, best_party 0.6273, cost_aware 0.3511, diversity_selection 0.6935, dynamic_selection 2.8302, equal_weights 3.0160, exhaustive_selection 0.6373, forward_selection 0.6216, learned_weights 2.3144, stacking 3.6479, threshold 3.1231, top_k 0.7024 | 24330240 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
