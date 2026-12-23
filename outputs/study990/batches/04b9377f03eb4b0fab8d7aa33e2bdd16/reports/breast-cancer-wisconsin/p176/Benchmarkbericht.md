# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.98115 | 0.98246 |
| 3 | breast-cancer-wisconsin | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95353 | 0.95614 |
| 3 | breast-cancer-wisconsin | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93549 | 0.93860 |
| 3 | breast-cancer-wisconsin | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93549 | 0.93860 |
| 3 | breast-cancer-wisconsin | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95311 | 0.95614 |
| 3 | breast-cancer-wisconsin | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95392 | 0.95614 |
| 3 | breast-cancer-wisconsin | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94493 | 0.94737 |
| 3 | breast-cancer-wisconsin | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95353 | 0.95614 |
| 3 | breast-cancer-wisconsin | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 3 | breast-cancer-wisconsin | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94448 | 0.94737 |
| 3 | breast-cancer-wisconsin | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96299 | 0.96491 |
| 3 | breast-cancer-wisconsin | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94493 | 0.94737 |
| 3 | breast-cancer-wisconsin | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95353 | 0.95614 |
| 4 | breast-cancer-wisconsin | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93549 | 0.93860 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | central | identity / 1 | 0.38710 | 0.63158 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | central | identity / 1 | 0.98115 | 0.98246 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.98115 | 0.98246 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | +0.53673 | +0.29825 |
| 2 | backward_elimination | 6 | paired | -0.01924 | -0.01754 |
| 2 | best_party | 6 | paired | +0.00000 | +0.00000 |
| 2 | cost_aware | 6 | paired | +0.00000 | +0.00000 |
| 2 | diversity_selection | 6 | paired | -0.00957 | -0.00877 |
| 2 | dynamic_selection | 6 | paired | -0.02957 | -0.02632 |
| 2 | equal_weights | 6 | paired | -0.01924 | -0.01754 |
| 2 | exhaustive_selection | 6 | paired | +0.00000 | +0.00000 |
| 2 | forward_selection | 6 | paired | +0.00000 | +0.00000 |
| 2 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 2 | stacking | 6 | paired | -0.00957 | -0.00877 |
| 2 | threshold | 6 | paired | -0.01924 | -0.01754 |
| 2 | top_k | 6 | paired | +0.00000 | +0.00000 |
| 3 | backward_elimination | 8 | paired | -0.01833 | -0.01754 |
| 3 | best_party | 8 | paired | -0.03637 | -0.03509 |
| 3 | cost_aware | 8 | paired | -0.03637 | -0.03509 |
| 3 | diversity_selection | 8 | paired | -0.01876 | -0.01754 |
| 3 | dynamic_selection | 8 | paired | -0.01794 | -0.01754 |
| 3 | equal_weights | 8 | paired | -0.02694 | -0.02632 |
| 3 | exhaustive_selection | 8 | paired | -0.01833 | -0.01754 |
| 3 | forward_selection | 8 | paired | -0.00956 | -0.00877 |
| 3 | learned_weights | 8 | paired | -0.02738 | -0.02632 |
| 3 | stacking | 8 | paired | -0.00888 | -0.00877 |
| 3 | threshold | 8 | paired | -0.02694 | -0.02632 |
| 3 | top_k | 8 | paired | -0.01833 | -0.01754 |
| 4 | – | 8 | paired | -0.03637 | -0.03509 |
| 7 | backward_elimination | 5 | paired | +0.53751 | +0.29825 |
| 7 | best_party | 5 | paired | +0.53673 | +0.29825 |
| 7 | cost_aware | 5 | paired | +0.53673 | +0.29825 |
| 7 | diversity_selection | 5 | paired | +0.53751 | +0.29825 |
| 7 | dynamic_selection | 5 | paired | +0.54660 | +0.30702 |
| 7 | equal_weights | 5 | paired | +0.53751 | +0.29825 |
| 7 | exhaustive_selection | 5 | paired | +0.53751 | +0.29825 |
| 7 | forward_selection | 5 | paired | +0.53673 | +0.29825 |
| 7 | learned_weights | 5 | paired | +0.53673 | +0.29825 |
| 7 | stacking | 5 | paired | +0.54660 | +0.30702 |
| 7 | threshold | 5 | paired | +0.53751 | +0.29825 |
| 7 | top_k | 5 | paired | +0.53673 | +0.29825 |
| 9 | – | 6 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16679 | +0.08772 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16378 | +0.08480 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17306 | +0.09357 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16679 | +0.08772 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16978 | +0.09064 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17572 | +0.09649 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17605 | +0.09649 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17280 | +0.09357 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16679 | +0.08772 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16973 | +0.09064 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16665 | +0.08772 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16636 | +0.08772 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16378 | +0.08480 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0141 | 0.0049 | – | 20480 | – |
| 2 | – | – | 0.4403 | – | backward_elimination 0.0109, best_party 0.0029, cost_aware 0.0029, diversity_selection 0.0134, dynamic_selection 0.0211, equal_weights 0.0159, exhaustive_selection 0.0044, forward_selection 0.0049, learned_weights 0.0156, stacking 0.0175, threshold 0.0164, top_k 0.0047 | 524288 | – |
| 3 | – | – | 0.8466 | – | backward_elimination 0.0121, best_party 0.0063, cost_aware 0.0048, diversity_selection 0.0153, dynamic_selection 0.0148, equal_weights 0.0152, exhaustive_selection 0.0089, forward_selection 0.0096, learned_weights 0.0164, stacking 0.0172, threshold 0.0167, top_k 0.0159 | 20480 | – |
| 4 | – | – | 0.0118 | 0.0042 | – | 16384 | – |
| 5 | – | – | 0.0086 | 0.0029 | – | – | – |
| 6 | – | – | 0.0201 | 0.0021 | – | – | – |
| 7 | – | – | 0.7261 | – | backward_elimination 0.0191, best_party 0.0040, cost_aware 0.0039, diversity_selection 0.0159, dynamic_selection 0.0238, equal_weights 0.0171, exhaustive_selection 0.0117, forward_selection 0.0052, learned_weights 0.0095, stacking 0.0125, threshold 0.0275, top_k 0.0033 | 49152 | – |
| 8 | – | – | 0.0248 | 0.0030 | – | – | – |
| 9 | – | – | 0.0117 | 0.0041 | – | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
