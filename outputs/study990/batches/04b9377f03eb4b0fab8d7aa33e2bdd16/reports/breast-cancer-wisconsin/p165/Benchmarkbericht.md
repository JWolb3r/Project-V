# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89777 | 0.90351 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90747 | 0.91228 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90747 | 0.91228 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90747 | 0.91228 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90747 | 0.91228 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | central | identity / 1 | 0.38710 | 0.63158 |
| 4 | breast-cancer-wisconsin | neural_network | 42 | central | identity / 1 | 0.98115 | 0.98246 |
| 5 | breast-cancer-wisconsin | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 5 | breast-cancer-wisconsin | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 5 | breast-cancer-wisconsin | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 5 | breast-cancer-wisconsin | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.96266 | 0.96491 |
| 5 | breast-cancer-wisconsin | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.96266 | 0.96491 |
| 5 | breast-cancer-wisconsin | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 5 | breast-cancer-wisconsin | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 5 | breast-cancer-wisconsin | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 5 | breast-cancer-wisconsin | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.96266 | 0.96491 |
| 5 | breast-cancer-wisconsin | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.96266 | 0.96491 |
| 5 | breast-cancer-wisconsin | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 6 | breast-cancer-wisconsin | neural_network | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90747 | 0.91228 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94448 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94448 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94448 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90821 | 0.91228 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94448 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94448 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94448 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94448 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.07409 | -0.07018 |
| 2 | backward_elimination | 3 | paired | +0.52926 | +0.28947 |
| 2 | best_party | 3 | paired | +0.52037 | +0.28070 |
| 2 | cost_aware | 3 | paired | +0.52037 | +0.28070 |
| 2 | diversity_selection | 3 | paired | +0.52926 | +0.28947 |
| 2 | dynamic_selection | 3 | paired | +0.52926 | +0.28947 |
| 2 | equal_weights | 3 | paired | +0.52926 | +0.28947 |
| 2 | exhaustive_selection | 3 | paired | +0.52926 | +0.28947 |
| 2 | forward_selection | 3 | paired | +0.52926 | +0.28947 |
| 2 | learned_weights | 3 | paired | +0.52037 | +0.28070 |
| 2 | stacking | 3 | paired | +0.52926 | +0.28947 |
| 2 | threshold | 3 | paired | +0.52037 | +0.28070 |
| 2 | top_k | 3 | paired | +0.52926 | +0.28947 |
| 5 | backward_elimination | 4 | paired | -0.03716 | -0.03509 |
| 5 | best_party | 4 | paired | -0.03716 | -0.03509 |
| 5 | cost_aware | 4 | paired | -0.03716 | -0.03509 |
| 5 | diversity_selection | 4 | paired | -0.01849 | -0.01754 |
| 5 | dynamic_selection | 4 | paired | -0.02957 | -0.02632 |
| 5 | equal_weights | 4 | paired | -0.01849 | -0.01754 |
| 5 | exhaustive_selection | 4 | paired | -0.03716 | -0.03509 |
| 5 | forward_selection | 4 | paired | -0.03716 | -0.03509 |
| 5 | learned_weights | 4 | paired | -0.03716 | -0.03509 |
| 5 | stacking | 4 | paired | -0.01849 | -0.01754 |
| 5 | threshold | 4 | paired | -0.01849 | -0.01754 |
| 5 | top_k | 4 | paired | -0.03716 | -0.03509 |
| 7 | – | 3 | paired | +0.52037 | +0.28070 |
| 8 | backward_elimination | 6 | paired | -0.02738 | -0.02632 |
| 8 | best_party | 6 | paired | -0.02738 | -0.02632 |
| 8 | cost_aware | 6 | paired | -0.02738 | -0.02632 |
| 8 | diversity_selection | 6 | paired | -0.01973 | -0.01754 |
| 8 | dynamic_selection | 6 | paired | -0.06365 | -0.06140 |
| 8 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 8 | exhaustive_selection | 6 | paired | -0.02738 | -0.02632 |
| 8 | forward_selection | 6 | paired | -0.02738 | -0.02632 |
| 8 | learned_weights | 6 | paired | -0.02738 | -0.02632 |
| 8 | stacking | 6 | paired | +0.00000 | +0.00000 |
| 8 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 8 | top_k | 6 | paired | -0.02738 | -0.02632 |
| 9 | – | 4 | paired | -0.00957 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.15491 | +0.07602 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.17026 | +0.09064 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.16729 | +0.08772 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.15194 | +0.07310 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.15491 | +0.07602 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.14535 | +0.06725 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.17026 | +0.09064 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.15491 | +0.07602 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.15194 | +0.07310 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.15194 | +0.07310 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.16368 | +0.08480 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.14557 | +0.06725 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.15491 | +0.07602 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0132 | 0.0050 | – | 16384 | – |
| 2 | – | – | 0.1238 | – | backward_elimination 0.0050, best_party 0.0027, cost_aware 0.0028, diversity_selection 0.0081, dynamic_selection 0.0087, equal_weights 0.0132, exhaustive_selection 0.0048, forward_selection 0.0054, learned_weights 0.0076, stacking 0.0063, threshold 0.0028, top_k 0.0045 | 45056 | – |
| 3 | – | – | 0.0095 | 0.0029 | – | – | – |
| 4 | – | – | 0.0221 | 0.0022 | – | – | – |
| 5 | – | – | 0.1411 | – | backward_elimination 0.0043, best_party 0.0038, cost_aware 0.0041, diversity_selection 0.0106, dynamic_selection 0.0097, equal_weights 0.0066, exhaustive_selection 0.0053, forward_selection 0.0030, learned_weights 0.0061, stacking 0.0061, threshold 0.0101, top_k 0.0042 | 200704 | – |
| 6 | – | – | 0.0296 | 0.0029 | – | – | – |
| 7 | – | – | 0.0109 | 0.0047 | – | 16384 | – |
| 8 | – | – | 0.1869 | – | backward_elimination 0.0043, best_party 0.0045, cost_aware 0.0043, diversity_selection 0.0073, dynamic_selection 0.0100, equal_weights 0.0116, exhaustive_selection 0.0055, forward_selection 0.0049, learned_weights 0.0090, stacking 0.0135, threshold 0.0094, top_k 0.0039 | 24576 | – |
| 9 | – | – | 0.0098 | 0.0032 | – | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
