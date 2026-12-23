# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88573 | 0.89474 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88573 | 0.89474 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88573 | 0.89474 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.90372 | 0.91228 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88446 | 0.89474 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88308 | 0.89474 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91475 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91559 | 0.92105 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91559 | 0.92105 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91559 | 0.92105 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 8 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.01007 | -0.00877 |
| 3 | backward_elimination | 7 | paired | +0.00897 | +0.00877 |
| 3 | best_party | 7 | paired | -0.01007 | -0.00877 |
| 3 | cost_aware | 7 | paired | -0.01007 | -0.00877 |
| 3 | diversity_selection | 7 | paired | +0.00897 | +0.00877 |
| 3 | dynamic_selection | 7 | paired | +0.00791 | +0.00877 |
| 3 | equal_weights | 7 | paired | +0.00897 | +0.00877 |
| 3 | exhaustive_selection | 7 | paired | +0.00897 | +0.00877 |
| 3 | forward_selection | 7 | paired | +0.00897 | +0.00877 |
| 3 | learned_weights | 7 | paired | -0.01134 | -0.00877 |
| 3 | stacking | 7 | paired | -0.01273 | -0.00877 |
| 3 | threshold | 7 | paired | +0.00897 | +0.00877 |
| 3 | top_k | 7 | paired | +0.00897 | +0.00877 |
| 4 | backward_elimination | 8 | paired | +0.01894 | +0.01754 |
| 4 | best_party | 8 | paired | +0.01894 | +0.01754 |
| 4 | cost_aware | 8 | paired | +0.01894 | +0.01754 |
| 4 | diversity_selection | 8 | paired | +0.01894 | +0.01754 |
| 4 | dynamic_selection | 8 | paired | +0.00000 | +0.00000 |
| 4 | equal_weights | 8 | paired | +0.00907 | +0.00877 |
| 4 | exhaustive_selection | 8 | paired | +0.01894 | +0.01754 |
| 4 | forward_selection | 8 | paired | +0.01894 | +0.01754 |
| 4 | learned_weights | 8 | paired | +0.01894 | +0.01754 |
| 4 | stacking | 8 | paired | +0.01894 | +0.01754 |
| 4 | threshold | 8 | paired | +0.00907 | +0.00877 |
| 4 | top_k | 8 | paired | +0.01894 | +0.01754 |
| 5 | backward_elimination | 2 | paired | +0.00072 | +0.00000 |
| 5 | best_party | 2 | paired | +0.00072 | +0.00000 |
| 5 | cost_aware | 2 | paired | +0.00072 | +0.00000 |
| 5 | diversity_selection | 2 | paired | +0.00072 | +0.00000 |
| 5 | dynamic_selection | 2 | paired | -0.00901 | -0.00877 |
| 5 | equal_weights | 2 | paired | +0.00000 | +0.00000 |
| 5 | exhaustive_selection | 2 | paired | +0.00072 | +0.00000 |
| 5 | forward_selection | 2 | paired | +0.00072 | +0.00000 |
| 5 | learned_weights | 2 | paired | -0.00901 | -0.00877 |
| 5 | stacking | 2 | paired | -0.00901 | -0.00877 |
| 5 | threshold | 2 | paired | +0.00000 | +0.00000 |
| 5 | top_k | 2 | paired | +0.00072 | +0.00000 |
| 6 | – | 2 | paired | +0.00838 | +0.00877 |
| 9 | – | 8 | paired | +0.01894 | +0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00047 | +0.00000 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00954 | +0.00877 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00037 | -0.00000 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00575 | +0.00585 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00320 | +0.00292 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00954 | +0.00877 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00954 | +0.00877 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00320 | +0.00292 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00954 | +0.00877 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00093 | +0.00000 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00602 | +0.00585 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00602 | +0.00585 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00954 | +0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0134 | 0.0045 | – | 16384 | – |
| 2 | – | – | 0.0041 | 0.0030 | – | – | – |
| 3 | – | – | 0.0686 | – | backward_elimination 0.0142, best_party 0.0040, cost_aware 0.0049, diversity_selection 0.0100, dynamic_selection 0.0101, equal_weights 0.0084, exhaustive_selection 0.0060, forward_selection 0.0099, learned_weights 0.0145, stacking 0.0167, threshold 0.0064, top_k 0.0090 | 20480 | – |
| 4 | – | – | 0.0789 | – | backward_elimination 0.0089, best_party 0.0163, cost_aware 0.0051, diversity_selection 0.0048, dynamic_selection 0.0118, equal_weights 0.0086, exhaustive_selection 0.0095, forward_selection 0.0055, learned_weights 0.0113, stacking 0.0082, threshold 0.0121, top_k 0.0132 | 24576 | – |
| 5 | – | – | 0.0698 | – | backward_elimination 0.0084, best_party 0.0069, cost_aware 0.0064, diversity_selection 0.0065, dynamic_selection 0.0126, equal_weights 0.0177, exhaustive_selection 0.0067, forward_selection 0.0044, learned_weights 0.0083, stacking 0.0108, threshold 0.0085, top_k 0.0051 | 339968 | – |
| 6 | – | – | 0.0256 | 0.0052 | – | 20480 | – |
| 7 | – | – | 0.0037 | 0.0028 | – | – | – |
| 8 | – | – | 0.0106 | 0.0040 | – | – | – |
| 9 | – | – | 0.0174 | 0.0047 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
