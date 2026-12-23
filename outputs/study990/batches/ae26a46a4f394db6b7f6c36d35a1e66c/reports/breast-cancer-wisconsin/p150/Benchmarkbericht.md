# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91475 | 0.92105 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95264 | 0.95614 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95264 | 0.95614 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92382 | 0.92982 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93298 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93298 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91475 | 0.92105 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91475 | 0.92105 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95264 | 0.95614 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95264 | 0.95614 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92382 | 0.92982 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93298 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91176 | 0.92105 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93435 | 0.93860 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88798 | 0.89474 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.05711 | -0.05263 |
| 1 | best_party | 7 | paired | -0.01923 | -0.01754 |
| 1 | cost_aware | 7 | paired | -0.01923 | -0.01754 |
| 1 | diversity_selection | 7 | paired | -0.04804 | -0.04386 |
| 1 | dynamic_selection | 7 | paired | -0.03888 | -0.03509 |
| 1 | equal_weights | 7 | paired | -0.03888 | -0.03509 |
| 1 | exhaustive_selection | 7 | paired | -0.05711 | -0.05263 |
| 1 | forward_selection | 7 | paired | -0.05711 | -0.05263 |
| 1 | learned_weights | 7 | paired | -0.01923 | -0.01754 |
| 1 | stacking | 7 | paired | -0.01923 | -0.01754 |
| 1 | threshold | 7 | paired | -0.04804 | -0.04386 |
| 1 | top_k | 7 | paired | -0.03888 | -0.03509 |
| 2 | backward_elimination | 9 | paired | +0.00968 | +0.00877 |
| 2 | best_party | 9 | paired | -0.05952 | -0.05263 |
| 2 | cost_aware | 9 | paired | -0.03758 | -0.03509 |
| 2 | diversity_selection | 9 | paired | -0.02841 | -0.02632 |
| 2 | dynamic_selection | 9 | paired | -0.01970 | -0.01754 |
| 2 | equal_weights | 9 | paired | -0.01970 | -0.01754 |
| 2 | exhaustive_selection | 9 | paired | +0.00968 | +0.00877 |
| 2 | forward_selection | 9 | paired | -0.03758 | -0.03509 |
| 2 | learned_weights | 9 | paired | +0.00000 | +0.00000 |
| 2 | stacking | 9 | paired | +0.00000 | +0.00000 |
| 2 | threshold | 9 | paired | -0.01970 | -0.01754 |
| 2 | top_k | 9 | paired | -0.01915 | -0.01754 |
| 4 | backward_elimination | 3 | paired | +0.00976 | +0.00877 |
| 4 | best_party | 3 | paired | -0.01810 | -0.01754 |
| 4 | cost_aware | 3 | paired | -0.01810 | -0.01754 |
| 4 | diversity_selection | 3 | paired | +0.00065 | +0.00000 |
| 4 | dynamic_selection | 3 | paired | -0.00987 | -0.00877 |
| 4 | equal_weights | 3 | paired | +0.00000 | +0.00000 |
| 4 | exhaustive_selection | 3 | paired | -0.01810 | -0.01754 |
| 4 | forward_selection | 3 | paired | -0.01810 | -0.01754 |
| 4 | learned_weights | 3 | paired | -0.00837 | -0.00877 |
| 4 | stacking | 3 | paired | +0.00065 | +0.00000 |
| 4 | threshold | 3 | paired | -0.00909 | -0.00877 |
| 4 | top_k | 3 | paired | -0.01810 | -0.01754 |
| 5 | – | 3 | paired | -0.00837 | -0.00877 |
| 6 | – | 7 | paired | -0.08388 | -0.07895 |
| 8 | – | 9 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02497 | -0.02339 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03760 | -0.03509 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02185 | -0.02047 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03075 | -0.02924 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03228 | -0.02924 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01953 | -0.01754 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01256 | -0.01170 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02561 | -0.02339 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02282 | -0.02047 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02527 | -0.02339 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02538 | -0.02339 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00920 | -0.00877 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00619 | -0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3033 | – | backward_elimination 0.0210, best_party 0.0043, cost_aware 0.0042, diversity_selection 0.0238, dynamic_selection 0.0262, equal_weights 0.0175, exhaustive_selection 0.0125, forward_selection 0.0125, learned_weights 0.0247, stacking 0.0274, threshold 0.0162, top_k 0.0131 | 20480 | – |
| 2 | – | – | 0.2593 | – | backward_elimination 0.0208, best_party 0.0051, cost_aware 0.0117, diversity_selection 0.0188, dynamic_selection 0.0195, equal_weights 0.0293, exhaustive_selection 0.0174, forward_selection 0.0140, learned_weights 0.0251, stacking 0.0565, threshold 0.0304, top_k 0.0156 | 356352 | – |
| 3 | – | – | 0.0725 | 0.0045 | – | – | – |
| 4 | – | – | 0.3169 | – | backward_elimination 0.0130, best_party 0.0062, cost_aware 0.0052, diversity_selection 0.0085, dynamic_selection 0.0283, equal_weights 0.0283, exhaustive_selection 0.0077, forward_selection 0.0065, learned_weights 0.0215, stacking 0.0197, threshold 0.0190, top_k 0.0047 | 24576 | – |
| 5 | – | – | 0.0163 | 0.0059 | – | 20480 | – |
| 6 | – | – | 0.0136 | 0.0057 | – | 20480 | – |
| 7 | – | – | 0.0729 | 0.0045 | – | – | – |
| 8 | – | – | 0.0133 | 0.0043 | – | 28672 | – |
| 9 | – | – | 0.2005 | 0.0035 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
