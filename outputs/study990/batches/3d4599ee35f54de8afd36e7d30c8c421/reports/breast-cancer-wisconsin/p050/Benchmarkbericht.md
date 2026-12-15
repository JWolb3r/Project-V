# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94223 | 0.94737 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94223 | 0.94737 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87554 | 0.88596 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94223 | 0.94737 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94223 | 0.94737 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90478 | 0.91228 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88573 | 0.89474 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88690 | 0.89474 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88690 | 0.89474 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88573 | 0.89474 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87686 | 0.88596 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86520 | 0.87719 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88573 | 0.89474 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88573 | 0.89474 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88690 | 0.89474 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88690 | 0.89474 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88690 | 0.89474 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88573 | 0.89474 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88690 | 0.89474 |
| 8 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.00909 | +0.00877 |
| 1 | best_party | 3 | paired | +0.01763 | +0.01754 |
| 1 | cost_aware | 3 | paired | +0.01763 | +0.01754 |
| 1 | diversity_selection | 3 | paired | +0.00909 | +0.00877 |
| 1 | dynamic_selection | 3 | paired | +0.03688 | +0.03509 |
| 1 | equal_weights | 3 | paired | -0.04907 | -0.04386 |
| 1 | exhaustive_selection | 3 | paired | +0.00909 | +0.00877 |
| 1 | forward_selection | 3 | paired | +0.00909 | +0.00877 |
| 1 | learned_weights | 3 | paired | +0.01763 | +0.01754 |
| 1 | stacking | 3 | paired | +0.02753 | +0.02632 |
| 1 | threshold | 3 | paired | +0.03688 | +0.03509 |
| 1 | top_k | 3 | paired | +0.01763 | +0.01754 |
| 2 | – | 9 | paired | +0.00084 | +0.00000 |
| 4 | backward_elimination | 9 | paired | +0.01894 | +0.01754 |
| 4 | best_party | 9 | paired | +0.00084 | +0.00000 |
| 4 | cost_aware | 9 | paired | +0.00084 | +0.00000 |
| 4 | diversity_selection | 9 | paired | +0.01894 | +0.01754 |
| 4 | dynamic_selection | 9 | paired | +0.00985 | +0.00877 |
| 4 | equal_weights | 9 | paired | -0.00997 | -0.00877 |
| 4 | exhaustive_selection | 9 | paired | +0.01894 | +0.01754 |
| 4 | forward_selection | 9 | paired | +0.01894 | +0.01754 |
| 4 | learned_weights | 9 | paired | +0.00084 | +0.00000 |
| 4 | stacking | 9 | paired | +0.00084 | +0.00000 |
| 4 | threshold | 9 | paired | +0.01894 | +0.01754 |
| 4 | top_k | 9 | paired | +0.01894 | +0.01754 |
| 5 | backward_elimination | 8 | paired | -0.01007 | -0.00877 |
| 5 | best_party | 8 | paired | -0.00890 | -0.00877 |
| 5 | cost_aware | 8 | paired | -0.00890 | -0.00877 |
| 5 | diversity_selection | 8 | paired | -0.01007 | -0.00877 |
| 5 | dynamic_selection | 8 | paired | -0.01894 | -0.01754 |
| 5 | equal_weights | 8 | paired | -0.03060 | -0.02632 |
| 5 | exhaustive_selection | 8 | paired | -0.01007 | -0.00877 |
| 5 | forward_selection | 8 | paired | -0.01007 | -0.00877 |
| 5 | learned_weights | 8 | paired | -0.00890 | -0.00877 |
| 5 | stacking | 8 | paired | -0.00890 | -0.00877 |
| 5 | threshold | 8 | paired | -0.00890 | -0.00877 |
| 5 | top_k | 8 | paired | -0.01007 | -0.00877 |
| 6 | – | 3 | paired | +0.01763 | +0.01754 |
| 7 | – | 8 | paired | -0.00890 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00649 | +0.00585 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00599 | +0.00585 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00599 | +0.00585 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01564 | +0.01462 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00599 | +0.00585 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00319 | +0.00292 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00319 | +0.00292 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00883 | +0.00877 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00319 | +0.00292 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00599 | +0.00585 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00319 | +0.00292 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02988 | -0.02632 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00926 | +0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1425 | – | backward_elimination 0.0219, best_party 0.0086, cost_aware 0.0356, diversity_selection 0.0120, dynamic_selection 0.0298, equal_weights 0.0168, exhaustive_selection 0.0098, forward_selection 0.0201, learned_weights 0.0166, stacking 0.0149, threshold 0.0113, top_k 0.0055 | 393216 | – |
| 2 | – | – | 0.0114 | 0.0033 | – | 16384 | – |
| 3 | – | – | 0.0041 | 0.0027 | – | – | – |
| 4 | – | – | 0.1209 | – | backward_elimination 0.0282, best_party 0.0053, cost_aware 0.0058, diversity_selection 0.0091, dynamic_selection 0.0132, equal_weights 0.0151, exhaustive_selection 0.0175, forward_selection 0.0093, learned_weights 0.0462, stacking 0.0219, threshold 0.0117, top_k 0.0101 | 24576 | – |
| 5 | – | – | 0.1308 | – | backward_elimination 0.0810, best_party 0.0250, cost_aware 0.0099, diversity_selection 0.0279, dynamic_selection 0.0095, equal_weights 0.0117, exhaustive_selection 0.0286, forward_selection 0.0102, learned_weights 0.0266, stacking 0.0248, threshold 0.0056, top_k 0.0142 | 40960 | – |
| 6 | – | – | 0.0163 | 0.0035 | – | 45056 | – |
| 7 | – | – | 0.0172 | 0.0034 | – | 16384 | – |
| 8 | – | – | 0.0033 | 0.0024 | – | – | – |
| 9 | – | – | 0.0033 | 0.0022 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
