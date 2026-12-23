# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93549 | 0.93860 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | central | identity / 1 | 0.38710 | 0.63158 |
| 4 | breast-cancer-wisconsin | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | central | identity / 1 | 0.98115 | 0.98246 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95353 | 0.95614 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93549 | 0.93860 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93549 | 0.93860 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95311 | 0.95614 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95392 | 0.95614 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94493 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95353 | 0.95614 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94448 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96299 | 0.96491 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94493 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95353 | 0.95614 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | +0.53673 | +0.29825 |
| 2 | – | 7 | paired | -0.03637 | -0.03509 |
| 4 | – | 6 | paired | +0.00000 | +0.00000 |
| 5 | backward_elimination | 3 | paired | +0.53751 | +0.29825 |
| 5 | best_party | 3 | paired | +0.53673 | +0.29825 |
| 5 | cost_aware | 3 | paired | +0.53673 | +0.29825 |
| 5 | diversity_selection | 3 | paired | +0.53751 | +0.29825 |
| 5 | dynamic_selection | 3 | paired | +0.54660 | +0.30702 |
| 5 | equal_weights | 3 | paired | +0.53751 | +0.29825 |
| 5 | exhaustive_selection | 3 | paired | +0.53751 | +0.29825 |
| 5 | forward_selection | 3 | paired | +0.53673 | +0.29825 |
| 5 | learned_weights | 3 | paired | +0.53673 | +0.29825 |
| 5 | stacking | 3 | paired | +0.54660 | +0.30702 |
| 5 | threshold | 3 | paired | +0.53751 | +0.29825 |
| 5 | top_k | 3 | paired | +0.53673 | +0.29825 |
| 8 | backward_elimination | 7 | paired | -0.01833 | -0.01754 |
| 8 | best_party | 7 | paired | -0.03637 | -0.03509 |
| 8 | cost_aware | 7 | paired | -0.03637 | -0.03509 |
| 8 | diversity_selection | 7 | paired | -0.01876 | -0.01754 |
| 8 | dynamic_selection | 7 | paired | -0.01794 | -0.01754 |
| 8 | equal_weights | 7 | paired | -0.02694 | -0.02632 |
| 8 | exhaustive_selection | 7 | paired | -0.01833 | -0.01754 |
| 8 | forward_selection | 7 | paired | -0.00956 | -0.00877 |
| 8 | learned_weights | 7 | paired | -0.02738 | -0.02632 |
| 8 | stacking | 7 | paired | -0.00888 | -0.00877 |
| 8 | threshold | 7 | paired | -0.02694 | -0.02632 |
| 8 | top_k | 7 | paired | -0.01833 | -0.01754 |
| 9 | backward_elimination | 6 | paired | -0.01924 | -0.01754 |
| 9 | best_party | 6 | paired | +0.00000 | +0.00000 |
| 9 | cost_aware | 6 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 6 | paired | -0.00957 | -0.00877 |
| 9 | dynamic_selection | 6 | paired | -0.02957 | -0.02632 |
| 9 | equal_weights | 6 | paired | -0.01924 | -0.01754 |
| 9 | exhaustive_selection | 6 | paired | +0.00000 | +0.00000 |
| 9 | forward_selection | 6 | paired | +0.00000 | +0.00000 |
| 9 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 6 | paired | -0.00957 | -0.00877 |
| 9 | threshold | 6 | paired | -0.01924 | -0.01754 |
| 9 | top_k | 6 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.17280 | +0.09357 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16679 | +0.08772 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16978 | +0.09064 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16679 | +0.08772 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16636 | +0.08772 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16665 | +0.08772 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16973 | +0.09064 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.17306 | +0.09357 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.17572 | +0.09649 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16679 | +0.08772 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16378 | +0.08480 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16378 | +0.08480 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.17605 | +0.09649 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0109 | 0.0030 | – | 16384 | – |
| 2 | – | – | 0.0127 | 0.0044 | – | 20480 | – |
| 3 | – | – | 0.0077 | 0.0033 | – | – | – |
| 4 | – | – | 0.0107 | 0.0028 | – | 24576 | – |
| 5 | – | – | 0.6765 | – | backward_elimination 0.0143, best_party 0.0043, cost_aware 0.0043, diversity_selection 0.0180, dynamic_selection 0.0163, equal_weights 0.0194, exhaustive_selection 0.0124, forward_selection 0.0046, learned_weights 0.0164, stacking 0.0155, threshold 0.0163, top_k 0.0031 | 20480 | – |
| 6 | – | – | 0.0238 | 0.0022 | – | – | – |
| 7 | – | – | 0.0182 | 0.0023 | – | – | – |
| 8 | – | – | 0.8547 | – | backward_elimination 0.0163, best_party 0.0029, cost_aware 0.0027, diversity_selection 0.0135, dynamic_selection 0.0100, equal_weights 0.0157, exhaustive_selection 0.0124, forward_selection 0.0071, learned_weights 0.0140, stacking 0.0205, threshold 0.0150, top_k 0.0088 | 20480 | – |
| 9 | – | – | 0.4274 | – | backward_elimination 0.0161, best_party 0.0087, cost_aware 0.0047, diversity_selection 0.0109, dynamic_selection 0.0160, equal_weights 0.0160, exhaustive_selection 0.0050, forward_selection 0.0057, learned_weights 0.0192, stacking 0.0174, threshold 0.0181, top_k 0.0062 | 491520 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
