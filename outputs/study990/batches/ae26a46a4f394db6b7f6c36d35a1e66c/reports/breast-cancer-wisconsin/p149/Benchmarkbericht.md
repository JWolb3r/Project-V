# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88798 | 0.89474 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91475 | 0.92105 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91475 | 0.92105 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91475 | 0.92105 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.98096 | 0.98246 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91176 | 0.92105 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.98096 | 0.98246 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.92382 | 0.92982 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93369 | 0.93860 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.00837 | -0.00877 |
| 2 | – | 9 | paired | +0.00000 | +0.00000 |
| 3 | – | 7 | paired | -0.08388 | -0.07895 |
| 4 | backward_elimination | 7 | paired | -0.05711 | -0.05263 |
| 4 | best_party | 7 | paired | -0.01923 | -0.01754 |
| 4 | cost_aware | 7 | paired | -0.01923 | -0.01754 |
| 4 | diversity_selection | 7 | paired | -0.04804 | -0.04386 |
| 4 | dynamic_selection | 7 | paired | -0.03888 | -0.03509 |
| 4 | equal_weights | 7 | paired | -0.03888 | -0.03509 |
| 4 | exhaustive_selection | 7 | paired | -0.05711 | -0.05263 |
| 4 | forward_selection | 7 | paired | -0.05711 | -0.05263 |
| 4 | learned_weights | 7 | paired | -0.01923 | -0.01754 |
| 4 | stacking | 7 | paired | -0.01923 | -0.01754 |
| 4 | threshold | 7 | paired | -0.04804 | -0.04386 |
| 4 | top_k | 7 | paired | -0.03888 | -0.03509 |
| 5 | backward_elimination | 9 | paired | +0.00968 | +0.00877 |
| 5 | best_party | 9 | paired | -0.05952 | -0.05263 |
| 5 | cost_aware | 9 | paired | -0.03758 | -0.03509 |
| 5 | diversity_selection | 9 | paired | -0.02841 | -0.02632 |
| 5 | dynamic_selection | 9 | paired | -0.01970 | -0.01754 |
| 5 | equal_weights | 9 | paired | -0.01970 | -0.01754 |
| 5 | exhaustive_selection | 9 | paired | +0.00968 | +0.00877 |
| 5 | forward_selection | 9 | paired | -0.03758 | -0.03509 |
| 5 | learned_weights | 9 | paired | +0.00000 | +0.00000 |
| 5 | stacking | 9 | paired | +0.00000 | +0.00000 |
| 5 | threshold | 9 | paired | -0.01970 | -0.01754 |
| 5 | top_k | 9 | paired | -0.01915 | -0.01754 |
| 8 | backward_elimination | 6 | paired | +0.00976 | +0.00877 |
| 8 | best_party | 6 | paired | -0.01810 | -0.01754 |
| 8 | cost_aware | 6 | paired | -0.01810 | -0.01754 |
| 8 | diversity_selection | 6 | paired | +0.00065 | +0.00000 |
| 8 | dynamic_selection | 6 | paired | -0.00987 | -0.00877 |
| 8 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 8 | exhaustive_selection | 6 | paired | -0.01810 | -0.01754 |
| 8 | forward_selection | 6 | paired | -0.01810 | -0.01754 |
| 8 | learned_weights | 6 | paired | -0.00837 | -0.00877 |
| 8 | stacking | 6 | paired | +0.00065 | +0.00000 |
| 8 | threshold | 6 | paired | -0.00909 | -0.00877 |
| 8 | top_k | 6 | paired | -0.01810 | -0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02561 | -0.02339 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03075 | -0.02924 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03228 | -0.02924 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02527 | -0.02339 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02282 | -0.02047 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03760 | -0.03509 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01953 | -0.01754 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02185 | -0.02047 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01256 | -0.01170 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00920 | -0.00877 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02497 | -0.02339 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00619 | -0.00585 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02538 | -0.02339 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0142 | 0.0043 | – | 16384 | – |
| 2 | – | – | 0.0156 | 0.0065 | – | 28672 | – |
| 3 | – | – | 0.0129 | 0.0058 | – | 20480 | – |
| 4 | – | – | 0.2882 | – | backward_elimination 0.0114, best_party 0.0071, cost_aware 0.0058, diversity_selection 0.0308, dynamic_selection 0.0170, equal_weights 0.0342, exhaustive_selection 0.0106, forward_selection 0.0162, learned_weights 0.0217, stacking 0.0295, threshold 0.0424, top_k 0.0172 | 20480 | – |
| 5 | – | – | 0.2570 | – | backward_elimination 0.0287, best_party 0.0050, cost_aware 0.0095, diversity_selection 0.0151, dynamic_selection 0.0286, equal_weights 0.0419, exhaustive_selection 0.0207, forward_selection 0.0084, learned_weights 0.0230, stacking 0.0195, threshold 0.0242, top_k 0.0214 | 356352 | – |
| 6 | – | – | 0.0765 | 0.0045 | – | – | – |
| 7 | – | – | 0.0722 | 0.0048 | – | – | – |
| 8 | – | – | 0.3097 | – | backward_elimination 0.0132, best_party 0.0069, cost_aware 0.0043, diversity_selection 0.0091, dynamic_selection 0.0233, equal_weights 0.0265, exhaustive_selection 0.0057, forward_selection 0.0052, learned_weights 0.0376, stacking 0.0197, threshold 0.0187, top_k 0.0062 | 20480 | – |
| 9 | – | – | 0.1932 | 0.0034 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
