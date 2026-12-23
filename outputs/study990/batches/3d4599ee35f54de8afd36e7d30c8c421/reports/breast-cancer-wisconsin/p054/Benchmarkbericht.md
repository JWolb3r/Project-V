# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71581 | 0.75439 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.90351 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.90351 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87254 | 0.88596 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88798 | 0.89474 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.67264 | 0.70175 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.73201 | 0.77193 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90256 | 0.91228 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85639 | 0.86842 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86669 | 0.87719 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90256 | 0.91228 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88308 | 0.89474 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84410 | 0.85965 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90256 | 0.91228 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87686 | 0.88596 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87410 | 0.88596 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86669 | 0.87719 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88446 | 0.89474 |
| 8 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.19894 | -0.16667 |
| 2 | backward_elimination | 8 | paired | +0.05653 | +0.05263 |
| 2 | best_party | 8 | paired | -0.01792 | -0.01754 |
| 2 | cost_aware | 8 | paired | -0.01792 | -0.01754 |
| 2 | diversity_selection | 8 | paired | +0.05653 | +0.05263 |
| 2 | dynamic_selection | 8 | paired | +0.01746 | +0.01754 |
| 2 | equal_weights | 8 | paired | -0.04221 | -0.03509 |
| 2 | exhaustive_selection | 8 | paired | +0.05653 | +0.05263 |
| 2 | forward_selection | 8 | paired | +0.05653 | +0.05263 |
| 2 | learned_weights | 8 | paired | -0.00997 | -0.00877 |
| 2 | stacking | 8 | paired | +0.04716 | +0.04386 |
| 2 | threshold | 8 | paired | -0.02677 | -0.02632 |
| 2 | top_k | 8 | paired | +0.05653 | +0.05263 |
| 4 | – | 3 | paired | -0.25197 | -0.22807 |
| 5 | – | 6 | paired | -0.16380 | -0.13158 |
| 7 | backward_elimination | 6 | paired | +0.00676 | +0.00877 |
| 7 | best_party | 6 | paired | -0.03942 | -0.03509 |
| 7 | cost_aware | 6 | paired | -0.02911 | -0.02632 |
| 7 | diversity_selection | 6 | paired | +0.00676 | +0.00877 |
| 7 | dynamic_selection | 6 | paired | -0.01273 | -0.00877 |
| 7 | equal_weights | 6 | paired | -0.05170 | -0.04386 |
| 7 | exhaustive_selection | 6 | paired | +0.02802 | +0.02632 |
| 7 | forward_selection | 6 | paired | +0.00676 | +0.00877 |
| 7 | learned_weights | 6 | paired | -0.01894 | -0.01754 |
| 7 | stacking | 6 | paired | -0.02171 | -0.01754 |
| 7 | threshold | 6 | paired | -0.02911 | -0.02632 |
| 7 | top_k | 6 | paired | -0.01134 | -0.00877 |
| 9 | backward_elimination | 3 | paired | +0.00000 | +0.00000 |
| 9 | best_party | 3 | paired | +0.00760 | +0.00877 |
| 9 | cost_aware | 3 | paired | +0.00909 | +0.00877 |
| 9 | diversity_selection | 3 | paired | +0.00909 | +0.00877 |
| 9 | dynamic_selection | 3 | paired | +0.00909 | +0.00877 |
| 9 | equal_weights | 3 | paired | -0.01983 | -0.01754 |
| 9 | exhaustive_selection | 3 | paired | +0.00909 | +0.00877 |
| 9 | forward_selection | 3 | paired | +0.00909 | +0.00877 |
| 9 | learned_weights | 3 | paired | +0.02753 | +0.02632 |
| 9 | stacking | 3 | paired | +0.00000 | +0.00000 |
| 9 | threshold | 3 | paired | +0.00909 | +0.00877 |
| 9 | top_k | 3 | paired | +0.00909 | +0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00461 | +0.00585 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02110 | +0.02047 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00046 | -0.00000 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20490 | -0.17544 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03121 | +0.02924 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01658 | -0.01462 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02413 | +0.02339 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02413 | +0.02339 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01265 | -0.01170 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01809 | +0.01754 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00849 | +0.00877 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01560 | -0.01462 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03791 | -0.03216 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0175 | 0.0044 | – | 0 | – |
| 2 | – | – | 0.4515 | – | backward_elimination 0.0175, best_party 0.0059, cost_aware 0.0058, diversity_selection 0.0121, dynamic_selection 0.0151, equal_weights 0.0222, exhaustive_selection 0.0163, forward_selection 0.0151, learned_weights 0.0204, stacking 0.0201, threshold 0.0082, top_k 0.0114 | 24576 | – |
| 3 | – | – | 0.0073 | 0.0042 | – | – | – |
| 4 | – | – | 0.0164 | 0.0048 | – | 20480 | – |
| 5 | – | – | 0.0426 | 0.0051 | – | 16384 | – |
| 6 | – | – | 0.0051 | 0.0032 | – | – | – |
| 7 | – | – | 0.2152 | – | backward_elimination 0.0123, best_party 0.0048, cost_aware 0.0088, diversity_selection 0.0122, dynamic_selection 0.0248, equal_weights 0.0356, exhaustive_selection 0.0089, forward_selection 0.0120, learned_weights 0.0258, stacking 0.0187, threshold 0.0081, top_k 0.0119 | 114688 | – |
| 8 | – | – | 0.0046 | 0.0039 | – | – | – |
| 9 | – | – | 0.2561 | – | backward_elimination 0.0138, best_party 0.0034, cost_aware 0.0066, diversity_selection 0.0065, dynamic_selection 0.0200, equal_weights 0.0183, exhaustive_selection 0.0081, forward_selection 0.0088, learned_weights 0.0232, stacking 0.0265, threshold 0.0137, top_k 0.0079 | 311296 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
