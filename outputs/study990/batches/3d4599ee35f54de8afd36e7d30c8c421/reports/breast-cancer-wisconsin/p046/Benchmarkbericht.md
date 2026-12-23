# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87686 | 0.88596 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87686 | 0.88596 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90372 | 0.91228 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88690 | 0.89474 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90372 | 0.91228 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91559 | 0.92105 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87686 | 0.88596 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91475 | 0.92105 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | +0.02697 | +0.02632 |
| 2 | backward_elimination | 8 | paired | +0.00000 | +0.00000 |
| 2 | best_party | 8 | paired | -0.01894 | -0.01754 |
| 2 | cost_aware | 8 | paired | -0.01894 | -0.01754 |
| 2 | diversity_selection | 8 | paired | +0.00000 | +0.00000 |
| 2 | dynamic_selection | 8 | paired | +0.00791 | +0.00877 |
| 2 | equal_weights | 8 | paired | +0.00897 | +0.00877 |
| 2 | exhaustive_selection | 8 | paired | +0.00000 | +0.00000 |
| 2 | forward_selection | 8 | paired | +0.00000 | +0.00000 |
| 2 | learned_weights | 8 | paired | -0.00890 | -0.00877 |
| 2 | stacking | 8 | paired | +0.00791 | +0.00877 |
| 2 | threshold | 8 | paired | +0.00897 | +0.00877 |
| 2 | top_k | 8 | paired | +0.00000 | +0.00000 |
| 3 | backward_elimination | 4 | paired | +0.00000 | +0.00000 |
| 3 | best_party | 4 | paired | +0.00000 | +0.00000 |
| 3 | cost_aware | 4 | paired | +0.00000 | +0.00000 |
| 3 | diversity_selection | 4 | paired | +0.00000 | +0.00000 |
| 3 | dynamic_selection | 4 | paired | -0.00901 | -0.00877 |
| 3 | equal_weights | 4 | paired | +0.00000 | +0.00000 |
| 3 | exhaustive_selection | 4 | paired | +0.00000 | +0.00000 |
| 3 | forward_selection | 4 | paired | +0.00000 | +0.00000 |
| 3 | learned_weights | 4 | paired | +0.00000 | +0.00000 |
| 3 | stacking | 4 | paired | +0.00000 | +0.00000 |
| 3 | threshold | 4 | paired | +0.00000 | +0.00000 |
| 3 | top_k | 4 | paired | +0.00000 | +0.00000 |
| 5 | – | 9 | paired | +0.01823 | +0.01754 |
| 6 | – | 8 | paired | -0.01894 | -0.01754 |
| 7 | backward_elimination | 9 | paired | +0.00985 | +0.00877 |
| 7 | best_party | 9 | paired | +0.01823 | +0.01754 |
| 7 | cost_aware | 9 | paired | +0.01823 | +0.01754 |
| 7 | diversity_selection | 9 | paired | +0.00985 | +0.00877 |
| 7 | dynamic_selection | 9 | paired | +0.00000 | +0.00000 |
| 7 | equal_weights | 9 | paired | +0.00907 | +0.00877 |
| 7 | exhaustive_selection | 9 | paired | +0.00985 | +0.00877 |
| 7 | forward_selection | 9 | paired | +0.00985 | +0.00877 |
| 7 | learned_weights | 9 | paired | +0.01823 | +0.01754 |
| 7 | stacking | 9 | paired | +0.00907 | +0.00877 |
| 7 | threshold | 9 | paired | +0.00907 | +0.00877 |
| 7 | top_k | 9 | paired | +0.01823 | +0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00024 | +0.00000 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00328 | +0.00292 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00602 | +0.00585 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00328 | +0.00292 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00566 | +0.00585 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00328 | +0.00292 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00024 | +0.00000 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00328 | +0.00292 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00875 | +0.00877 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00311 | +0.00292 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00608 | +0.00585 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00602 | +0.00585 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00037 | -0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0148 | 0.0041 | – | 24576 | – |
| 2 | – | – | 0.1160 | – | backward_elimination 0.0061, best_party 0.0077, cost_aware 0.0064, diversity_selection 0.0062, dynamic_selection 0.0135, equal_weights 0.0167, exhaustive_selection 0.0096, forward_selection 0.0103, learned_weights 0.0369, stacking 0.0115, threshold 0.0126, top_k 0.0141 | 20480 | – |
| 3 | – | – | 0.2685 | – | backward_elimination 0.0080, best_party 0.0051, cost_aware 0.0068, diversity_selection 0.0063, dynamic_selection 0.0210, equal_weights 0.0101, exhaustive_selection 0.0034, forward_selection 0.0033, learned_weights 0.0174, stacking 0.0292, threshold 0.0618, top_k 0.0040 | 311296 | – |
| 4 | – | – | 0.0060 | 0.0033 | – | – | – |
| 5 | – | – | 0.0220 | 0.0036 | – | 16384 | – |
| 6 | – | – | 0.0223 | 0.0046 | – | 20480 | – |
| 7 | – | – | 0.1380 | – | backward_elimination 0.0071, best_party 0.0034, cost_aware 0.0036, diversity_selection 0.0061, dynamic_selection 0.0080, equal_weights 0.0103, exhaustive_selection 0.0092, forward_selection 0.0138, learned_weights 0.0203, stacking 0.0158, threshold 0.0184, top_k 0.0068 | 24576 | – |
| 8 | – | – | 0.0049 | 0.0033 | – | – | – |
| 9 | – | – | 0.0043 | 0.0023 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
