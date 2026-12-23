# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88446 | 0.89474 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91475 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91475 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88446 | 0.89474 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88446 | 0.89474 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88308 | 0.89474 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89347 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89347 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90478 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87807 | 0.88596 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 8 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95213 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | +0.01057 | +0.00877 |
| 2 | – | 7 | paired | -0.01134 | -0.00877 |
| 4 | backward_elimination | 8 | paired | +0.01057 | +0.00877 |
| 4 | best_party | 8 | paired | +0.01057 | +0.00877 |
| 4 | cost_aware | 8 | paired | +0.01057 | +0.00877 |
| 4 | diversity_selection | 8 | paired | +0.01057 | +0.00877 |
| 4 | dynamic_selection | 8 | paired | +0.00907 | +0.00877 |
| 4 | equal_weights | 8 | paired | +0.00000 | +0.00000 |
| 4 | exhaustive_selection | 8 | paired | +0.01057 | +0.00877 |
| 4 | forward_selection | 8 | paired | +0.01057 | +0.00877 |
| 4 | learned_weights | 8 | paired | +0.01057 | +0.00877 |
| 4 | stacking | 8 | paired | +0.00907 | +0.00877 |
| 4 | threshold | 8 | paired | +0.00000 | +0.00000 |
| 4 | top_k | 8 | paired | +0.01057 | +0.00877 |
| 5 | backward_elimination | 7 | paired | +0.00897 | +0.00877 |
| 5 | best_party | 7 | paired | -0.01134 | -0.00877 |
| 5 | cost_aware | 7 | paired | -0.01134 | -0.00877 |
| 5 | diversity_selection | 7 | paired | +0.00897 | +0.00877 |
| 5 | dynamic_selection | 7 | paired | -0.01273 | -0.00877 |
| 5 | equal_weights | 7 | paired | +0.00897 | +0.00877 |
| 5 | exhaustive_selection | 7 | paired | +0.00897 | +0.00877 |
| 5 | forward_selection | 7 | paired | +0.00897 | +0.00877 |
| 5 | learned_weights | 7 | paired | -0.00234 | +0.00000 |
| 5 | stacking | 7 | paired | -0.00234 | +0.00000 |
| 5 | threshold | 7 | paired | +0.00897 | +0.00877 |
| 5 | top_k | 7 | paired | +0.00897 | +0.00877 |
| 6 | – | 3 | paired | -0.04653 | -0.04386 |
| 9 | backward_elimination | 3 | paired | +0.02753 | +0.02632 |
| 9 | best_party | 3 | paired | +0.02753 | +0.02632 |
| 9 | cost_aware | 3 | paired | +0.02753 | +0.02632 |
| 9 | diversity_selection | 3 | paired | +0.02753 | +0.02632 |
| 9 | dynamic_selection | 3 | paired | +0.02753 | +0.02632 |
| 9 | equal_weights | 3 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 3 | paired | +0.02753 | +0.02632 |
| 9 | forward_selection | 3 | paired | +0.02753 | +0.02632 |
| 9 | learned_weights | 3 | paired | +0.02753 | +0.02632 |
| 9 | stacking | 3 | paired | +0.02753 | +0.02632 |
| 9 | threshold | 3 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 3 | paired | +0.02753 | +0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01569 | +0.01462 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00892 | +0.00877 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01569 | +0.01462 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01569 | +0.01462 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01192 | +0.01170 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00892 | +0.00877 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00299 | +0.00292 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01142 | +0.01170 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00796 | +0.00877 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00299 | +0.00292 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01569 | +0.01462 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01577 | -0.01462 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01569 | +0.01462 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0190 | 0.0036 | – | 16384 | – |
| 2 | – | – | 0.0283 | 0.0033 | – | 0 | – |
| 3 | – | – | 0.0067 | 0.0035 | – | – | – |
| 4 | – | – | 0.1372 | – | backward_elimination 0.0046, best_party 0.0114, cost_aware 0.0035, diversity_selection 0.0200, dynamic_selection 0.0117, equal_weights 0.0116, exhaustive_selection 0.0149, forward_selection 0.0061, learned_weights 0.0128, stacking 0.0147, threshold 0.0112, top_k 0.0131 | 24576 | – |
| 5 | – | – | 0.0693 | – | backward_elimination 0.0144, best_party 0.0037, cost_aware 0.0035, diversity_selection 0.0191, dynamic_selection 0.0058, equal_weights 0.0059, exhaustive_selection 0.0155, forward_selection 0.0092, learned_weights 0.0084, stacking 0.0098, threshold 0.0133, top_k 0.0111 | 20480 | – |
| 6 | – | – | 0.0188 | 0.0034 | – | 20480 | – |
| 7 | – | – | 0.0062 | 0.0036 | – | – | – |
| 8 | – | – | 0.0044 | 0.0047 | – | – | – |
| 9 | – | – | 0.1046 | – | backward_elimination 0.0539, best_party 0.0062, cost_aware 0.0057, diversity_selection 0.0056, dynamic_selection 0.0200, equal_weights 0.0112, exhaustive_selection 0.0074, forward_selection 0.0051, learned_weights 0.0061, stacking 0.0126, threshold 0.0290, top_k 0.0034 | 315392 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
