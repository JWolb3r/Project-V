# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90747 | 0.91228 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90747 | 0.91228 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90747 | 0.91228 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90747 | 0.91228 |
| 1 | breast-cancer-wisconsin | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 3 | breast-cancer-wisconsin | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89777 | 0.90351 |
| 4 | breast-cancer-wisconsin | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90747 | 0.91228 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | central | identity / 1 | 0.38710 | 0.63158 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | central | identity / 1 | 0.98115 | 0.98246 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96266 | 0.96491 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96266 | 0.96491 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96266 | 0.96491 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96266 | 0.96491 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94448 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94448 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94448 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90821 | 0.91228 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94448 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94448 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94448 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94448 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.52926 | +0.28947 |
| 1 | best_party | 5 | paired | +0.52037 | +0.28070 |
| 1 | cost_aware | 5 | paired | +0.52037 | +0.28070 |
| 1 | diversity_selection | 5 | paired | +0.52926 | +0.28947 |
| 1 | dynamic_selection | 5 | paired | +0.52926 | +0.28947 |
| 1 | equal_weights | 5 | paired | +0.52926 | +0.28947 |
| 1 | exhaustive_selection | 5 | paired | +0.52926 | +0.28947 |
| 1 | forward_selection | 5 | paired | +0.52926 | +0.28947 |
| 1 | learned_weights | 5 | paired | +0.52037 | +0.28070 |
| 1 | stacking | 5 | paired | +0.52926 | +0.28947 |
| 1 | threshold | 5 | paired | +0.52037 | +0.28070 |
| 1 | top_k | 5 | paired | +0.52926 | +0.28947 |
| 2 | – | 6 | paired | -0.00957 | -0.00877 |
| 3 | – | 7 | paired | -0.07409 | -0.07018 |
| 4 | – | 5 | paired | +0.52037 | +0.28070 |
| 8 | backward_elimination | 6 | paired | -0.03716 | -0.03509 |
| 8 | best_party | 6 | paired | -0.03716 | -0.03509 |
| 8 | cost_aware | 6 | paired | -0.03716 | -0.03509 |
| 8 | diversity_selection | 6 | paired | -0.01849 | -0.01754 |
| 8 | dynamic_selection | 6 | paired | -0.02957 | -0.02632 |
| 8 | equal_weights | 6 | paired | -0.01849 | -0.01754 |
| 8 | exhaustive_selection | 6 | paired | -0.03716 | -0.03509 |
| 8 | forward_selection | 6 | paired | -0.03716 | -0.03509 |
| 8 | learned_weights | 6 | paired | -0.03716 | -0.03509 |
| 8 | stacking | 6 | paired | -0.01849 | -0.01754 |
| 8 | threshold | 6 | paired | -0.01849 | -0.01754 |
| 8 | top_k | 6 | paired | -0.03716 | -0.03509 |
| 9 | backward_elimination | 7 | paired | -0.02738 | -0.02632 |
| 9 | best_party | 7 | paired | -0.02738 | -0.02632 |
| 9 | cost_aware | 7 | paired | -0.02738 | -0.02632 |
| 9 | diversity_selection | 7 | paired | -0.01973 | -0.01754 |
| 9 | dynamic_selection | 7 | paired | -0.06365 | -0.06140 |
| 9 | equal_weights | 7 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 7 | paired | -0.02738 | -0.02632 |
| 9 | forward_selection | 7 | paired | -0.02738 | -0.02632 |
| 9 | learned_weights | 7 | paired | -0.02738 | -0.02632 |
| 9 | stacking | 7 | paired | +0.00000 | +0.00000 |
| 9 | threshold | 7 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 7 | paired | -0.02738 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17026 | +0.09064 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16729 | +0.08772 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17026 | +0.09064 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15491 | +0.07602 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16368 | +0.08480 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.14557 | +0.06725 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15491 | +0.07602 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15491 | +0.07602 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15194 | +0.07310 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15194 | +0.07310 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15491 | +0.07602 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15194 | +0.07310 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.14535 | +0.06725 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1312 | – | backward_elimination 0.0055, best_party 0.0043, cost_aware 0.0026, diversity_selection 0.0044, dynamic_selection 0.0096, equal_weights 0.0110, exhaustive_selection 0.0123, forward_selection 0.0078, learned_weights 0.0076, stacking 0.0062, threshold 0.0039, top_k 0.0047 | 24576 | – |
| 2 | – | – | 0.0090 | 0.0029 | – | 28672 | – |
| 3 | – | – | 0.0126 | 0.0035 | – | 16384 | – |
| 4 | – | – | 0.0130 | 0.0041 | – | 16384 | – |
| 5 | – | – | 0.0060 | 0.0025 | – | – | – |
| 6 | – | – | 0.0210 | 0.0022 | – | – | – |
| 7 | – | – | 0.0300 | 0.0032 | – | – | – |
| 8 | – | – | 0.1391 | – | backward_elimination 0.0044, best_party 0.0041, cost_aware 0.0042, diversity_selection 0.0076, dynamic_selection 0.0113, equal_weights 0.0096, exhaustive_selection 0.0038, forward_selection 0.0040, learned_weights 0.0100, stacking 0.0124, threshold 0.0058, top_k 0.0026 | 204800 | – |
| 9 | – | – | 0.1867 | – | backward_elimination 0.0028, best_party 0.0050, cost_aware 0.0041, diversity_selection 0.0065, dynamic_selection 0.0095, equal_weights 0.0094, exhaustive_selection 0.0041, forward_selection 0.0041, learned_weights 0.0087, stacking 0.0148, threshold 0.0104, top_k 0.0041 | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
