# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88798 | 0.89474 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90747 | 0.91228 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90747 | 0.91228 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90747 | 0.91228 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90665 | 0.91228 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90478 | 0.91228 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90575 | 0.91228 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90747 | 0.91228 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90747 | 0.91228 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90747 | 0.91228 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89580 | 0.90351 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90575 | 0.91228 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90747 | 0.91228 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88798 | 0.89474 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88798 | 0.89474 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88798 | 0.89474 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90665 | 0.91228 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91636 | 0.92105 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.97186 | 0.97368 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.97186 | 0.97368 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.97186 | 0.97368 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96230 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.97186 | 0.97368 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.97186 | 0.97368 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.97186 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90747 | 0.91228 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95264 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.08388 | -0.07895 |
| 2 | backward_elimination | 4 | paired | -0.02623 | -0.02632 |
| 2 | best_party | 4 | paired | -0.02623 | -0.02632 |
| 2 | cost_aware | 4 | paired | -0.02623 | -0.02632 |
| 2 | diversity_selection | 4 | paired | -0.02704 | -0.02632 |
| 2 | dynamic_selection | 4 | paired | -0.02892 | -0.02632 |
| 2 | equal_weights | 4 | paired | -0.02794 | -0.02632 |
| 2 | exhaustive_selection | 4 | paired | -0.02623 | -0.02632 |
| 2 | forward_selection | 4 | paired | -0.02623 | -0.02632 |
| 2 | learned_weights | 4 | paired | -0.02623 | -0.02632 |
| 2 | stacking | 4 | paired | -0.03789 | -0.03509 |
| 2 | threshold | 4 | paired | -0.02794 | -0.02632 |
| 2 | top_k | 4 | paired | -0.02623 | -0.02632 |
| 3 | backward_elimination | 7 | paired | -0.02841 | -0.02632 |
| 3 | best_party | 7 | paired | -0.08388 | -0.07895 |
| 3 | cost_aware | 7 | paired | -0.08388 | -0.07895 |
| 3 | diversity_selection | 7 | paired | -0.02841 | -0.02632 |
| 3 | dynamic_selection | 7 | paired | -0.02900 | -0.02632 |
| 3 | equal_weights | 7 | paired | -0.02841 | -0.02632 |
| 3 | exhaustive_selection | 7 | paired | -0.02841 | -0.02632 |
| 3 | forward_selection | 7 | paired | -0.08388 | -0.07895 |
| 3 | learned_weights | 7 | paired | -0.06521 | -0.06140 |
| 3 | stacking | 7 | paired | -0.05550 | -0.05263 |
| 3 | threshold | 7 | paired | -0.02841 | -0.02632 |
| 3 | top_k | 7 | paired | -0.02841 | -0.02632 |
| 5 | backward_elimination | 8 | paired | +0.00059 | +0.00000 |
| 5 | best_party | 8 | paired | -0.01864 | -0.01754 |
| 5 | cost_aware | 8 | paired | +0.00059 | +0.00000 |
| 5 | diversity_selection | 8 | paired | +0.00059 | +0.00000 |
| 5 | dynamic_selection | 8 | paired | -0.00898 | -0.00877 |
| 5 | equal_weights | 8 | paired | -0.01864 | -0.01754 |
| 5 | exhaustive_selection | 8 | paired | +0.00059 | +0.00000 |
| 5 | forward_selection | 8 | paired | +0.00059 | +0.00000 |
| 5 | learned_weights | 8 | paired | -0.00937 | -0.00877 |
| 5 | stacking | 8 | paired | -0.00937 | -0.00877 |
| 5 | threshold | 8 | paired | -0.01864 | -0.01754 |
| 5 | top_k | 8 | paired | +0.00059 | +0.00000 |
| 6 | – | 4 | paired | -0.02623 | -0.02632 |
| 9 | – | 8 | paired | -0.01864 | -0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01802 | -0.01754 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02500 | -0.02339 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01802 | -0.01754 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01829 | -0.01754 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02230 | -0.02047 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03651 | -0.03509 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04292 | -0.04094 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03651 | -0.03509 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02500 | -0.02339 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03360 | -0.03216 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04292 | -0.04094 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03425 | -0.03216 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01802 | -0.01754 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0017 | 0.0015 | – | – | – |
| 2 | – | – | 0.0760 | – | backward_elimination 0.0025, best_party 0.0020, cost_aware 0.0018, diversity_selection 0.0032, dynamic_selection 0.0041, equal_weights 0.0043, exhaustive_selection 0.0015, forward_selection 0.0018, learned_weights 0.0043, stacking 0.0042, threshold 0.0040, top_k 0.0015 | – | – |
| 3 | – | – | 0.0726 | – | backward_elimination 0.0038, best_party 0.0014, cost_aware 0.0015, diversity_selection 0.0042, dynamic_selection 0.0040, equal_weights 0.0038, exhaustive_selection 0.0040, forward_selection 0.0016, learned_weights 0.0042, stacking 0.0042, threshold 0.0039, top_k 0.0039 | – | – |
| 4 | – | – | 0.0380 | 0.0013 | – | – | – |
| 5 | – | – | 0.0762 | – | backward_elimination 0.0030, best_party 0.0016, cost_aware 0.0028, diversity_selection 0.0028, dynamic_selection 0.0041, equal_weights 0.0045, exhaustive_selection 0.0036, forward_selection 0.0031, learned_weights 0.0038, stacking 0.0038, threshold 0.0043, top_k 0.0030 | – | – |
| 6 | – | – | 0.0019 | 0.0015 | – | – | – |
| 7 | – | – | 0.0347 | 0.0015 | – | – | – |
| 8 | – | – | 0.0527 | 0.0015 | – | – | – |
| 9 | – | – | 0.0020 | 0.0016 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
