# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94154 | 0.94737 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.98115 | 0.98246 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.98115 | 0.98246 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.98115 | 0.98246 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.98096 | 0.98246 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.99053 | 0.99123 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | +0.00000 | +0.00000 |
| 4 | backward_elimination | 5 | paired | -0.00991 | -0.00877 |
| 4 | best_party | 5 | paired | -0.00991 | -0.00877 |
| 4 | cost_aware | 5 | paired | -0.00991 | -0.00877 |
| 4 | diversity_selection | 5 | paired | -0.00991 | -0.00877 |
| 4 | dynamic_selection | 5 | paired | +0.00000 | +0.00000 |
| 4 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 4 | exhaustive_selection | 5 | paired | -0.00991 | -0.00877 |
| 4 | forward_selection | 5 | paired | -0.00991 | -0.00877 |
| 4 | learned_weights | 5 | paired | -0.00991 | -0.00877 |
| 4 | stacking | 5 | paired | +0.00000 | +0.00000 |
| 4 | threshold | 5 | paired | +0.00000 | +0.00000 |
| 4 | top_k | 5 | paired | -0.00991 | -0.00877 |
| 6 | backward_elimination | 3 | paired | +0.00000 | +0.00000 |
| 6 | best_party | 3 | paired | +0.00000 | +0.00000 |
| 6 | cost_aware | 3 | paired | +0.00000 | +0.00000 |
| 6 | diversity_selection | 3 | paired | +0.00991 | +0.00877 |
| 6 | dynamic_selection | 3 | paired | +0.00991 | +0.00877 |
| 6 | equal_weights | 3 | paired | +0.00991 | +0.00877 |
| 6 | exhaustive_selection | 3 | paired | +0.00000 | +0.00000 |
| 6 | forward_selection | 3 | paired | +0.00000 | +0.00000 |
| 6 | learned_weights | 3 | paired | +0.00000 | +0.00000 |
| 6 | stacking | 3 | paired | -0.01004 | -0.00877 |
| 6 | threshold | 3 | paired | +0.00991 | +0.00877 |
| 6 | top_k | 3 | paired | +0.00000 | +0.00000 |
| 7 | – | 1 | paired | +0.00020 | +0.00000 |
| 8 | backward_elimination | 1 | paired | -0.00968 | -0.00877 |
| 8 | best_party | 1 | paired | +0.00020 | +0.00000 |
| 8 | cost_aware | 1 | paired | +0.00020 | +0.00000 |
| 8 | diversity_selection | 1 | paired | -0.00968 | -0.00877 |
| 8 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 8 | equal_weights | 1 | paired | -0.00968 | -0.00877 |
| 8 | exhaustive_selection | 1 | paired | -0.00968 | -0.00877 |
| 8 | forward_selection | 1 | paired | -0.00968 | -0.00877 |
| 8 | learned_weights | 1 | paired | -0.00968 | -0.00877 |
| 8 | stacking | 1 | paired | +0.00957 | +0.00877 |
| 8 | threshold | 1 | paired | -0.00968 | -0.00877 |
| 8 | top_k | 1 | paired | -0.00968 | -0.00877 |
| 9 | – | 3 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00323 | -0.00292 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00008 | +0.00000 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00008 | +0.00000 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00653 | -0.00585 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00016 | +0.00000 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00324 | -0.00292 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00653 | -0.00585 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00653 | -0.00585 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00324 | -0.00292 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00653 | -0.00585 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00653 | -0.00585 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00330 | +0.00292 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00007 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0058 | 0.0011 | – | – | – |
| 2 | – | – | 0.0016 | 0.0020 | – | – | – |
| 3 | – | – | 0.0057 | 0.0010 | – | – | – |
| 4 | – | – | 0.0149 | – | backward_elimination 0.0023, best_party 0.0018, cost_aware 0.0019, diversity_selection 0.0019, dynamic_selection 0.0032, equal_weights 0.0032, exhaustive_selection 0.0018, forward_selection 0.0018, learned_weights 0.0032, stacking 0.0031, threshold 0.0034, top_k 0.0018 | – | – |
| 5 | – | – | 0.0066 | 0.0011 | – | – | – |
| 6 | – | – | 0.0147 | – | backward_elimination 0.0019, best_party 0.0019, cost_aware 0.0020, diversity_selection 0.0033, dynamic_selection 0.0035, equal_weights 0.0034, exhaustive_selection 0.0017, forward_selection 0.0017, learned_weights 0.0034, stacking 0.0034, threshold 0.0034, top_k 0.0018 | – | – |
| 7 | – | – | 0.0015 | 0.0019 | – | – | – |
| 8 | – | – | 0.0149 | – | backward_elimination 0.0032, best_party 0.0018, cost_aware 0.0018, diversity_selection 0.0031, dynamic_selection 0.0032, equal_weights 0.0035, exhaustive_selection 0.0034, forward_selection 0.0036, learned_weights 0.0034, stacking 0.0032, threshold 0.0032, top_k 0.0032 | – | – |
| 9 | – | – | 0.0014 | 0.0018 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
