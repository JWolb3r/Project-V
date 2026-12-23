# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47938 | 0.91929 |
| 2 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48522 | 0.91574 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48522 | 0.91574 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48522 | 0.91574 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48522 | 0.91574 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48522 | 0.91574 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48522 | 0.91574 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47890 | 0.91901 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48522 | 0.91574 |
| 4 | home-credit-default-risk | neural_network | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48522 | 0.91574 |
| 6 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 7 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49254 | 0.91813 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49254 | 0.91813 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49254 | 0.91813 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49254 | 0.91813 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49254 | 0.91813 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48555 | 0.91882 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49393 | 0.91792 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49254 | 0.91813 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.02829 | +0.00333 |
| 3 | backward_elimination | 7 | paired | -0.02083 | -0.00246 |
| 3 | best_party | 7 | paired | -0.02083 | -0.00246 |
| 3 | cost_aware | 7 | paired | -0.02083 | -0.00246 |
| 3 | diversity_selection | 7 | paired | -0.02083 | -0.00246 |
| 3 | dynamic_selection | 7 | paired | -0.02708 | +0.00107 |
| 3 | equal_weights | 7 | paired | -0.02708 | +0.00107 |
| 3 | exhaustive_selection | 7 | paired | -0.02083 | -0.00246 |
| 3 | forward_selection | 7 | paired | -0.02083 | -0.00246 |
| 3 | learned_weights | 7 | paired | -0.02708 | +0.00107 |
| 3 | stacking | 7 | paired | -0.02715 | +0.00081 |
| 3 | threshold | 7 | paired | -0.02708 | +0.00107 |
| 3 | top_k | 7 | paired | -0.02083 | -0.00246 |
| 4 | – | 2 | paired | -0.02908 | +0.00184 |
| 5 | – | 7 | paired | -0.02083 | -0.00246 |
| 8 | backward_elimination | 2 | paired | -0.02908 | +0.00184 |
| 8 | best_party | 2 | paired | -0.01552 | +0.00070 |
| 8 | cost_aware | 2 | paired | -0.01552 | +0.00070 |
| 8 | diversity_selection | 2 | paired | -0.01552 | +0.00070 |
| 8 | dynamic_selection | 2 | paired | -0.02908 | +0.00184 |
| 8 | equal_weights | 2 | paired | -0.02908 | +0.00184 |
| 8 | exhaustive_selection | 2 | paired | -0.01552 | +0.00070 |
| 8 | forward_selection | 2 | paired | -0.01552 | +0.00070 |
| 8 | learned_weights | 2 | paired | -0.02250 | +0.00138 |
| 8 | stacking | 2 | paired | -0.01412 | +0.00049 |
| 8 | threshold | 2 | paired | -0.02908 | +0.00184 |
| 8 | top_k | 2 | paired | -0.01552 | +0.00070 |
| 9 | backward_elimination | 6 | paired | -0.02870 | +0.00332 |
| 9 | best_party | 6 | paired | -0.02870 | +0.00332 |
| 9 | cost_aware | 6 | paired | -0.02870 | +0.00332 |
| 9 | diversity_selection | 6 | paired | -0.02870 | +0.00332 |
| 9 | dynamic_selection | 6 | paired | -0.02870 | +0.00332 |
| 9 | equal_weights | 6 | paired | -0.02870 | +0.00332 |
| 9 | exhaustive_selection | 6 | paired | -0.02870 | +0.00332 |
| 9 | forward_selection | 6 | paired | -0.02870 | +0.00332 |
| 9 | learned_weights | 6 | paired | -0.02870 | +0.00332 |
| 9 | stacking | 6 | paired | -0.02850 | +0.00333 |
| 9 | threshold | 6 | paired | -0.02870 | +0.00332 |
| 9 | top_k | 6 | paired | -0.02870 | +0.00332 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02607 | +0.00091 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02168 | +0.00052 |
| neural_network | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02168 | +0.00052 |
| neural_network | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02326 | +0.00154 |
| neural_network | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02609 | +0.00192 |
| neural_network | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02168 | +0.00052 |
| neural_network | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02168 | +0.00052 |
| neural_network | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02168 | +0.00052 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02168 | +0.00052 |
| neural_network | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02620 | +0.00090 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1345 | 0.9434 | – | 6443008 | – |
| 2 | – | – | 527.9208 | 1.5901 | – | – | – |
| 3 | – | – | 356.5496 | – | backward_elimination 0.5005, best_party 0.4888, cost_aware 0.7091, diversity_selection 0.4923, dynamic_selection 1.5755, equal_weights 1.4521, exhaustive_selection 0.5072, forward_selection 0.4779, learned_weights 1.5229, stacking 1.4306, threshold 1.6466, top_k 0.5006 | 35143680 | – |
| 4 | – | – | 0.2481 | 0.8663 | – | 8269824 | – |
| 5 | – | – | 0.1340 | 0.9221 | – | 6316032 | – |
| 6 | – | – | 546.4280 | 2.0560 | – | – | – |
| 7 | – | – | 559.0715 | 1.4635 | – | – | – |
| 8 | – | – | 363.6117 | – | backward_elimination 0.6695, best_party 0.6648, cost_aware 0.6237, diversity_selection 0.4795, dynamic_selection 1.8176, equal_weights 1.4335, exhaustive_selection 0.5005, forward_selection 0.6707, learned_weights 1.6409, stacking 1.7254, threshold 1.9128, top_k 0.5560 | 20484096 | – |
| 9 | – | – | 282.4747 | – | backward_elimination 0.5667, best_party 0.5750, cost_aware 0.4924, diversity_selection 1.9525, dynamic_selection 3.0900, equal_weights 1.8802, exhaustive_selection 0.4430, forward_selection 0.6076, learned_weights 2.1069, stacking 2.4371, threshold 1.8335, top_k 0.5922 | 34856960 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
