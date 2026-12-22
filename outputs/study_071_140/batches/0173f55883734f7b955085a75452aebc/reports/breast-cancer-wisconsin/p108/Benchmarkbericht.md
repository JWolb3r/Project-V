# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94223 | 0.94737 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.98096 | 0.98246 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.91383 | 0.92105 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.92382 | 0.92982 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.98115 | 0.98246 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95158 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | -0.00935 | -0.00877 |
| 3 | best_party | 2 | paired | +0.00000 | +0.00000 |
| 3 | cost_aware | 2 | paired | +0.00000 | +0.00000 |
| 3 | diversity_selection | 2 | paired | -0.00935 | -0.00877 |
| 3 | dynamic_selection | 2 | paired | -0.00935 | -0.00877 |
| 3 | equal_weights | 2 | paired | -0.00935 | -0.00877 |
| 3 | exhaustive_selection | 2 | paired | -0.00935 | -0.00877 |
| 3 | forward_selection | 2 | paired | +0.00000 | +0.00000 |
| 3 | learned_weights | 2 | paired | +0.00000 | +0.00000 |
| 3 | stacking | 2 | paired | +0.00000 | +0.00000 |
| 3 | threshold | 2 | paired | -0.00935 | -0.00877 |
| 3 | top_k | 2 | paired | -0.00935 | -0.00877 |
| 4 | backward_elimination | 7 | paired | +0.00042 | +0.00000 |
| 4 | best_party | 7 | paired | +0.00042 | +0.00000 |
| 4 | cost_aware | 7 | paired | +0.00042 | +0.00000 |
| 4 | diversity_selection | 7 | paired | +0.00042 | +0.00000 |
| 4 | dynamic_selection | 7 | paired | +0.00979 | +0.00877 |
| 4 | equal_weights | 7 | paired | +0.00979 | +0.00877 |
| 4 | exhaustive_selection | 7 | paired | +0.00042 | +0.00000 |
| 4 | forward_selection | 7 | paired | +0.00042 | +0.00000 |
| 4 | learned_weights | 7 | paired | +0.00979 | +0.00877 |
| 4 | stacking | 7 | paired | +0.01947 | +0.01754 |
| 4 | threshold | 7 | paired | +0.00979 | +0.00877 |
| 4 | top_k | 7 | paired | +0.00042 | +0.00000 |
| 5 | – | 1 | paired | -0.05713 | -0.05263 |
| 6 | – | 2 | paired | -0.03774 | -0.03509 |
| 8 | backward_elimination | 1 | paired | -0.02883 | -0.02632 |
| 8 | best_party | 1 | paired | -0.05713 | -0.05263 |
| 8 | cost_aware | 1 | paired | -0.02883 | -0.02632 |
| 8 | diversity_selection | 1 | paired | -0.01947 | -0.01754 |
| 8 | dynamic_selection | 1 | paired | -0.01947 | -0.01754 |
| 8 | equal_weights | 1 | paired | -0.01947 | -0.01754 |
| 8 | exhaustive_selection | 1 | paired | -0.02883 | -0.02632 |
| 8 | forward_selection | 1 | paired | -0.02883 | -0.02632 |
| 8 | learned_weights | 1 | paired | -0.01947 | -0.01754 |
| 8 | stacking | 1 | paired | +0.00020 | +0.00000 |
| 8 | threshold | 1 | paired | -0.01947 | -0.01754 |
| 8 | top_k | 1 | paired | -0.02883 | -0.02632 |
| 9 | – | 7 | paired | -0.00991 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01258 | -0.01170 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00946 | -0.00877 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00947 | -0.00877 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00655 | +0.00585 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00323 | -0.00292 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00634 | -0.00585 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00634 | -0.00585 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03493 | -0.03216 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00634 | -0.00585 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01258 | -0.01170 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00947 | -0.00877 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01258 | -0.01170 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01890 | -0.01754 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0058 | 0.0010 | – | – | – |
| 2 | – | – | 0.0060 | 0.0011 | – | – | – |
| 3 | – | – | 0.0230 | – | backward_elimination 0.0039, best_party 0.0018, cost_aware 0.0017, diversity_selection 0.0046, dynamic_selection 0.0045, equal_weights 0.0045, exhaustive_selection 0.0031, forward_selection 0.0016, learned_weights 0.0045, stacking 0.0045, threshold 0.0045, top_k 0.0047 | – | – |
| 4 | – | – | 0.0216 | – | backward_elimination 0.0017, best_party 0.0016, cost_aware 0.0017, diversity_selection 0.0017, dynamic_selection 0.0045, equal_weights 0.0050, exhaustive_selection 0.0018, forward_selection 0.0018, learned_weights 0.0048, stacking 0.0047, threshold 0.0046, top_k 0.0018 | – | – |
| 5 | – | – | 0.0014 | 0.0018 | – | – | – |
| 6 | – | – | 0.0015 | 0.0019 | – | – | – |
| 7 | – | – | 0.0065 | 0.0011 | – | – | – |
| 8 | – | – | 0.0229 | – | backward_elimination 0.0033, best_party 0.0017, cost_aware 0.0032, diversity_selection 0.0032, dynamic_selection 0.0045, equal_weights 0.0066, exhaustive_selection 0.0039, forward_selection 0.0033, learned_weights 0.0051, stacking 0.0047, threshold 0.0052, top_k 0.0036 | – | – |
| 9 | – | – | 0.0026 | 0.0023 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
