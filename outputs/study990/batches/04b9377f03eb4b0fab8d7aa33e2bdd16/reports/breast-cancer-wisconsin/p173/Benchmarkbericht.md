# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / diversity_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92105 | 0.92982 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92105 | 0.92982 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92105 | 0.92982 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92105 | 0.92982 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | central | identity / 1 | 0.38710 | 0.63158 |
| 3 | breast-cancer-wisconsin | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.85932 | 0.86842 |
| 4 | breast-cancer-wisconsin | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.81371 | 0.83333 |
| 5 | breast-cancer-wisconsin | neural_network | 42 | central | identity / 1 | 0.98115 | 0.98246 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.77725 | 0.79825 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90372 | 0.91228 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92297 | 0.92982 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92297 | 0.92982 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92297 | 0.92982 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90372 | 0.91228 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95311 | 0.95614 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92297 | 0.92982 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92297 | 0.92982 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.02902 | -0.02632 |
| 1 | best_party | 5 | paired | -0.00987 | -0.00877 |
| 1 | cost_aware | 5 | paired | -0.00987 | -0.00877 |
| 1 | diversity_selection | 5 | paired | -0.06010 | -0.05263 |
| 1 | dynamic_selection | 5 | paired | -0.02957 | -0.02632 |
| 1 | equal_weights | 5 | paired | -0.00987 | -0.00877 |
| 1 | exhaustive_selection | 5 | paired | -0.06010 | -0.05263 |
| 1 | forward_selection | 5 | paired | -0.06010 | -0.05263 |
| 1 | learned_weights | 5 | paired | -0.00987 | -0.00877 |
| 1 | stacking | 5 | paired | -0.01966 | -0.01754 |
| 1 | threshold | 5 | paired | -0.02902 | -0.02632 |
| 1 | top_k | 5 | paired | -0.06010 | -0.05263 |
| 3 | – | 5 | paired | -0.12183 | -0.11404 |
| 4 | – | 7 | paired | -0.15815 | -0.14035 |
| 6 | – | 2 | paired | +0.39015 | +0.16667 |
| 8 | backward_elimination | 2 | paired | +0.51662 | +0.28070 |
| 8 | best_party | 2 | paired | +0.53588 | +0.29825 |
| 8 | cost_aware | 2 | paired | +0.53588 | +0.29825 |
| 8 | diversity_selection | 2 | paired | +0.57481 | +0.33333 |
| 8 | dynamic_selection | 2 | paired | +0.56554 | +0.32456 |
| 8 | equal_weights | 2 | paired | +0.53588 | +0.29825 |
| 8 | exhaustive_selection | 2 | paired | +0.51662 | +0.28070 |
| 8 | forward_selection | 2 | paired | +0.57481 | +0.33333 |
| 8 | learned_weights | 2 | paired | +0.56601 | +0.32456 |
| 8 | stacking | 2 | paired | +0.53588 | +0.29825 |
| 8 | threshold | 2 | paired | +0.56554 | +0.32456 |
| 8 | top_k | 2 | paired | +0.53588 | +0.29825 |
| 9 | backward_elimination | 7 | paired | -0.00956 | -0.00877 |
| 9 | best_party | 7 | paired | -0.02841 | -0.02632 |
| 9 | cost_aware | 7 | paired | -0.02841 | -0.02632 |
| 9 | diversity_selection | 7 | paired | -0.00956 | -0.00877 |
| 9 | dynamic_selection | 7 | paired | -0.01973 | -0.01754 |
| 9 | equal_weights | 7 | paired | -0.00956 | -0.00877 |
| 9 | exhaustive_selection | 7 | paired | -0.00956 | -0.00877 |
| 9 | forward_selection | 7 | paired | -0.00956 | -0.00877 |
| 9 | learned_weights | 7 | paired | -0.02841 | -0.02632 |
| 9 | stacking | 7 | paired | -0.00028 | +0.00000 |
| 9 | threshold | 7 | paired | -0.05550 | -0.05263 |
| 9 | top_k | 7 | paired | -0.05550 | -0.05263 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16838 | +0.09064 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03672 | -0.02924 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.14009 | +0.06433 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16586 | +0.08772 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16586 | +0.08772 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.15935 | +0.08187 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16034 | +0.08187 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16838 | +0.09064 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.17208 | +0.09357 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.17198 | +0.09357 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.17215 | +0.09357 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.14899 | +0.07310 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.17591 | +0.09649 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1477 | – | backward_elimination 0.0090, best_party 0.0026, cost_aware 0.0026, diversity_selection 0.0047, dynamic_selection 0.0122, equal_weights 0.0107, exhaustive_selection 0.0049, forward_selection 0.0064, learned_weights 0.0160, stacking 0.0178, threshold 0.0072, top_k 0.0076 | 233472 | – |
| 2 | – | – | 0.0060 | 0.0027 | – | – | – |
| 3 | – | – | 0.0121 | 0.0042 | – | 77824 | – |
| 4 | – | – | 0.0120 | 0.0038 | – | 16384 | – |
| 5 | – | – | 0.0208 | 0.0023 | – | – | – |
| 6 | – | – | 0.0120 | 0.0029 | – | 20480 | – |
| 7 | – | – | 0.0270 | 0.0030 | – | – | – |
| 8 | – | – | 1.0953 | – | backward_elimination 0.0064, best_party 0.0042, cost_aware 0.0042, diversity_selection 0.0116, dynamic_selection 0.0196, equal_weights 0.0133, exhaustive_selection 0.0123, forward_selection 0.0107, learned_weights 0.0306, stacking 0.0152, threshold 0.0098, top_k 0.0194 | 20480 | – |
| 9 | – | – | 1.0659 | – | backward_elimination 0.0107, best_party 0.0120, cost_aware 0.0043, diversity_selection 0.0114, dynamic_selection 0.0163, equal_weights 0.0163, exhaustive_selection 0.0092, forward_selection 0.0102, learned_weights 0.0171, stacking 0.0233, threshold 0.0111, top_k 0.0096 | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
