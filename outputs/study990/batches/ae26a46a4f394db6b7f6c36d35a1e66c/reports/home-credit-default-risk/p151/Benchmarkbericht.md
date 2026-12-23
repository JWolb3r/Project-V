# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51082 | 0.91402 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51082 | 0.91402 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51082 | 0.91402 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51082 | 0.91402 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48013 | 0.91913 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48314 | 0.91922 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51082 | 0.91402 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51082 | 0.91402 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48584 | 0.91909 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49741 | 0.91861 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48314 | 0.91922 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51082 | 0.91402 |
| 2 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50932 | 0.91506 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50932 | 0.91506 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50932 | 0.91506 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50932 | 0.91506 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48096 | 0.91924 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48388 | 0.91908 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50932 | 0.91506 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50932 | 0.91506 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48408 | 0.91908 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49364 | 0.91810 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48388 | 0.91908 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50932 | 0.91506 |
| 4 | home-credit-default-risk | neural_network | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50384 | 0.91558 |
| 5 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 6 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 7 | home-credit-default-risk | neural_network | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50932 | 0.91506 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.00315 | -0.00193 |
| 1 | best_party | 5 | paired | +0.00315 | -0.00193 |
| 1 | cost_aware | 5 | paired | +0.00315 | -0.00193 |
| 1 | diversity_selection | 5 | paired | +0.00315 | -0.00193 |
| 1 | dynamic_selection | 5 | paired | -0.02754 | +0.00317 |
| 1 | equal_weights | 5 | paired | -0.02453 | +0.00327 |
| 1 | exhaustive_selection | 5 | paired | +0.00315 | -0.00193 |
| 1 | forward_selection | 5 | paired | +0.00315 | -0.00193 |
| 1 | learned_weights | 5 | paired | -0.02183 | +0.00314 |
| 1 | stacking | 5 | paired | -0.01026 | +0.00265 |
| 1 | threshold | 5 | paired | -0.02453 | +0.00327 |
| 1 | top_k | 5 | paired | +0.00315 | -0.00193 |
| 3 | backward_elimination | 6 | paired | +0.00327 | -0.00314 |
| 3 | best_party | 6 | paired | +0.00327 | -0.00314 |
| 3 | cost_aware | 6 | paired | +0.00327 | -0.00314 |
| 3 | diversity_selection | 6 | paired | +0.00327 | -0.00314 |
| 3 | dynamic_selection | 6 | paired | -0.02509 | +0.00104 |
| 3 | equal_weights | 6 | paired | -0.02217 | +0.00088 |
| 3 | exhaustive_selection | 6 | paired | +0.00327 | -0.00314 |
| 3 | forward_selection | 6 | paired | +0.00327 | -0.00314 |
| 3 | learned_weights | 6 | paired | -0.02198 | +0.00088 |
| 3 | stacking | 6 | paired | -0.01241 | -0.00010 |
| 3 | threshold | 6 | paired | -0.02217 | +0.00088 |
| 3 | top_k | 6 | paired | +0.00327 | -0.00314 |
| 4 | – | 5 | paired | -0.00383 | -0.00037 |
| 7 | – | 2 | paired | -0.02908 | +0.00184 |
| 8 | – | 6 | paired | +0.00327 | -0.00314 |
| 9 | backward_elimination | 2 | paired | -0.02908 | +0.00184 |
| 9 | best_party | 2 | paired | -0.02908 | +0.00184 |
| 9 | cost_aware | 2 | paired | -0.02908 | +0.00184 |
| 9 | diversity_selection | 2 | paired | -0.02908 | +0.00184 |
| 9 | dynamic_selection | 2 | paired | -0.02908 | +0.00184 |
| 9 | equal_weights | 2 | paired | -0.02908 | +0.00184 |
| 9 | exhaustive_selection | 2 | paired | -0.02908 | +0.00184 |
| 9 | forward_selection | 2 | paired | -0.02908 | +0.00184 |
| 9 | learned_weights | 2 | paired | -0.02908 | +0.00184 |
| 9 | stacking | 2 | paired | -0.02908 | +0.00184 |
| 9 | threshold | 2 | paired | -0.02908 | +0.00184 |
| 9 | top_k | 2 | paired | -0.02908 | +0.00184 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00755 | -0.00108 |
| neural_network | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02526 | +0.00199 |
| neural_network | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01725 | +0.00146 |
| neural_network | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00755 | -0.00108 |
| neural_network | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00755 | -0.00108 |
| neural_network | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00988 | -0.00056 |
| neural_network | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02429 | +0.00195 |
| neural_network | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00755 | -0.00108 |
| neural_network | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00755 | -0.00108 |
| neural_network | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00755 | -0.00108 |
| neural_network | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02526 | +0.00199 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02724 | +0.00202 |
| neural_network | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00755 | -0.00108 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 672.2774 | – | backward_elimination 0.6767, best_party 0.8248, cost_aware 0.8344, diversity_selection 1.2515, dynamic_selection 1.6427, equal_weights 1.3757, exhaustive_selection 0.9640, forward_selection 1.1773, learned_weights 1.7848, stacking 1.4071, threshold 1.2114, top_k 0.5511 | 35209216 | – |
| 2 | – | – | 452.3981 | 0.9358 | – | – | – |
| 3 | – | – | 663.6831 | – | backward_elimination 0.6929, best_party 0.5733, cost_aware 0.9292, diversity_selection 0.8802, dynamic_selection 2.4798, equal_weights 2.1578, exhaustive_selection 0.5179, forward_selection 1.4787, learned_weights 1.0910, stacking 2.7099, threshold 2.6061, top_k 0.8427 | 34533376 | – |
| 4 | – | – | 0.2410 | 1.1655 | – | 7426048 | – |
| 5 | – | – | 528.8939 | 1.7273 | – | – | – |
| 6 | – | – | 577.6912 | 1.5004 | – | – | – |
| 7 | – | – | 0.1016 | 1.0298 | – | 7393280 | – |
| 8 | – | – | 0.1933 | 1.0734 | – | 8290304 | – |
| 9 | – | – | 12.9361 | – | backward_elimination 1.3115, best_party 0.5078, cost_aware 1.2922, diversity_selection 1.2132, dynamic_selection 1.2238, equal_weights 1.7543, exhaustive_selection 0.5870, forward_selection 0.7260, learned_weights 1.5133, stacking 1.7982, threshold 2.2519, top_k 0.5820 | 23691264 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
