# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87554 | 0.88596 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87554 | 0.88596 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87554 | 0.88596 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90478 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90372 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90478 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87554 | 0.88596 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87554 | 0.88596 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88690 | 0.89474 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88446 | 0.89474 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90478 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87554 | 0.88596 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93298 | 0.93860 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87807 | 0.88596 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 8 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90478 | 0.91228 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.02027 | -0.01754 |
| 1 | best_party | 7 | paired | -0.02027 | -0.01754 |
| 1 | cost_aware | 7 | paired | -0.02027 | -0.01754 |
| 1 | diversity_selection | 7 | paired | +0.00897 | +0.00877 |
| 1 | dynamic_selection | 7 | paired | +0.00791 | +0.00877 |
| 1 | equal_weights | 7 | paired | +0.00897 | +0.00877 |
| 1 | exhaustive_selection | 7 | paired | -0.02027 | -0.01754 |
| 1 | forward_selection | 7 | paired | -0.02027 | -0.01754 |
| 1 | learned_weights | 7 | paired | -0.00890 | -0.00877 |
| 1 | stacking | 7 | paired | -0.01134 | -0.00877 |
| 1 | threshold | 7 | paired | +0.00897 | +0.00877 |
| 1 | top_k | 7 | paired | -0.02027 | -0.01754 |
| 2 | backward_elimination | 8 | paired | +0.01894 | +0.01754 |
| 2 | best_party | 8 | paired | +0.01894 | +0.01754 |
| 2 | cost_aware | 8 | paired | +0.01894 | +0.01754 |
| 2 | diversity_selection | 8 | paired | +0.01894 | +0.01754 |
| 2 | dynamic_selection | 8 | paired | +0.01823 | +0.01754 |
| 2 | equal_weights | 8 | paired | +0.00907 | +0.00877 |
| 2 | exhaustive_selection | 8 | paired | +0.01894 | +0.01754 |
| 2 | forward_selection | 8 | paired | +0.01894 | +0.01754 |
| 2 | learned_weights | 8 | paired | +0.01894 | +0.01754 |
| 2 | stacking | 8 | paired | +0.01894 | +0.01754 |
| 2 | threshold | 8 | paired | +0.00907 | +0.00877 |
| 2 | top_k | 8 | paired | +0.01894 | +0.01754 |
| 4 | – | 7 | paired | -0.01773 | -0.01754 |
| 5 | – | 3 | paired | +0.02753 | +0.02632 |
| 6 | backward_elimination | 3 | paired | +0.00909 | +0.00877 |
| 6 | best_party | 3 | paired | +0.02753 | +0.02632 |
| 6 | cost_aware | 3 | paired | +0.02753 | +0.02632 |
| 6 | diversity_selection | 3 | paired | +0.02753 | +0.02632 |
| 6 | dynamic_selection | 3 | paired | +0.01826 | +0.01754 |
| 6 | equal_weights | 3 | paired | +0.00909 | +0.00877 |
| 6 | exhaustive_selection | 3 | paired | +0.02753 | +0.02632 |
| 6 | forward_selection | 3 | paired | +0.02753 | +0.02632 |
| 6 | learned_weights | 3 | paired | +0.02753 | +0.02632 |
| 6 | stacking | 3 | paired | +0.02753 | +0.02632 |
| 6 | threshold | 3 | paired | +0.00909 | +0.00877 |
| 6 | top_k | 3 | paired | +0.02753 | +0.02632 |
| 9 | – | 8 | paired | -0.00997 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00873 | +0.00877 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00006 | -0.00000 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00873 | +0.00877 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00873 | +0.00877 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00259 | +0.00292 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00905 | +0.00877 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01480 | +0.01462 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01252 | +0.01170 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01848 | +0.01754 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01171 | +0.01170 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00873 | +0.00877 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00905 | +0.00877 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00873 | +0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0968 | – | backward_elimination 0.0144, best_party 0.0038, cost_aware 0.0097, diversity_selection 0.0086, dynamic_selection 0.0137, equal_weights 0.0280, exhaustive_selection 0.0048, forward_selection 0.0036, learned_weights 0.0222, stacking 0.0202, threshold 0.0527, top_k 0.0038 | 20480 | – |
| 2 | – | – | 0.0850 | – | backward_elimination 0.0151, best_party 0.0128, cost_aware 0.0132, diversity_selection 0.0083, dynamic_selection 0.0114, equal_weights 0.0081, exhaustive_selection 0.0048, forward_selection 0.0044, learned_weights 0.0108, stacking 0.0143, threshold 0.0126, top_k 0.0050 | 24576 | – |
| 3 | – | – | 0.0048 | 0.0027 | – | – | – |
| 4 | – | – | 0.0118 | 0.0031 | – | 16384 | – |
| 5 | – | – | 0.0134 | 0.0032 | – | 20480 | – |
| 6 | – | – | 0.1351 | – | backward_elimination 0.0182, best_party 0.0117, cost_aware 0.0050, diversity_selection 0.0048, dynamic_selection 0.0222, equal_weights 0.0138, exhaustive_selection 0.0047, forward_selection 0.0051, learned_weights 0.0131, stacking 0.0123, threshold 0.0135, top_k 0.0049 | 307200 | – |
| 7 | – | – | 0.0033 | 0.0023 | – | – | – |
| 8 | – | – | 0.0031 | 0.0025 | – | – | – |
| 9 | – | – | 0.0134 | 0.0032 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
