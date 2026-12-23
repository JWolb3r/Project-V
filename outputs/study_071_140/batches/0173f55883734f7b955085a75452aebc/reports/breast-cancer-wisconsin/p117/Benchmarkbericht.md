# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91559 | 0.92105 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94154 | 0.94737 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93221 | 0.93860 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93221 | 0.93860 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93221 | 0.93860 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91559 | 0.92105 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93221 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93221 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93137 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93221 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92297 | 0.92982 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.03599 | -0.03509 |
| 4 | – | 6 | paired | -0.01995 | -0.01754 |
| 5 | backward_elimination | 1 | paired | -0.04875 | -0.04386 |
| 5 | best_party | 1 | paired | -0.04726 | -0.04386 |
| 5 | cost_aware | 1 | paired | -0.04726 | -0.04386 |
| 5 | diversity_selection | 1 | paired | -0.04875 | -0.04386 |
| 5 | dynamic_selection | 1 | paired | -0.01947 | -0.01754 |
| 5 | equal_weights | 1 | paired | -0.01947 | -0.01754 |
| 5 | exhaustive_selection | 1 | paired | -0.04875 | -0.04386 |
| 5 | forward_selection | 1 | paired | -0.04726 | -0.04386 |
| 5 | learned_weights | 1 | paired | -0.02883 | -0.02632 |
| 5 | stacking | 1 | paired | -0.06537 | -0.06140 |
| 5 | threshold | 1 | paired | -0.01947 | -0.01754 |
| 5 | top_k | 1 | paired | -0.04726 | -0.04386 |
| 7 | – | 1 | paired | -0.04726 | -0.04386 |
| 8 | backward_elimination | 3 | paired | -0.01860 | -0.01754 |
| 8 | best_party | 3 | paired | -0.02626 | -0.02632 |
| 8 | cost_aware | 3 | paired | -0.02626 | -0.02632 |
| 8 | diversity_selection | 3 | paired | -0.01860 | -0.01754 |
| 8 | dynamic_selection | 3 | paired | -0.01937 | -0.01754 |
| 8 | equal_weights | 3 | paired | -0.01937 | -0.01754 |
| 8 | exhaustive_selection | 3 | paired | +0.00055 | +0.00000 |
| 8 | forward_selection | 3 | paired | -0.01860 | -0.01754 |
| 8 | learned_weights | 3 | paired | -0.02626 | -0.02632 |
| 8 | stacking | 3 | paired | -0.02021 | -0.01754 |
| 8 | threshold | 3 | paired | -0.01937 | -0.01754 |
| 8 | top_k | 3 | paired | -0.02860 | -0.02632 |
| 9 | backward_elimination | 6 | paired | +0.00979 | +0.00877 |
| 9 | best_party | 6 | paired | +0.00979 | +0.00877 |
| 9 | cost_aware | 6 | paired | +0.00979 | +0.00877 |
| 9 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 9 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 9 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 6 | paired | +0.00979 | +0.00877 |
| 9 | forward_selection | 6 | paired | +0.00979 | +0.00877 |
| 9 | learned_weights | 6 | paired | +0.00979 | +0.00877 |
| 9 | stacking | 6 | paired | +0.00000 | +0.00000 |
| 9 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 6 | paired | +0.00979 | +0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01510 | -0.01462 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02245 | -0.02047 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01295 | -0.01170 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03440 | -0.03216 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01280 | -0.01170 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01295 | -0.01170 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02124 | -0.02047 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01869 | -0.01754 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02852 | -0.02632 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01918 | -0.01754 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02124 | -0.02047 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01295 | -0.01170 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02202 | -0.02047 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0055 | 0.0010 | – | – | – |
| 2 | – | – | 0.0016 | 0.0018 | – | – | – |
| 3 | – | – | 0.0060 | 0.0011 | – | – | – |
| 4 | – | – | 0.0016 | 0.0019 | – | – | – |
| 5 | – | – | 0.0406 | – | backward_elimination 0.0054, best_party 0.0019, cost_aware 0.0018, diversity_selection 0.0048, dynamic_selection 0.0077, equal_weights 0.0074, exhaustive_selection 0.0044, forward_selection 0.0017, learned_weights 0.0089, stacking 0.0077, threshold 0.0070, top_k 0.0017 | – | – |
| 6 | – | – | 0.0063 | 0.0011 | – | – | – |
| 7 | – | – | 0.0015 | 0.0018 | – | – | – |
| 8 | – | – | 0.0343 | – | backward_elimination 0.0044, best_party 0.0016, cost_aware 0.0017, diversity_selection 0.0050, dynamic_selection 0.0072, equal_weights 0.0076, exhaustive_selection 0.0044, forward_selection 0.0047, learned_weights 0.0076, stacking 0.0070, threshold 0.0070, top_k 0.0051 | – | – |
| 9 | – | – | 0.0353 | – | backward_elimination 0.0033, best_party 0.0018, cost_aware 0.0017, diversity_selection 0.0044, dynamic_selection 0.0072, equal_weights 0.0070, exhaustive_selection 0.0032, forward_selection 0.0033, learned_weights 0.0077, stacking 0.0085, threshold 0.0078, top_k 0.0033 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
