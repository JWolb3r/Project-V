# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.98115 | 0.98246 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.98115 | 0.98246 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.98115 | 0.98246 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.98096 | 0.98246 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.99053 | 0.99123 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.94154 | 0.94737 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00020 | +0.00000 |
| 4 | backward_elimination | 6 | paired | -0.00991 | -0.00877 |
| 4 | best_party | 6 | paired | -0.00991 | -0.00877 |
| 4 | cost_aware | 6 | paired | -0.00991 | -0.00877 |
| 4 | diversity_selection | 6 | paired | -0.00991 | -0.00877 |
| 4 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 4 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 4 | exhaustive_selection | 6 | paired | -0.00991 | -0.00877 |
| 4 | forward_selection | 6 | paired | -0.00991 | -0.00877 |
| 4 | learned_weights | 6 | paired | -0.00991 | -0.00877 |
| 4 | stacking | 6 | paired | +0.00000 | +0.00000 |
| 4 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 4 | top_k | 6 | paired | -0.00991 | -0.00877 |
| 5 | backward_elimination | 1 | paired | -0.00968 | -0.00877 |
| 5 | best_party | 1 | paired | +0.00020 | +0.00000 |
| 5 | cost_aware | 1 | paired | +0.00020 | +0.00000 |
| 5 | diversity_selection | 1 | paired | -0.00968 | -0.00877 |
| 5 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 5 | equal_weights | 1 | paired | -0.00968 | -0.00877 |
| 5 | exhaustive_selection | 1 | paired | -0.00968 | -0.00877 |
| 5 | forward_selection | 1 | paired | -0.00968 | -0.00877 |
| 5 | learned_weights | 1 | paired | -0.00968 | -0.00877 |
| 5 | stacking | 1 | paired | +0.00957 | +0.00877 |
| 5 | threshold | 1 | paired | -0.00968 | -0.00877 |
| 5 | top_k | 1 | paired | -0.00968 | -0.00877 |
| 7 | backward_elimination | 3 | paired | +0.00000 | +0.00000 |
| 7 | best_party | 3 | paired | +0.00000 | +0.00000 |
| 7 | cost_aware | 3 | paired | +0.00000 | +0.00000 |
| 7 | diversity_selection | 3 | paired | +0.00991 | +0.00877 |
| 7 | dynamic_selection | 3 | paired | +0.00991 | +0.00877 |
| 7 | equal_weights | 3 | paired | +0.00991 | +0.00877 |
| 7 | exhaustive_selection | 3 | paired | +0.00000 | +0.00000 |
| 7 | forward_selection | 3 | paired | +0.00000 | +0.00000 |
| 7 | learned_weights | 3 | paired | +0.00000 | +0.00000 |
| 7 | stacking | 3 | paired | -0.01004 | -0.00877 |
| 7 | threshold | 3 | paired | +0.00991 | +0.00877 |
| 7 | top_k | 3 | paired | +0.00000 | +0.00000 |
| 8 | – | 3 | paired | +0.00000 | +0.00000 |
| 9 | – | 6 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00007 | +0.00000 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00324 | -0.00292 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00330 | +0.00292 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00323 | -0.00292 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00008 | +0.00000 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00653 | -0.00585 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00008 | +0.00000 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00653 | -0.00585 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00653 | -0.00585 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00324 | -0.00292 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00653 | -0.00585 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00653 | -0.00585 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00016 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0059 | 0.0011 | – | – | – |
| 2 | – | – | 0.0016 | 0.0019 | – | – | – |
| 3 | – | – | 0.0056 | 0.0010 | – | – | – |
| 4 | – | – | 0.0158 | – | backward_elimination 0.0024, best_party 0.0019, cost_aware 0.0018, diversity_selection 0.0017, dynamic_selection 0.0032, equal_weights 0.0033, exhaustive_selection 0.0018, forward_selection 0.0017, learned_weights 0.0031, stacking 0.0033, threshold 0.0034, top_k 0.0018 | – | – |
| 5 | – | – | 0.0148 | – | backward_elimination 0.0035, best_party 0.0019, cost_aware 0.0017, diversity_selection 0.0034, dynamic_selection 0.0034, equal_weights 0.0037, exhaustive_selection 0.0037, forward_selection 0.0033, learned_weights 0.0033, stacking 0.0033, threshold 0.0031, top_k 0.0032 | – | – |
| 6 | – | – | 0.0067 | 0.0012 | – | – | – |
| 7 | – | – | 0.0148 | – | backward_elimination 0.0020, best_party 0.0017, cost_aware 0.0017, diversity_selection 0.0033, dynamic_selection 0.0034, equal_weights 0.0034, exhaustive_selection 0.0019, forward_selection 0.0018, learned_weights 0.0031, stacking 0.0032, threshold 0.0033, top_k 0.0018 | – | – |
| 8 | – | – | 0.0015 | 0.0018 | – | – | – |
| 9 | – | – | 0.0015 | 0.0019 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
