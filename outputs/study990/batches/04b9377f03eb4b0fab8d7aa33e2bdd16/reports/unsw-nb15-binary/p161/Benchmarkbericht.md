# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87768 | 0.88631 |
| 1 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87642 | 0.88482 |
| 1 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87642 | 0.88482 |
| 1 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87768 | 0.88631 |
| 1 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88269 | 0.89130 |
| 1 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88092 | 0.89022 |
| 1 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87768 | 0.88631 |
| 1 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87768 | 0.88631 |
| 1 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87684 | 0.88524 |
| 1 | unsw-nb15-binary | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87806 | 0.88643 |
| 1 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88092 | 0.89022 |
| 1 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87642 | 0.88482 |
| 2 | unsw-nb15-binary | neural_network | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.40500 | 0.68063 |
| 3 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 4 | unsw-nb15-binary | neural_network | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88402 | 0.89402 |
| 5 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87934 | 0.88866 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87934 | 0.88866 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87934 | 0.88866 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88487 | 0.89447 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88660 | 0.89702 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88873 | 0.89949 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87934 | 0.88866 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87934 | 0.88866 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87985 | 0.88918 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88641 | 0.89595 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88739 | 0.89754 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87934 | 0.88866 |
| 7 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89050 | 0.90082 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88402 | 0.89402 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88402 | 0.89402 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89050 | 0.90082 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88818 | 0.89839 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89759 | 0.90817 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89050 | 0.90082 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89050 | 0.90082 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88402 | 0.89402 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88509 | 0.89514 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88402 | 0.89402 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89050 | 0.90082 |
| 9 | unsw-nb15-binary | neural_network | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83747 | 0.85167 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.00074 | +0.00082 |
| 1 | best_party | 5 | paired | -0.00052 | -0.00067 |
| 1 | cost_aware | 5 | paired | -0.00052 | -0.00067 |
| 1 | diversity_selection | 5 | paired | +0.00074 | +0.00082 |
| 1 | dynamic_selection | 5 | paired | +0.00575 | +0.00581 |
| 1 | equal_weights | 5 | paired | +0.00398 | +0.00473 |
| 1 | exhaustive_selection | 5 | paired | +0.00074 | +0.00082 |
| 1 | forward_selection | 5 | paired | +0.00074 | +0.00082 |
| 1 | learned_weights | 5 | paired | -0.00010 | -0.00026 |
| 1 | stacking | 5 | paired | +0.00112 | +0.00094 |
| 1 | threshold | 5 | paired | +0.00398 | +0.00473 |
| 1 | top_k | 5 | paired | -0.00052 | -0.00067 |
| 2 | – | 7 | paired | -0.46803 | -0.20082 |
| 4 | – | 3 | paired | +0.00460 | +0.00602 |
| 6 | backward_elimination | 7 | paired | +0.00630 | +0.00721 |
| 6 | best_party | 7 | paired | +0.00630 | +0.00721 |
| 6 | cost_aware | 7 | paired | +0.00630 | +0.00721 |
| 6 | diversity_selection | 7 | paired | +0.01184 | +0.01303 |
| 6 | dynamic_selection | 7 | paired | +0.01357 | +0.01557 |
| 6 | equal_weights | 7 | paired | +0.01569 | +0.01804 |
| 6 | exhaustive_selection | 7 | paired | +0.00630 | +0.00721 |
| 6 | forward_selection | 7 | paired | +0.00630 | +0.00721 |
| 6 | learned_weights | 7 | paired | +0.00682 | +0.00773 |
| 6 | stacking | 7 | paired | +0.01337 | +0.01450 |
| 6 | threshold | 7 | paired | +0.01435 | +0.01609 |
| 6 | top_k | 7 | paired | +0.00630 | +0.00721 |
| 8 | backward_elimination | 3 | paired | +0.01109 | +0.01282 |
| 8 | best_party | 3 | paired | +0.00460 | +0.00602 |
| 8 | cost_aware | 3 | paired | +0.00460 | +0.00602 |
| 8 | diversity_selection | 3 | paired | +0.01109 | +0.01282 |
| 8 | dynamic_selection | 3 | paired | +0.00877 | +0.01039 |
| 8 | equal_weights | 3 | paired | +0.01817 | +0.02017 |
| 8 | exhaustive_selection | 3 | paired | +0.01109 | +0.01282 |
| 8 | forward_selection | 3 | paired | +0.01109 | +0.01282 |
| 8 | learned_weights | 3 | paired | +0.00460 | +0.00602 |
| 8 | stacking | 3 | paired | +0.00567 | +0.00713 |
| 8 | threshold | 3 | paired | +0.00460 | +0.00602 |
| 8 | top_k | 3 | paired | +0.01109 | +0.01282 |
| 9 | – | 5 | paired | -0.03947 | -0.03382 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00672 | +0.00753 |
| neural_network | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00346 | +0.00419 |
| neural_network | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00789 | +0.00889 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00604 | +0.00695 |
| neural_network | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00765 | +0.00895 |
| neural_network | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00378 | +0.00450 |
| neural_network | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01262 | +0.01431 |
| neural_network | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00562 | +0.00645 |
| neural_network | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00604 | +0.00695 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00936 | +0.01059 |
| neural_network | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00604 | +0.00695 |
| neural_network | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.16763 | -0.07621 |
| neural_network | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00346 | +0.00419 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 380.5071 | – | backward_elimination 2.2722, best_party 1.2193, cost_aware 1.3052, diversity_selection 3.1038, dynamic_selection 4.2154, equal_weights 6.5533, exhaustive_selection 3.4715, forward_selection 3.3519, learned_weights 4.1069, stacking 4.1832, threshold 6.7207, top_k 1.7112 | 24072192 | – |
| 2 | – | – | 0.0292 | 1.6190 | – | 2805760 | – |
| 3 | – | – | 167.4253 | 1.7412 | – | – | – |
| 4 | – | – | 0.0996 | 1.9246 | – | 3465216 | – |
| 5 | – | – | 163.4667 | 1.6974 | – | – | – |
| 6 | – | – | 244.1125 | – | backward_elimination 1.0571, best_party 1.5232, cost_aware 1.3131, diversity_selection 3.0938, dynamic_selection 5.1997, equal_weights 3.9223, exhaustive_selection 1.4688, forward_selection 1.1732, learned_weights 5.5914, stacking 4.2144, threshold 4.0494, top_k 1.5675 | 25718784 | – |
| 7 | – | – | 151.8682 | 2.0651 | – | – | – |
| 8 | – | – | 120.7372 | – | backward_elimination 2.7839, best_party 1.9319, cost_aware 2.3806, diversity_selection 2.2606, dynamic_selection 5.1389, equal_weights 4.1333, exhaustive_selection 3.5063, forward_selection 4.8165, learned_weights 5.1871, stacking 3.9644, threshold 2.3022, top_k 3.3358 | 25133056 | – |
| 9 | – | – | 0.0347 | 2.5316 | – | 2727936 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
