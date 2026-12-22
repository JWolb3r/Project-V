# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.97186 | 0.97368 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.97186 | 0.97368 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.97186 | 0.97368 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96230 | 0.96491 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.97186 | 0.97368 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.97186 | 0.97368 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96191 | 0.96491 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96191 | 0.96491 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.97186 | 0.97368 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88798 | 0.89474 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88798 | 0.89474 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88798 | 0.89474 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88798 | 0.89474 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90665 | 0.91228 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91636 | 0.92105 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90747 | 0.91228 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90747 | 0.91228 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90747 | 0.91228 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90747 | 0.91228 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90665 | 0.91228 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90478 | 0.91228 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90575 | 0.91228 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90747 | 0.91228 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90747 | 0.91228 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90747 | 0.91228 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89580 | 0.90351 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90575 | 0.91228 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90747 | 0.91228 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.00059 | +0.00000 |
| 1 | best_party | 9 | paired | -0.01864 | -0.01754 |
| 1 | cost_aware | 9 | paired | +0.00059 | +0.00000 |
| 1 | diversity_selection | 9 | paired | +0.00059 | +0.00000 |
| 1 | dynamic_selection | 9 | paired | -0.00898 | -0.00877 |
| 1 | equal_weights | 9 | paired | -0.01864 | -0.01754 |
| 1 | exhaustive_selection | 9 | paired | +0.00059 | +0.00000 |
| 1 | forward_selection | 9 | paired | +0.00059 | +0.00000 |
| 1 | learned_weights | 9 | paired | -0.00937 | -0.00877 |
| 1 | stacking | 9 | paired | -0.00937 | -0.00877 |
| 1 | threshold | 9 | paired | -0.01864 | -0.01754 |
| 1 | top_k | 9 | paired | +0.00059 | +0.00000 |
| 3 | – | 5 | paired | -0.08388 | -0.07895 |
| 4 | backward_elimination | 5 | paired | -0.02841 | -0.02632 |
| 4 | best_party | 5 | paired | -0.08388 | -0.07895 |
| 4 | cost_aware | 5 | paired | -0.08388 | -0.07895 |
| 4 | diversity_selection | 5 | paired | -0.02841 | -0.02632 |
| 4 | dynamic_selection | 5 | paired | -0.02900 | -0.02632 |
| 4 | equal_weights | 5 | paired | -0.02841 | -0.02632 |
| 4 | exhaustive_selection | 5 | paired | -0.02841 | -0.02632 |
| 4 | forward_selection | 5 | paired | -0.08388 | -0.07895 |
| 4 | learned_weights | 5 | paired | -0.06521 | -0.06140 |
| 4 | stacking | 5 | paired | -0.05550 | -0.05263 |
| 4 | threshold | 5 | paired | -0.02841 | -0.02632 |
| 4 | top_k | 5 | paired | -0.02841 | -0.02632 |
| 6 | – | 2 | paired | -0.02623 | -0.02632 |
| 7 | – | 9 | paired | -0.01864 | -0.01754 |
| 8 | backward_elimination | 2 | paired | -0.02623 | -0.02632 |
| 8 | best_party | 2 | paired | -0.02623 | -0.02632 |
| 8 | cost_aware | 2 | paired | -0.02623 | -0.02632 |
| 8 | diversity_selection | 2 | paired | -0.02704 | -0.02632 |
| 8 | dynamic_selection | 2 | paired | -0.02892 | -0.02632 |
| 8 | equal_weights | 2 | paired | -0.02794 | -0.02632 |
| 8 | exhaustive_selection | 2 | paired | -0.02623 | -0.02632 |
| 8 | forward_selection | 2 | paired | -0.02623 | -0.02632 |
| 8 | learned_weights | 2 | paired | -0.02623 | -0.02632 |
| 8 | stacking | 2 | paired | -0.03789 | -0.03509 |
| 8 | threshold | 2 | paired | -0.02794 | -0.02632 |
| 8 | top_k | 2 | paired | -0.02623 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01829 | -0.01754 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03651 | -0.03509 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.04292 | -0.04094 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02500 | -0.02339 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03360 | -0.03216 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01802 | -0.01754 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02230 | -0.02047 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03425 | -0.03216 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.04292 | -0.04094 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02500 | -0.02339 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01802 | -0.01754 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03651 | -0.03509 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01802 | -0.01754 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0762 | – | backward_elimination 0.0046, best_party 0.0021, cost_aware 0.0032, diversity_selection 0.0033, dynamic_selection 0.0039, equal_weights 0.0040, exhaustive_selection 0.0034, forward_selection 0.0036, learned_weights 0.0043, stacking 0.0043, threshold 0.0045, top_k 0.0033 | – | – |
| 2 | – | – | 0.0390 | 0.0018 | – | – | – |
| 3 | – | – | 0.0019 | 0.0017 | – | – | – |
| 4 | – | – | 0.0728 | – | backward_elimination 0.0039, best_party 0.0015, cost_aware 0.0017, diversity_selection 0.0040, dynamic_selection 0.0038, equal_weights 0.0038, exhaustive_selection 0.0038, forward_selection 0.0015, learned_weights 0.0043, stacking 0.0050, threshold 0.0041, top_k 0.0043 | – | – |
| 5 | – | – | 0.0345 | 0.0019 | – | – | – |
| 6 | – | – | 0.0020 | 0.0016 | – | – | – |
| 7 | – | – | 0.0027 | 0.0023 | – | – | – |
| 8 | – | – | 0.0693 | – | backward_elimination 0.0017, best_party 0.0016, cost_aware 0.0018, diversity_selection 0.0028, dynamic_selection 0.0039, equal_weights 0.0038, exhaustive_selection 0.0014, forward_selection 0.0014, learned_weights 0.0043, stacking 0.0040, threshold 0.0038, top_k 0.0014 | – | – |
| 9 | – | – | 0.0521 | 0.0014 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
