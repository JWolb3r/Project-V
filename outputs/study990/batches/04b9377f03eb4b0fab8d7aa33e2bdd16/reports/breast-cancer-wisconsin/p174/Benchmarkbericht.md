# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77725 | 0.79825 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85932 | 0.86842 |
| 3 | breast-cancer-wisconsin | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81371 | 0.83333 |
| 4 | breast-cancer-wisconsin | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 4 | breast-cancer-wisconsin | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 4 | breast-cancer-wisconsin | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 4 | breast-cancer-wisconsin | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 4 | breast-cancer-wisconsin | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 4 | breast-cancer-wisconsin | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 4 | breast-cancer-wisconsin | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 4 | breast-cancer-wisconsin | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90372 | 0.91228 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92297 | 0.92982 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92297 | 0.92982 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92297 | 0.92982 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90372 | 0.91228 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95311 | 0.95614 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92297 | 0.92982 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92297 | 0.92982 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / diversity_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92105 | 0.92982 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92105 | 0.92982 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92105 | 0.92982 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92105 | 0.92982 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | central | identity / 1 | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | central | identity / 1 | 0.98115 | 0.98246 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | central | identity / 1 | 0.97186 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.39015 | +0.16667 |
| 2 | – | 8 | paired | -0.12183 | -0.11404 |
| 3 | – | 9 | paired | -0.15815 | -0.14035 |
| 4 | backward_elimination | 9 | paired | -0.00956 | -0.00877 |
| 4 | best_party | 9 | paired | -0.02841 | -0.02632 |
| 4 | cost_aware | 9 | paired | -0.02841 | -0.02632 |
| 4 | diversity_selection | 9 | paired | -0.00956 | -0.00877 |
| 4 | dynamic_selection | 9 | paired | -0.01973 | -0.01754 |
| 4 | equal_weights | 9 | paired | -0.00956 | -0.00877 |
| 4 | exhaustive_selection | 9 | paired | -0.00956 | -0.00877 |
| 4 | forward_selection | 9 | paired | -0.00956 | -0.00877 |
| 4 | learned_weights | 9 | paired | -0.02841 | -0.02632 |
| 4 | stacking | 9 | paired | -0.00028 | +0.00000 |
| 4 | threshold | 9 | paired | -0.05550 | -0.05263 |
| 4 | top_k | 9 | paired | -0.05550 | -0.05263 |
| 5 | backward_elimination | 7 | paired | +0.51662 | +0.28070 |
| 5 | best_party | 7 | paired | +0.53588 | +0.29825 |
| 5 | cost_aware | 7 | paired | +0.53588 | +0.29825 |
| 5 | diversity_selection | 7 | paired | +0.57481 | +0.33333 |
| 5 | dynamic_selection | 7 | paired | +0.56554 | +0.32456 |
| 5 | equal_weights | 7 | paired | +0.53588 | +0.29825 |
| 5 | exhaustive_selection | 7 | paired | +0.51662 | +0.28070 |
| 5 | forward_selection | 7 | paired | +0.57481 | +0.33333 |
| 5 | learned_weights | 7 | paired | +0.56601 | +0.32456 |
| 5 | stacking | 7 | paired | +0.53588 | +0.29825 |
| 5 | threshold | 7 | paired | +0.56554 | +0.32456 |
| 5 | top_k | 7 | paired | +0.53588 | +0.29825 |
| 6 | backward_elimination | 8 | paired | -0.02902 | -0.02632 |
| 6 | best_party | 8 | paired | -0.00987 | -0.00877 |
| 6 | cost_aware | 8 | paired | -0.00987 | -0.00877 |
| 6 | diversity_selection | 8 | paired | -0.06010 | -0.05263 |
| 6 | dynamic_selection | 8 | paired | -0.02957 | -0.02632 |
| 6 | equal_weights | 8 | paired | -0.00987 | -0.00877 |
| 6 | exhaustive_selection | 8 | paired | -0.06010 | -0.05263 |
| 6 | forward_selection | 8 | paired | -0.06010 | -0.05263 |
| 6 | learned_weights | 8 | paired | -0.00987 | -0.00877 |
| 6 | stacking | 8 | paired | -0.01966 | -0.01754 |
| 6 | threshold | 8 | paired | -0.02902 | -0.02632 |
| 6 | top_k | 8 | paired | -0.06010 | -0.05263 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.14009 | +0.06433 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16586 | +0.08772 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17208 | +0.09357 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16838 | +0.09064 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16586 | +0.08772 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16838 | +0.09064 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.14899 | +0.07310 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17198 | +0.09357 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03672 | -0.02924 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16034 | +0.08187 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17591 | +0.09649 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17215 | +0.09357 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15935 | +0.08187 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0124 | 0.0053 | – | 20480 | – |
| 2 | – | – | 0.0119 | 0.0043 | – | 36864 | – |
| 3 | – | – | 0.0130 | 0.0042 | – | 16384 | – |
| 4 | – | – | 1.0240 | – | backward_elimination 0.0137, best_party 0.0047, cost_aware 0.0048, diversity_selection 0.0073, dynamic_selection 0.0188, equal_weights 0.0185, exhaustive_selection 0.0106, forward_selection 0.0169, learned_weights 0.0156, stacking 0.0163, threshold 0.0080, top_k 0.0075 | 20480 | – |
| 5 | – | – | 1.0860 | – | backward_elimination 0.0082, best_party 0.0045, cost_aware 0.0042, diversity_selection 0.0122, dynamic_selection 0.0284, equal_weights 0.0241, exhaustive_selection 0.0116, forward_selection 0.0117, learned_weights 0.0162, stacking 0.0275, threshold 0.0105, top_k 0.0204 | 20480 | – |
| 6 | – | – | 1.1823 | – | backward_elimination 0.0121, best_party 0.0045, cost_aware 0.0035, diversity_selection 0.0068, dynamic_selection 0.0151, equal_weights 0.0174, exhaustive_selection 0.0072, forward_selection 0.0074, learned_weights 0.0141, stacking 0.0301, threshold 0.0114, top_k 0.0071 | 208896 | – |
| 7 | – | – | 0.0093 | 0.0031 | – | – | – |
| 8 | – | – | 0.0254 | 0.0029 | – | – | – |
| 9 | – | – | 0.0263 | 0.0031 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
