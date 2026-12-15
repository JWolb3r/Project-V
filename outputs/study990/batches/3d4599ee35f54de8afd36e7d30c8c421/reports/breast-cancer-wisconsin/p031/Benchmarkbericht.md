# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88690 | 0.89474 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88690 | 0.89474 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 8 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.00890 | -0.00877 |
| 2 | – | 9 | paired | +0.00985 | +0.00877 |
| 4 | – | 3 | paired | -0.00078 | +0.00000 |
| 5 | backward_elimination | 8 | paired | +0.00897 | +0.00877 |
| 5 | best_party | 8 | paired | -0.00112 | +0.00000 |
| 5 | cost_aware | 8 | paired | -0.00112 | +0.00000 |
| 5 | diversity_selection | 8 | paired | +0.00897 | +0.00877 |
| 5 | dynamic_selection | 8 | paired | +0.00897 | +0.00877 |
| 5 | equal_weights | 8 | paired | +0.00897 | +0.00877 |
| 5 | exhaustive_selection | 8 | paired | +0.00897 | +0.00877 |
| 5 | forward_selection | 8 | paired | +0.00897 | +0.00877 |
| 5 | learned_weights | 8 | paired | -0.00890 | -0.00877 |
| 5 | stacking | 8 | paired | +0.00897 | +0.00877 |
| 5 | threshold | 8 | paired | +0.00897 | +0.00877 |
| 5 | top_k | 8 | paired | +0.00897 | +0.00877 |
| 6 | backward_elimination | 3 | paired | -0.00078 | +0.00000 |
| 6 | best_party | 3 | paired | -0.00078 | +0.00000 |
| 6 | cost_aware | 3 | paired | -0.00078 | +0.00000 |
| 6 | diversity_selection | 3 | paired | -0.00078 | +0.00000 |
| 6 | dynamic_selection | 3 | paired | +0.00909 | +0.00877 |
| 6 | equal_weights | 3 | paired | +0.00000 | +0.00000 |
| 6 | exhaustive_selection | 3 | paired | -0.00078 | +0.00000 |
| 6 | forward_selection | 3 | paired | -0.00078 | +0.00000 |
| 6 | learned_weights | 3 | paired | +0.00838 | +0.00877 |
| 6 | stacking | 3 | paired | +0.00838 | +0.00877 |
| 6 | threshold | 3 | paired | +0.00000 | +0.00000 |
| 6 | top_k | 3 | paired | -0.00078 | +0.00000 |
| 7 | backward_elimination | 9 | paired | +0.00985 | +0.00877 |
| 7 | best_party | 9 | paired | +0.00985 | +0.00877 |
| 7 | cost_aware | 9 | paired | +0.00985 | +0.00877 |
| 7 | diversity_selection | 9 | paired | +0.00985 | +0.00877 |
| 7 | dynamic_selection | 9 | paired | +0.00985 | +0.00877 |
| 7 | equal_weights | 9 | paired | +0.00000 | +0.00000 |
| 7 | exhaustive_selection | 9 | paired | +0.00985 | +0.00877 |
| 7 | forward_selection | 9 | paired | +0.00985 | +0.00877 |
| 7 | learned_weights | 9 | paired | +0.00985 | +0.00877 |
| 7 | stacking | 9 | paired | +0.00985 | +0.00877 |
| 7 | threshold | 9 | paired | +0.00985 | +0.00877 |
| 7 | top_k | 9 | paired | +0.00985 | +0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00006 | +0.00000 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00311 | +0.00292 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00265 | +0.00292 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00931 | +0.00877 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00265 | +0.00292 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00602 | +0.00585 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00602 | +0.00585 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00602 | +0.00585 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00602 | +0.00585 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00299 | +0.00292 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00628 | +0.00585 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00907 | +0.00877 |
| naive_bayes | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00602 | +0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0124 | 0.0033 | – | 16384 | – |
| 2 | – | – | 0.0135 | 0.0033 | – | 16384 | – |
| 3 | – | – | 0.0040 | 0.0026 | – | – | – |
| 4 | – | – | 0.0118 | 0.0042 | – | 20480 | – |
| 5 | – | – | 0.0827 | – | backward_elimination 0.0060, best_party 0.0042, cost_aware 0.0062, diversity_selection 0.0162, dynamic_selection 0.0091, equal_weights 0.0085, exhaustive_selection 0.0113, forward_selection 0.0097, learned_weights 0.0111, stacking 0.0098, threshold 0.0094, top_k 0.0121 | 20480 | – |
| 6 | – | – | 0.0739 | – | backward_elimination 0.0105, best_party 0.0360, cost_aware 0.0064, diversity_selection 0.0115, dynamic_selection 0.0078, equal_weights 0.0316, exhaustive_selection 0.0092, forward_selection 0.0056, learned_weights 0.0092, stacking 0.0132, threshold 0.0077, top_k 0.0049 | 266240 | – |
| 7 | – | – | 0.1082 | – | backward_elimination 0.0075, best_party 0.0036, cost_aware 0.0033, diversity_selection 0.0066, dynamic_selection 0.0208, equal_weights 0.0101, exhaustive_selection 0.0051, forward_selection 0.0090, learned_weights 0.0086, stacking 0.0095, threshold 0.0033, top_k 0.0135 | 24576 | – |
| 8 | – | – | 0.0033 | 0.0028 | – | – | – |
| 9 | – | – | 0.0031 | 0.0024 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
