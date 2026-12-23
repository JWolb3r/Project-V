# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87554 | 0.88596 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88573 | 0.89474 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88573 | 0.89474 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88573 | 0.89474 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88573 | 0.89474 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.00909 | +0.00877 |
| 1 | best_party | 3 | paired | +0.00000 | +0.00000 |
| 1 | cost_aware | 3 | paired | +0.00000 | +0.00000 |
| 1 | diversity_selection | 3 | paired | +0.00000 | +0.00000 |
| 1 | dynamic_selection | 3 | paired | +0.00000 | +0.00000 |
| 1 | equal_weights | 3 | paired | +0.00909 | +0.00877 |
| 1 | exhaustive_selection | 3 | paired | +0.00000 | +0.00000 |
| 1 | forward_selection | 3 | paired | +0.00000 | +0.00000 |
| 1 | learned_weights | 3 | paired | -0.00078 | +0.00000 |
| 1 | stacking | 3 | paired | +0.00909 | +0.00877 |
| 1 | threshold | 3 | paired | +0.00909 | +0.00877 |
| 1 | top_k | 3 | paired | +0.00000 | +0.00000 |
| 2 | – | 7 | paired | +0.00000 | +0.00000 |
| 4 | – | 6 | paired | -0.02027 | -0.01754 |
| 5 | backward_elimination | 7 | paired | +0.01894 | +0.01754 |
| 5 | best_party | 7 | paired | +0.01894 | +0.01754 |
| 5 | cost_aware | 7 | paired | +0.01894 | +0.01754 |
| 5 | diversity_selection | 7 | paired | +0.01894 | +0.01754 |
| 5 | dynamic_selection | 7 | paired | +0.00000 | +0.00000 |
| 5 | equal_weights | 7 | paired | +0.02812 | +0.02632 |
| 5 | exhaustive_selection | 7 | paired | +0.01894 | +0.01754 |
| 5 | forward_selection | 7 | paired | +0.01894 | +0.01754 |
| 5 | learned_weights | 7 | paired | +0.00000 | +0.00000 |
| 5 | stacking | 7 | paired | +0.00985 | +0.00877 |
| 5 | threshold | 7 | paired | +0.02812 | +0.02632 |
| 5 | top_k | 7 | paired | +0.01894 | +0.01754 |
| 8 | – | 3 | paired | +0.00000 | +0.00000 |
| 9 | backward_elimination | 6 | paired | +0.00000 | +0.00000 |
| 9 | best_party | 6 | paired | +0.00000 | +0.00000 |
| 9 | cost_aware | 6 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 6 | paired | -0.01007 | -0.00877 |
| 9 | dynamic_selection | 6 | paired | -0.00112 | +0.00000 |
| 9 | equal_weights | 6 | paired | -0.01007 | -0.00877 |
| 9 | exhaustive_selection | 6 | paired | +0.00000 | +0.00000 |
| 9 | forward_selection | 6 | paired | +0.00000 | +0.00000 |
| 9 | learned_weights | 6 | paired | -0.01007 | -0.00877 |
| 9 | stacking | 6 | paired | -0.00112 | +0.00000 |
| 9 | threshold | 6 | paired | -0.01007 | -0.00877 |
| 9 | top_k | 6 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00631 | +0.00585 |
| naive_bayes | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00594 | +0.00585 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00676 | -0.00585 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00905 | +0.00877 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00934 | +0.00877 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00362 | -0.00292 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00631 | +0.00585 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00631 | +0.00585 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00631 | +0.00585 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00296 | +0.00292 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00631 | +0.00585 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00905 | +0.00877 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00037 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1389 | – | backward_elimination 0.0155, best_party 0.0066, cost_aware 0.0077, diversity_selection 0.0067, dynamic_selection 0.0121, equal_weights 0.0072, exhaustive_selection 0.0155, forward_selection 0.0053, learned_weights 0.0151, stacking 0.0132, threshold 0.0113, top_k 0.0050 | 290816 | – |
| 2 | – | – | 0.0143 | 0.0034 | – | 16384 | – |
| 3 | – | – | 0.0047 | 0.0025 | – | – | – |
| 4 | – | – | 0.0318 | 0.0033 | – | 16384 | – |
| 5 | – | – | 0.1916 | – | backward_elimination 0.0040, best_party 0.0050, cost_aware 0.0054, diversity_selection 0.0032, dynamic_selection 0.0078, equal_weights 0.0139, exhaustive_selection 0.0054, forward_selection 0.0052, learned_weights 0.0120, stacking 0.0117, threshold 0.0092, top_k 0.0147 | 24576 | – |
| 6 | – | – | 0.0045 | 0.0037 | – | – | – |
| 7 | – | – | 0.0044 | 0.0029 | – | – | – |
| 8 | – | – | 0.0139 | 0.0074 | – | 20480 | – |
| 9 | – | – | 0.1529 | – | backward_elimination 0.0062, best_party 0.0053, cost_aware 0.0219, diversity_selection 0.0095, dynamic_selection 0.0125, equal_weights 0.0080, exhaustive_selection 0.0254, forward_selection 0.0082, learned_weights 0.0161, stacking 0.0130, threshold 0.0120, top_k 0.0051 | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
