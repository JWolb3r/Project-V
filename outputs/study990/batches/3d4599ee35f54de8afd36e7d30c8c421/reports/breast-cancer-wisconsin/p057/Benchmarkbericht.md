# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91383 | 0.92105 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90575 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90575 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91475 | 0.92105 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91284 | 0.92105 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92297 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91383 | 0.92105 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91383 | 0.92105 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92382 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91475 | 0.92105 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92297 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91383 | 0.92105 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86184 | 0.87719 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90575 | 0.91228 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89347 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91176 | 0.92105 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91176 | 0.92105 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90256 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90372 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89347 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89347 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90256 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93221 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91284 | 0.92105 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89347 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89347 | 0.90351 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.84410 | 0.85965 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 8 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90747 | 0.91228 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92382 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92382 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90747 | 0.91228 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93435 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92382 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93369 | 0.93860 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.00092 | +0.00000 |
| 1 | best_party | 8 | paired | -0.00899 | -0.00877 |
| 1 | cost_aware | 8 | paired | -0.00899 | -0.00877 |
| 1 | diversity_selection | 8 | paired | +0.00000 | +0.00000 |
| 1 | dynamic_selection | 8 | paired | -0.00191 | +0.00000 |
| 1 | equal_weights | 8 | paired | +0.00822 | +0.00877 |
| 1 | exhaustive_selection | 8 | paired | -0.00092 | +0.00000 |
| 1 | forward_selection | 8 | paired | -0.00092 | +0.00000 |
| 1 | learned_weights | 8 | paired | +0.00907 | +0.00877 |
| 1 | stacking | 8 | paired | +0.00000 | +0.00000 |
| 1 | threshold | 8 | paired | +0.00822 | +0.00877 |
| 1 | top_k | 8 | paired | -0.00092 | +0.00000 |
| 2 | – | 4 | paired | -0.06276 | -0.05263 |
| 3 | – | 8 | paired | -0.00899 | -0.00877 |
| 5 | backward_elimination | 7 | paired | -0.00234 | +0.00000 |
| 5 | best_party | 7 | paired | +0.01595 | +0.01754 |
| 5 | cost_aware | 7 | paired | +0.01595 | +0.01754 |
| 5 | diversity_selection | 7 | paired | +0.00676 | +0.00877 |
| 5 | dynamic_selection | 7 | paired | +0.00791 | +0.00877 |
| 5 | equal_weights | 7 | paired | -0.00234 | +0.00000 |
| 5 | exhaustive_selection | 7 | paired | -0.00234 | +0.00000 |
| 5 | forward_selection | 7 | paired | +0.00676 | +0.00877 |
| 5 | learned_weights | 7 | paired | +0.03640 | +0.03509 |
| 5 | stacking | 7 | paired | +0.01703 | +0.01754 |
| 5 | threshold | 7 | paired | -0.00234 | +0.00000 |
| 5 | top_k | 7 | paired | -0.00234 | +0.00000 |
| 6 | – | 7 | paired | -0.05170 | -0.04386 |
| 9 | backward_elimination | 4 | paired | +0.00909 | +0.00877 |
| 9 | best_party | 4 | paired | -0.01714 | -0.01754 |
| 9 | cost_aware | 4 | paired | +0.00909 | +0.00877 |
| 9 | diversity_selection | 4 | paired | +0.00909 | +0.00877 |
| 9 | dynamic_selection | 4 | paired | -0.00078 | +0.00000 |
| 9 | equal_weights | 4 | paired | -0.00078 | +0.00000 |
| 9 | exhaustive_selection | 4 | paired | +0.00909 | +0.00877 |
| 9 | forward_selection | 4 | paired | +0.00909 | +0.00877 |
| 9 | learned_weights | 4 | paired | -0.01714 | -0.01754 |
| 9 | stacking | 4 | paired | +0.00974 | +0.00877 |
| 9 | threshold | 4 | paired | -0.00078 | +0.00000 |
| 9 | top_k | 4 | paired | +0.00909 | +0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00195 | +0.00292 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00174 | +0.00292 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04115 | -0.03509 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00535 | +0.00585 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00498 | +0.00585 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00195 | +0.00292 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00170 | +0.00292 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00528 | +0.00585 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00195 | +0.00292 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00893 | +0.00877 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00945 | +0.00877 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00339 | -0.00292 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00170 | +0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3490 | – | backward_elimination 0.0067, best_party 0.0036, cost_aware 0.0035, diversity_selection 0.0105, dynamic_selection 0.0173, equal_weights 0.0401, exhaustive_selection 0.0054, forward_selection 0.0148, learned_weights 0.0163, stacking 0.0484, threshold 0.0396, top_k 0.0204 | 24576 | – |
| 2 | – | – | 0.0193 | 0.0046 | – | 20480 | – |
| 3 | – | – | 0.0167 | 0.0046 | – | 90112 | – |
| 4 | – | – | 0.0056 | 0.0040 | – | – | – |
| 5 | – | – | 0.2279 | – | backward_elimination 0.0262, best_party 0.0037, cost_aware 0.0036, diversity_selection 0.0109, dynamic_selection 0.0210, equal_weights 0.0229, exhaustive_selection 0.0169, forward_selection 0.0089, learned_weights 0.0143, stacking 0.0436, threshold 0.0665, top_k 0.0161 | 20480 | – |
| 6 | – | – | 0.0221 | 0.0043 | – | 24576 | – |
| 7 | – | – | 0.0060 | 0.0043 | – | – | – |
| 8 | – | – | 0.0044 | 0.0035 | – | – | – |
| 9 | – | – | 0.2739 | – | backward_elimination 0.0055, best_party 0.0034, cost_aware 0.0057, diversity_selection 0.0229, dynamic_selection 0.0263, equal_weights 0.0235, exhaustive_selection 0.0258, forward_selection 0.0091, learned_weights 0.0185, stacking 0.0384, threshold 0.0196, top_k 0.0097 | 569344 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
