# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93137 | 0.93860 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93137 | 0.93860 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93137 | 0.93860 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93137 | 0.93860 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93137 | 0.93860 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93137 | 0.93860 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93137 | 0.93860 |
| 3 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93137 | 0.93860 |
| 4 | breast-cancer-wisconsin | knn | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | knn | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.91284 | 0.92105 |
| 7 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 7 | paired | -0.01017 | -0.00877 |
| 3 | best_party | 7 | paired | +0.01059 | +0.00877 |
| 3 | cost_aware | 7 | paired | +0.01059 | +0.00877 |
| 3 | diversity_selection | 7 | paired | -0.01017 | -0.00877 |
| 3 | dynamic_selection | 7 | paired | +0.01995 | +0.01754 |
| 3 | equal_weights | 7 | paired | -0.01017 | -0.00877 |
| 3 | exhaustive_selection | 7 | paired | -0.01017 | -0.00877 |
| 3 | forward_selection | 7 | paired | -0.01017 | -0.00877 |
| 3 | learned_weights | 7 | paired | -0.01017 | -0.00877 |
| 3 | stacking | 7 | paired | +0.01995 | +0.01754 |
| 3 | threshold | 7 | paired | -0.01017 | -0.00877 |
| 3 | top_k | 7 | paired | -0.01017 | -0.00877 |
| 4 | – | 2 | paired | +0.00000 | +0.00000 |
| 5 | – | 1 | paired | -0.00935 | -0.00877 |
| 6 | – | 7 | paired | -0.02870 | -0.02632 |
| 8 | backward_elimination | 2 | paired | +0.00000 | +0.00000 |
| 8 | best_party | 2 | paired | +0.00000 | +0.00000 |
| 8 | cost_aware | 2 | paired | +0.00000 | +0.00000 |
| 8 | diversity_selection | 2 | paired | +0.00937 | +0.00877 |
| 8 | dynamic_selection | 2 | paired | +0.00000 | +0.00000 |
| 8 | equal_weights | 2 | paired | +0.00937 | +0.00877 |
| 8 | exhaustive_selection | 2 | paired | +0.00000 | +0.00000 |
| 8 | forward_selection | 2 | paired | +0.00000 | +0.00000 |
| 8 | learned_weights | 2 | paired | +0.00000 | +0.00000 |
| 8 | stacking | 2 | paired | -0.00927 | -0.00877 |
| 8 | threshold | 2 | paired | +0.00937 | +0.00877 |
| 8 | top_k | 2 | paired | +0.00000 | +0.00000 |
| 9 | backward_elimination | 1 | paired | -0.00935 | -0.00877 |
| 9 | best_party | 1 | paired | -0.00935 | -0.00877 |
| 9 | cost_aware | 1 | paired | -0.00935 | -0.00877 |
| 9 | diversity_selection | 1 | paired | -0.00935 | -0.00877 |
| 9 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 9 | equal_weights | 1 | paired | -0.01004 | -0.00877 |
| 9 | exhaustive_selection | 1 | paired | -0.00935 | -0.00877 |
| 9 | forward_selection | 1 | paired | -0.00935 | -0.00877 |
| 9 | learned_weights | 1 | paired | -0.00935 | -0.00877 |
| 9 | stacking | 1 | paired | +0.01034 | +0.00877 |
| 9 | threshold | 1 | paired | -0.01004 | -0.00877 |
| 9 | top_k | 1 | paired | -0.00935 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00338 | -0.00292 |
| knn | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00361 | -0.00292 |
| knn | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00700 | +0.00585 |
| knn | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00361 | -0.00292 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00665 | +0.00585 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00651 | -0.00585 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00651 | -0.00585 |
| knn | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00651 | -0.00585 |
| knn | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00041 | +0.00000 |
| knn | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00041 | +0.00000 |
| knn | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00651 | -0.00585 |
| knn | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01268 | -0.01170 |
| knn | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00651 | -0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0033 | 0.0050 | – | – | – |
| 2 | – | – | 0.0042 | 0.0064 | – | – | – |
| 3 | – | – | 0.0728 | – | backward_elimination 0.0115, best_party 0.0056, cost_aware 0.0067, diversity_selection 0.0210, dynamic_selection 0.0112, equal_weights 0.0109, exhaustive_selection 0.0121, forward_selection 0.0110, learned_weights 0.0110, stacking 0.0104, threshold 0.0112, top_k 0.0101 | 20480 | – |
| 4 | – | – | 0.0106 | 0.0052 | – | 24576 | – |
| 5 | – | – | 0.0132 | 0.0061 | – | 16384 | – |
| 6 | – | – | 0.0147 | 0.0062 | – | 16384 | – |
| 7 | – | – | 0.0035 | 0.0026 | – | – | – |
| 8 | – | – | 0.0571 | – | backward_elimination 0.0063, best_party 0.0044, cost_aware 0.0085, diversity_selection 0.0114, dynamic_selection 0.0107, equal_weights 0.0110, exhaustive_selection 0.0071, forward_selection 0.0060, learned_weights 0.0103, stacking 0.0101, threshold 0.0119, top_k 0.0059 | 311296 | – |
| 9 | – | – | 0.0683 | – | backward_elimination 0.0049, best_party 0.0047, cost_aware 0.0046, diversity_selection 0.0070, dynamic_selection 0.0110, equal_weights 0.0078, exhaustive_selection 0.0043, forward_selection 0.0095, learned_weights 0.0119, stacking 0.0106, threshold 0.0102, top_k 0.0059 | 147456 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
