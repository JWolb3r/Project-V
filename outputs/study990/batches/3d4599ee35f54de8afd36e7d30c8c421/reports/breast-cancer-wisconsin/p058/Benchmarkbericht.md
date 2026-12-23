# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89347 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.91176 | 0.92105 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.91176 | 0.92105 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90256 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90372 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89347 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89347 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90256 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93221 | 0.93860 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.91284 | 0.92105 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89347 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89347 | 0.90351 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90575 | 0.91228 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.91383 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90575 | 0.91228 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90575 | 0.91228 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.91475 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.91284 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92297 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.91383 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.91383 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.91475 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92297 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.91383 | 0.92105 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84410 | 0.85965 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90747 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90747 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86184 | 0.87719 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.00234 | +0.00000 |
| 1 | best_party | 7 | paired | +0.01595 | +0.01754 |
| 1 | cost_aware | 7 | paired | +0.01595 | +0.01754 |
| 1 | diversity_selection | 7 | paired | +0.00676 | +0.00877 |
| 1 | dynamic_selection | 7 | paired | +0.00791 | +0.00877 |
| 1 | equal_weights | 7 | paired | -0.00234 | +0.00000 |
| 1 | exhaustive_selection | 7 | paired | -0.00234 | +0.00000 |
| 1 | forward_selection | 7 | paired | +0.00676 | +0.00877 |
| 1 | learned_weights | 7 | paired | +0.03640 | +0.03509 |
| 1 | stacking | 7 | paired | +0.01703 | +0.01754 |
| 1 | threshold | 7 | paired | -0.00234 | +0.00000 |
| 1 | top_k | 7 | paired | -0.00234 | +0.00000 |
| 2 | – | 9 | paired | -0.00899 | -0.00877 |
| 4 | backward_elimination | 9 | paired | -0.00092 | +0.00000 |
| 4 | best_party | 9 | paired | -0.00899 | -0.00877 |
| 4 | cost_aware | 9 | paired | -0.00899 | -0.00877 |
| 4 | diversity_selection | 9 | paired | +0.00000 | +0.00000 |
| 4 | dynamic_selection | 9 | paired | -0.00191 | +0.00000 |
| 4 | equal_weights | 9 | paired | +0.00822 | +0.00877 |
| 4 | exhaustive_selection | 9 | paired | -0.00092 | +0.00000 |
| 4 | forward_selection | 9 | paired | -0.00092 | +0.00000 |
| 4 | learned_weights | 9 | paired | +0.00907 | +0.00877 |
| 4 | stacking | 9 | paired | +0.00000 | +0.00000 |
| 4 | threshold | 9 | paired | +0.00822 | +0.00877 |
| 4 | top_k | 9 | paired | -0.00092 | +0.00000 |
| 5 | – | 7 | paired | -0.05170 | -0.04386 |
| 6 | backward_elimination | 3 | paired | +0.00909 | +0.00877 |
| 6 | best_party | 3 | paired | -0.01714 | -0.01754 |
| 6 | cost_aware | 3 | paired | +0.00909 | +0.00877 |
| 6 | diversity_selection | 3 | paired | +0.00909 | +0.00877 |
| 6 | dynamic_selection | 3 | paired | -0.00078 | +0.00000 |
| 6 | equal_weights | 3 | paired | -0.00078 | +0.00000 |
| 6 | exhaustive_selection | 3 | paired | +0.00909 | +0.00877 |
| 6 | forward_selection | 3 | paired | +0.00909 | +0.00877 |
| 6 | learned_weights | 3 | paired | -0.01714 | -0.01754 |
| 6 | stacking | 3 | paired | +0.00974 | +0.00877 |
| 6 | threshold | 3 | paired | -0.00078 | +0.00000 |
| 6 | top_k | 3 | paired | +0.00909 | +0.00877 |
| 8 | – | 3 | paired | -0.06276 | -0.05263 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00528 | +0.00585 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00535 | +0.00585 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00498 | +0.00585 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00893 | +0.00877 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00170 | +0.00292 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00174 | +0.00292 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00195 | +0.00292 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04115 | -0.03509 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00339 | -0.00292 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00945 | +0.00877 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00170 | +0.00292 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00195 | +0.00292 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00195 | +0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1953 | – | backward_elimination 0.0152, best_party 0.0064, cost_aware 0.0107, diversity_selection 0.0102, dynamic_selection 0.0218, equal_weights 0.0190, exhaustive_selection 0.0186, forward_selection 0.0148, learned_weights 0.0183, stacking 0.0124, threshold 0.0131, top_k 0.0186 | 20480 | – |
| 2 | – | – | 0.0157 | 0.0032 | – | 16384 | – |
| 3 | – | – | 0.0040 | 0.0028 | – | – | – |
| 4 | – | – | 0.3564 | – | backward_elimination 0.0087, best_party 0.0047, cost_aware 0.0050, diversity_selection 0.0115, dynamic_selection 0.0187, equal_weights 0.0389, exhaustive_selection 0.0092, forward_selection 0.0285, learned_weights 0.0259, stacking 0.0173, threshold 0.0163, top_k 0.0109 | 24576 | – |
| 5 | – | – | 0.0162 | 0.0033 | – | 16384 | – |
| 6 | – | – | 0.2826 | – | backward_elimination 0.0091, best_party 0.0046, cost_aware 0.0088, diversity_selection 0.0080, dynamic_selection 0.0224, equal_weights 0.0325, exhaustive_selection 0.0110, forward_selection 0.0083, learned_weights 0.0267, stacking 0.0313, threshold 0.0224, top_k 0.0058 | 307200 | – |
| 7 | – | – | 0.0034 | 0.0027 | – | – | – |
| 8 | – | – | 0.0141 | 0.0035 | – | 20480 | – |
| 9 | – | – | 0.0033 | 0.0025 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
