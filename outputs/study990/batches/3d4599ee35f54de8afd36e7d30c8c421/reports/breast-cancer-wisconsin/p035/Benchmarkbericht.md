# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88573 | 0.89474 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88573 | 0.89474 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88573 | 0.89474 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90372 | 0.91228 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88446 | 0.89474 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88308 | 0.89474 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91559 | 0.92105 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91559 | 0.92105 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91559 | 0.92105 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 8 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.01007 | -0.00877 |
| 2 | backward_elimination | 8 | paired | +0.00897 | +0.00877 |
| 2 | best_party | 8 | paired | -0.01007 | -0.00877 |
| 2 | cost_aware | 8 | paired | -0.01007 | -0.00877 |
| 2 | diversity_selection | 8 | paired | +0.00897 | +0.00877 |
| 2 | dynamic_selection | 8 | paired | +0.00791 | +0.00877 |
| 2 | equal_weights | 8 | paired | +0.00897 | +0.00877 |
| 2 | exhaustive_selection | 8 | paired | +0.00897 | +0.00877 |
| 2 | forward_selection | 8 | paired | +0.00897 | +0.00877 |
| 2 | learned_weights | 8 | paired | -0.01134 | -0.00877 |
| 2 | stacking | 8 | paired | -0.01273 | -0.00877 |
| 2 | threshold | 8 | paired | +0.00897 | +0.00877 |
| 2 | top_k | 8 | paired | +0.00897 | +0.00877 |
| 4 | – | 9 | paired | +0.01894 | +0.01754 |
| 5 | backward_elimination | 3 | paired | +0.00072 | +0.00000 |
| 5 | best_party | 3 | paired | +0.00072 | +0.00000 |
| 5 | cost_aware | 3 | paired | +0.00072 | +0.00000 |
| 5 | diversity_selection | 3 | paired | +0.00072 | +0.00000 |
| 5 | dynamic_selection | 3 | paired | -0.00901 | -0.00877 |
| 5 | equal_weights | 3 | paired | +0.00000 | +0.00000 |
| 5 | exhaustive_selection | 3 | paired | +0.00072 | +0.00000 |
| 5 | forward_selection | 3 | paired | +0.00072 | +0.00000 |
| 5 | learned_weights | 3 | paired | -0.00901 | -0.00877 |
| 5 | stacking | 3 | paired | -0.00901 | -0.00877 |
| 5 | threshold | 3 | paired | +0.00000 | +0.00000 |
| 5 | top_k | 3 | paired | +0.00072 | +0.00000 |
| 6 | – | 3 | paired | +0.00838 | +0.00877 |
| 7 | backward_elimination | 9 | paired | +0.01894 | +0.01754 |
| 7 | best_party | 9 | paired | +0.01894 | +0.01754 |
| 7 | cost_aware | 9 | paired | +0.01894 | +0.01754 |
| 7 | diversity_selection | 9 | paired | +0.01894 | +0.01754 |
| 7 | dynamic_selection | 9 | paired | +0.00000 | +0.00000 |
| 7 | equal_weights | 9 | paired | +0.00907 | +0.00877 |
| 7 | exhaustive_selection | 9 | paired | +0.01894 | +0.01754 |
| 7 | forward_selection | 9 | paired | +0.01894 | +0.01754 |
| 7 | learned_weights | 9 | paired | +0.01894 | +0.01754 |
| 7 | stacking | 9 | paired | +0.01894 | +0.01754 |
| 7 | threshold | 9 | paired | +0.00907 | +0.00877 |
| 7 | top_k | 9 | paired | +0.01894 | +0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00320 | +0.00292 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00954 | +0.00877 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00037 | -0.00000 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00954 | +0.00877 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00575 | +0.00585 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00954 | +0.00877 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00047 | +0.00000 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00602 | +0.00585 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00093 | +0.00000 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00320 | +0.00292 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00954 | +0.00877 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00954 | +0.00877 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00602 | +0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0151 | 0.0046 | – | 16384 | – |
| 2 | – | – | 0.0669 | – | backward_elimination 0.0268, best_party 0.0071, cost_aware 0.0053, diversity_selection 0.0208, dynamic_selection 0.0112, equal_weights 0.0136, exhaustive_selection 0.0106, forward_selection 0.0098, learned_weights 0.0179, stacking 0.0100, threshold 0.0088, top_k 0.0104 | 20480 | – |
| 3 | – | – | 0.0040 | 0.0024 | – | – | – |
| 4 | – | – | 0.0154 | 0.0033 | – | 16384 | – |
| 5 | – | – | 0.0848 | – | backward_elimination 0.0068, best_party 0.0058, cost_aware 0.0054, diversity_selection 0.0047, dynamic_selection 0.0065, equal_weights 0.0087, exhaustive_selection 0.0232, forward_selection 0.0054, learned_weights 0.0084, stacking 0.0102, threshold 0.0139, top_k 0.0042 | 315392 | – |
| 6 | – | – | 0.0163 | 0.0079 | – | 24576 | – |
| 7 | – | – | 0.0718 | – | backward_elimination 0.0062, best_party 0.0051, cost_aware 0.0079, diversity_selection 0.0051, dynamic_selection 0.0116, equal_weights 0.0058, exhaustive_selection 0.0054, forward_selection 0.0059, learned_weights 0.0103, stacking 0.0163, threshold 0.0143, top_k 0.0068 | 24576 | – |
| 8 | – | – | 0.0046 | 0.0107 | – | – | – |
| 9 | – | – | 0.0047 | 0.0035 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
