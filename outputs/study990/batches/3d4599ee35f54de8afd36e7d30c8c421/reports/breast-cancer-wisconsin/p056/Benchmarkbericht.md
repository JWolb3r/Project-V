# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.91475 | 0.92105 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.91475 | 0.92105 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.91559 | 0.92105 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89468 | 0.90351 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89468 | 0.90351 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89468 | 0.90351 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 8 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87919 | 0.88596 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.00078 | +0.00000 |
| 1 | best_party | 4 | paired | +0.01826 | +0.01754 |
| 1 | cost_aware | 4 | paired | +0.01826 | +0.01754 |
| 1 | diversity_selection | 4 | paired | +0.01763 | +0.01754 |
| 1 | dynamic_selection | 4 | paired | -0.00078 | +0.00000 |
| 1 | equal_weights | 4 | paired | -0.00985 | -0.00877 |
| 1 | exhaustive_selection | 4 | paired | +0.01763 | +0.01754 |
| 1 | forward_selection | 4 | paired | +0.01763 | +0.01754 |
| 1 | learned_weights | 4 | paired | +0.02753 | +0.02632 |
| 1 | stacking | 4 | paired | -0.00078 | +0.00000 |
| 1 | threshold | 4 | paired | -0.00985 | -0.00877 |
| 1 | top_k | 4 | paired | +0.01826 | +0.01754 |
| 2 | backward_elimination | 8 | paired | +0.01894 | +0.01754 |
| 2 | best_party | 8 | paired | -0.00092 | +0.00000 |
| 2 | cost_aware | 8 | paired | -0.00092 | +0.00000 |
| 2 | diversity_selection | 8 | paired | +0.01894 | +0.01754 |
| 2 | dynamic_selection | 8 | paired | +0.00907 | +0.00877 |
| 2 | equal_weights | 8 | paired | -0.00092 | +0.00000 |
| 2 | exhaustive_selection | 8 | paired | +0.01894 | +0.01754 |
| 2 | forward_selection | 8 | paired | +0.01894 | +0.01754 |
| 2 | learned_weights | 8 | paired | +0.00907 | +0.00877 |
| 2 | stacking | 8 | paired | +0.00084 | +0.00000 |
| 2 | threshold | 8 | paired | -0.00092 | +0.00000 |
| 2 | top_k | 8 | paired | +0.01894 | +0.01754 |
| 3 | – | 7 | paired | +0.02802 | +0.02632 |
| 5 | – | 8 | paired | -0.00092 | +0.00000 |
| 6 | backward_elimination | 7 | paired | +0.00000 | +0.00000 |
| 6 | best_party | 7 | paired | +0.00000 | +0.00000 |
| 6 | cost_aware | 7 | paired | +0.00000 | +0.00000 |
| 6 | diversity_selection | 7 | paired | -0.00112 | +0.00000 |
| 6 | dynamic_selection | 7 | paired | -0.00112 | +0.00000 |
| 6 | equal_weights | 7 | paired | +0.00897 | +0.00877 |
| 6 | exhaustive_selection | 7 | paired | +0.00000 | +0.00000 |
| 6 | forward_selection | 7 | paired | +0.00000 | +0.00000 |
| 6 | learned_weights | 7 | paired | +0.03789 | +0.03509 |
| 6 | stacking | 7 | paired | -0.00112 | +0.00000 |
| 6 | threshold | 7 | paired | +0.00897 | +0.00877 |
| 6 | top_k | 7 | paired | +0.00000 | +0.00000 |
| 9 | – | 4 | paired | -0.04542 | -0.04386 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00035 | +0.00000 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01182 | +0.01170 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01219 | +0.01170 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00578 | +0.00585 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01240 | +0.01170 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00239 | +0.00292 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00060 | -0.00000 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00578 | +0.00585 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00610 | -0.00585 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01219 | +0.01170 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00060 | -0.00000 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00605 | +0.00585 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02483 | +0.02339 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2436 | – | backward_elimination 0.0115, best_party 0.0037, cost_aware 0.0062, diversity_selection 0.0217, dynamic_selection 0.0198, equal_weights 0.0255, exhaustive_selection 0.0069, forward_selection 0.0081, learned_weights 0.0123, stacking 0.0273, threshold 0.1021, top_k 0.0111 | 311296 | – |
| 2 | – | – | 0.1905 | – | backward_elimination 0.0100, best_party 0.0065, cost_aware 0.0057, diversity_selection 0.0093, dynamic_selection 0.0322, equal_weights 0.0202, exhaustive_selection 0.0084, forward_selection 0.0110, learned_weights 0.0306, stacking 0.0188, threshold 0.0184, top_k 0.0098 | 24576 | – |
| 3 | – | – | 0.0122 | 0.0033 | – | 16384 | – |
| 4 | – | – | 0.0051 | 0.0026 | – | – | – |
| 5 | – | – | 0.0127 | 0.0033 | – | 16384 | – |
| 6 | – | – | 0.1860 | – | backward_elimination 0.0058, best_party 0.0052, cost_aware 0.0054, diversity_selection 0.0614, dynamic_selection 0.0193, equal_weights 0.0225, exhaustive_selection 0.0081, forward_selection 0.0034, learned_weights 0.0297, stacking 0.0218, threshold 0.0218, top_k 0.0056 | 20480 | – |
| 7 | – | – | 0.0035 | 0.0026 | – | – | – |
| 8 | – | – | 0.0033 | 0.0023 | – | – | – |
| 9 | – | – | 0.0158 | 0.0032 | – | 4096 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
