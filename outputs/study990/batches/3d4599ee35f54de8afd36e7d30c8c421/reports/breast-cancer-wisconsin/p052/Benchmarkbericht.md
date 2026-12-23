# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90575 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90575 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90575 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90575 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90575 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91475 | 0.92105 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90575 | 0.91228 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.90351 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.90351 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90575 | 0.91228 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90372 | 0.91228 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89468 | 0.90351 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93137 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89468 | 0.90351 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93495 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.90351 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 8 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78523 | 0.81579 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00899 | -0.00877 |
| 1 | best_party | 9 | paired | -0.00899 | -0.00877 |
| 1 | cost_aware | 9 | paired | -0.00899 | -0.00877 |
| 1 | diversity_selection | 9 | paired | +0.00985 | +0.00877 |
| 1 | dynamic_selection | 9 | paired | -0.00092 | +0.00000 |
| 1 | equal_weights | 9 | paired | -0.00092 | +0.00000 |
| 1 | exhaustive_selection | 9 | paired | -0.00899 | -0.00877 |
| 1 | forward_selection | 9 | paired | -0.00899 | -0.00877 |
| 1 | learned_weights | 9 | paired | +0.00000 | +0.00000 |
| 1 | stacking | 9 | paired | +0.00907 | +0.00877 |
| 1 | threshold | 9 | paired | +0.00907 | +0.00877 |
| 1 | top_k | 9 | paired | -0.00899 | -0.00877 |
| 2 | – | 3 | paired | -0.01983 | -0.01754 |
| 4 | backward_elimination | 7 | paired | +0.00897 | +0.00877 |
| 4 | best_party | 7 | paired | +0.00103 | +0.00000 |
| 4 | cost_aware | 7 | paired | +0.00103 | +0.00000 |
| 4 | diversity_selection | 7 | paired | +0.00995 | +0.00877 |
| 4 | dynamic_selection | 7 | paired | +0.00791 | +0.00877 |
| 4 | equal_weights | 7 | paired | -0.00112 | +0.00000 |
| 4 | exhaustive_selection | 7 | paired | +0.00897 | +0.00877 |
| 4 | forward_selection | 7 | paired | +0.00897 | +0.00877 |
| 4 | learned_weights | 7 | paired | +0.04573 | +0.04386 |
| 4 | stacking | 7 | paired | +0.03556 | +0.03509 |
| 4 | threshold | 7 | paired | -0.00112 | +0.00000 |
| 4 | top_k | 7 | paired | +0.00897 | +0.00877 |
| 5 | backward_elimination | 3 | paired | +0.03688 | +0.03509 |
| 5 | best_party | 3 | paired | +0.01034 | +0.00877 |
| 5 | cost_aware | 3 | paired | +0.03688 | +0.03509 |
| 5 | diversity_selection | 3 | paired | +0.00909 | +0.00877 |
| 5 | dynamic_selection | 3 | paired | +0.01826 | +0.01754 |
| 5 | equal_weights | 3 | paired | +0.01826 | +0.01754 |
| 5 | exhaustive_selection | 3 | paired | +0.03688 | +0.03509 |
| 5 | forward_selection | 3 | paired | +0.03688 | +0.03509 |
| 5 | learned_weights | 3 | paired | +0.02753 | +0.02632 |
| 5 | stacking | 3 | paired | +0.01826 | +0.01754 |
| 5 | threshold | 3 | paired | +0.01826 | +0.01754 |
| 5 | top_k | 3 | paired | +0.03688 | +0.03509 |
| 6 | – | 7 | paired | +0.00103 | +0.00000 |
| 8 | – | 9 | paired | -0.12951 | -0.10526 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00079 | +0.00000 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00541 | +0.00585 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00842 | +0.00877 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01229 | +0.01170 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02442 | +0.02339 |
| naive_bayes | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02097 | +0.02047 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00874 | +0.00877 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01229 | +0.01170 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04944 | -0.04094 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01229 | +0.01170 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01229 | +0.01170 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00964 | +0.00877 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00963 | +0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2329 | – | backward_elimination 0.0044, best_party 0.0050, cost_aware 0.0058, diversity_selection 0.0067, dynamic_selection 0.0174, equal_weights 0.0574, exhaustive_selection 0.0048, forward_selection 0.0088, learned_weights 0.0269, stacking 0.0250, threshold 0.0152, top_k 0.0117 | 24576 | – |
| 2 | – | – | 0.0194 | 0.0033 | – | 20480 | – |
| 3 | – | – | 0.0048 | 0.0034 | – | – | – |
| 4 | – | – | 0.3874 | – | backward_elimination 0.0114, best_party 0.0033, cost_aware 0.0034, diversity_selection 0.0151, dynamic_selection 0.0328, equal_weights 0.0455, exhaustive_selection 0.0057, forward_selection 0.0059, learned_weights 0.0220, stacking 0.0520, threshold 0.0119, top_k 0.0118 | 282624 | – |
| 5 | – | – | 0.1906 | – | backward_elimination 0.0059, best_party 0.0038, cost_aware 0.0158, diversity_selection 0.0212, dynamic_selection 0.0522, equal_weights 0.0455, exhaustive_selection 0.0069, forward_selection 0.0064, learned_weights 0.0226, stacking 0.0216, threshold 0.0101, top_k 0.0106 | 266240 | – |
| 6 | – | – | 0.0125 | 0.0036 | – | 16384 | – |
| 7 | – | – | 0.0032 | 0.0024 | – | – | – |
| 8 | – | – | 0.0175 | 0.0036 | – | 16384 | – |
| 9 | – | – | 0.0032 | 0.0024 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
