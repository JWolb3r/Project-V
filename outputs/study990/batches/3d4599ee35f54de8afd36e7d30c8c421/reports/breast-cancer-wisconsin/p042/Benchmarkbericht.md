# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88573 | 0.89474 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89468 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88573 | 0.89474 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88573 | 0.89474 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89468 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88573 | 0.89474 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91475 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87554 | 0.88596 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91475 | 0.92105 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.91475 | 0.92105 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 8 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | +0.00000 | +0.00000 |
| 1 | best_party | 8 | paired | +0.00000 | +0.00000 |
| 1 | cost_aware | 8 | paired | +0.00000 | +0.00000 |
| 1 | diversity_selection | 8 | paired | -0.01007 | -0.00877 |
| 1 | dynamic_selection | 8 | paired | -0.00112 | +0.00000 |
| 1 | equal_weights | 8 | paired | -0.01007 | -0.00877 |
| 1 | exhaustive_selection | 8 | paired | +0.00000 | +0.00000 |
| 1 | forward_selection | 8 | paired | +0.00000 | +0.00000 |
| 1 | learned_weights | 8 | paired | -0.01007 | -0.00877 |
| 1 | stacking | 8 | paired | -0.00112 | +0.00000 |
| 1 | threshold | 8 | paired | -0.01007 | -0.00877 |
| 1 | top_k | 8 | paired | +0.00000 | +0.00000 |
| 3 | – | 9 | paired | +0.00000 | +0.00000 |
| 4 | backward_elimination | 2 | paired | +0.00909 | +0.00877 |
| 4 | best_party | 2 | paired | +0.00000 | +0.00000 |
| 4 | cost_aware | 2 | paired | +0.00000 | +0.00000 |
| 4 | diversity_selection | 2 | paired | +0.00000 | +0.00000 |
| 4 | dynamic_selection | 2 | paired | +0.00000 | +0.00000 |
| 4 | equal_weights | 2 | paired | +0.00909 | +0.00877 |
| 4 | exhaustive_selection | 2 | paired | +0.00000 | +0.00000 |
| 4 | forward_selection | 2 | paired | +0.00000 | +0.00000 |
| 4 | learned_weights | 2 | paired | -0.00078 | +0.00000 |
| 4 | stacking | 2 | paired | +0.00909 | +0.00877 |
| 4 | threshold | 2 | paired | +0.00909 | +0.00877 |
| 4 | top_k | 2 | paired | +0.00000 | +0.00000 |
| 5 | – | 8 | paired | -0.02027 | -0.01754 |
| 6 | – | 2 | paired | +0.00000 | +0.00000 |
| 7 | backward_elimination | 9 | paired | +0.01894 | +0.01754 |
| 7 | best_party | 9 | paired | +0.01894 | +0.01754 |
| 7 | cost_aware | 9 | paired | +0.01894 | +0.01754 |
| 7 | diversity_selection | 9 | paired | +0.01894 | +0.01754 |
| 7 | dynamic_selection | 9 | paired | +0.00000 | +0.00000 |
| 7 | equal_weights | 9 | paired | +0.02812 | +0.02632 |
| 7 | exhaustive_selection | 9 | paired | +0.01894 | +0.01754 |
| 7 | forward_selection | 9 | paired | +0.01894 | +0.01754 |
| 7 | learned_weights | 9 | paired | +0.00000 | +0.00000 |
| 7 | stacking | 9 | paired | +0.00985 | +0.00877 |
| 7 | threshold | 9 | paired | +0.02812 | +0.02632 |
| 7 | top_k | 9 | paired | +0.01894 | +0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00631 | +0.00585 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00362 | -0.00292 |
| naive_bayes | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00594 | +0.00585 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00631 | +0.00585 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00934 | +0.00877 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00296 | +0.00292 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00631 | +0.00585 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00037 | +0.00000 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00631 | +0.00585 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00676 | -0.00585 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00905 | +0.00877 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00905 | +0.00877 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00631 | +0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3206 | – | backward_elimination 0.0057, best_party 0.0058, cost_aware 0.0159, diversity_selection 0.0121, dynamic_selection 0.0121, equal_weights 0.0279, exhaustive_selection 0.0075, forward_selection 0.0224, learned_weights 0.0081, stacking 0.0254, threshold 0.0134, top_k 0.0156 | 20480 | – |
| 2 | – | – | 0.0040 | 0.0024 | – | – | – |
| 3 | – | – | 0.0152 | 0.0042 | – | 16384 | – |
| 4 | – | – | 0.1288 | – | backward_elimination 0.0119, best_party 0.0041, cost_aware 0.0033, diversity_selection 0.0068, dynamic_selection 0.0079, equal_weights 0.0078, exhaustive_selection 0.0061, forward_selection 0.0042, learned_weights 0.0116, stacking 0.0122, threshold 0.0207, top_k 0.0069 | 307200 | – |
| 5 | – | – | 0.0160 | 0.0051 | – | 16384 | – |
| 6 | – | – | 0.0160 | 0.0095 | – | 20480 | – |
| 7 | – | – | 0.1111 | – | backward_elimination 0.0050, best_party 0.0054, cost_aware 0.0051, diversity_selection 0.0088, dynamic_selection 0.0132, equal_weights 0.0147, exhaustive_selection 0.0055, forward_selection 0.0055, learned_weights 0.0222, stacking 0.0167, threshold 0.0135, top_k 0.0052 | 24576 | – |
| 8 | – | – | 0.0035 | 0.0026 | – | – | – |
| 9 | – | – | 0.0034 | 0.0023 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
