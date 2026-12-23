# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87410 | 0.88596 |
| 2 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 2 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 3 | breast-cancer-wisconsin | knn | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.92297 | 0.92982 |
| 4 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 7 | breast-cancer-wisconsin | knn | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / best_party (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 9 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.06744 | -0.06140 |
| 2 | backward_elimination | 5 | paired | -0.02037 | -0.01754 |
| 2 | best_party | 5 | paired | -0.03809 | -0.03509 |
| 2 | cost_aware | 5 | paired | -0.03809 | -0.03509 |
| 2 | diversity_selection | 5 | paired | -0.00042 | +0.00000 |
| 2 | dynamic_selection | 5 | paired | -0.00042 | +0.00000 |
| 2 | equal_weights | 5 | paired | -0.00042 | +0.00000 |
| 2 | exhaustive_selection | 5 | paired | -0.02037 | -0.01754 |
| 2 | forward_selection | 5 | paired | -0.03809 | -0.03509 |
| 2 | learned_weights | 5 | paired | +0.00937 | +0.00877 |
| 2 | stacking | 5 | paired | +0.00937 | +0.00877 |
| 2 | threshold | 5 | paired | -0.00042 | +0.00000 |
| 2 | top_k | 5 | paired | -0.03809 | -0.03509 |
| 3 | – | 4 | paired | -0.02860 | -0.02632 |
| 6 | backward_elimination | 4 | paired | +0.02001 | +0.01754 |
| 6 | best_party | 4 | paired | +0.02001 | +0.01754 |
| 6 | cost_aware | 4 | paired | +0.02001 | +0.01754 |
| 6 | diversity_selection | 4 | paired | +0.02001 | +0.01754 |
| 6 | dynamic_selection | 4 | paired | +0.01970 | +0.01754 |
| 6 | equal_weights | 4 | paired | +0.00991 | +0.00877 |
| 6 | exhaustive_selection | 4 | paired | +0.02001 | +0.01754 |
| 6 | forward_selection | 4 | paired | +0.02001 | +0.01754 |
| 6 | learned_weights | 4 | paired | +0.02001 | +0.01754 |
| 6 | stacking | 4 | paired | +0.02957 | +0.02632 |
| 6 | threshold | 4 | paired | +0.00991 | +0.00877 |
| 6 | top_k | 4 | paired | +0.02001 | +0.01754 |
| 7 | – | 5 | paired | -0.00978 | -0.00877 |
| 8 | backward_elimination | 9 | paired | +0.00069 | +0.00000 |
| 8 | best_party | 9 | paired | -0.02771 | -0.02632 |
| 8 | cost_aware | 9 | paired | -0.02771 | -0.02632 |
| 8 | diversity_selection | 9 | paired | -0.02771 | -0.02632 |
| 8 | dynamic_selection | 9 | paired | +0.01004 | +0.00877 |
| 8 | equal_weights | 9 | paired | +0.00069 | +0.00000 |
| 8 | exhaustive_selection | 9 | paired | -0.02771 | -0.02632 |
| 8 | forward_selection | 9 | paired | -0.02771 | -0.02632 |
| 8 | learned_weights | 9 | paired | -0.02771 | -0.02632 |
| 8 | stacking | 9 | paired | +0.01004 | +0.00877 |
| 8 | threshold | 9 | paired | +0.00069 | +0.00000 |
| 8 | top_k | 9 | paired | -0.02771 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03528 | -0.03216 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00936 | -0.00877 |
| knn | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00339 | +0.00292 |
| knn | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00339 | +0.00292 |
| knn | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01526 | -0.01462 |
| knn | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01526 | -0.01462 |
| knn | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01526 | -0.01462 |
| knn | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01633 | +0.01462 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00271 | -0.00292 |
| knn | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01526 | -0.01462 |
| knn | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00056 | +0.00000 |
| knn | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00011 | +0.00000 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00977 | +0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0120 | 0.0050 | – | 16384 | – |
| 2 | – | – | 0.0639 | – | backward_elimination 0.0108, best_party 0.0054, cost_aware 0.0054, diversity_selection 0.0155, dynamic_selection 0.0143, equal_weights 0.0144, exhaustive_selection 0.0066, forward_selection 0.0053, learned_weights 0.0103, stacking 0.0098, threshold 0.0097, top_k 0.0042 | 311296 | – |
| 3 | – | – | 0.0220 | 0.0083 | – | 16384 | – |
| 4 | – | – | 0.0039 | 0.0036 | – | – | – |
| 5 | – | – | 0.0036 | 0.0053 | – | – | – |
| 6 | – | – | 0.0789 | – | backward_elimination 0.0058, best_party 0.0157, cost_aware 0.0040, diversity_selection 0.0042, dynamic_selection 0.0162, equal_weights 0.0154, exhaustive_selection 0.0090, forward_selection 0.0104, learned_weights 0.0129, stacking 0.0122, threshold 0.0117, top_k 0.0041 | 20480 | – |
| 7 | – | – | 0.0102 | 0.0046 | – | 53248 | – |
| 8 | – | – | 0.0659 | – | backward_elimination 0.0127, best_party 0.0038, cost_aware 0.0038, diversity_selection 0.0039, dynamic_selection 0.0124, equal_weights 0.0181, exhaustive_selection 0.0064, forward_selection 0.0057, learned_weights 0.0145, stacking 0.0116, threshold 0.0156, top_k 0.0065 | 20480 | – |
| 9 | – | – | 0.0024 | 0.0022 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
