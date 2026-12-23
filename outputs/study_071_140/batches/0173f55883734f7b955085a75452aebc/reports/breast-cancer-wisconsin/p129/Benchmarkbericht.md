# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.97186 | 0.97368 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.97186 | 0.97368 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.97186 | 0.97368 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.97186 | 0.97368 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | +0.00976 | +0.00877 |
| 2 | backward_elimination | 3 | paired | +0.00976 | +0.00877 |
| 2 | best_party | 3 | paired | +0.00976 | +0.00877 |
| 2 | cost_aware | 3 | paired | +0.00976 | +0.00877 |
| 2 | diversity_selection | 3 | paired | -0.00987 | -0.00877 |
| 2 | dynamic_selection | 3 | paired | -0.00987 | -0.00877 |
| 2 | equal_weights | 3 | paired | -0.00987 | -0.00877 |
| 2 | exhaustive_selection | 3 | paired | +0.00976 | +0.00877 |
| 2 | forward_selection | 3 | paired | +0.00976 | +0.00877 |
| 2 | learned_weights | 3 | paired | -0.00987 | -0.00877 |
| 2 | stacking | 3 | paired | -0.00987 | -0.00877 |
| 2 | threshold | 3 | paired | -0.00987 | -0.00877 |
| 2 | top_k | 3 | paired | +0.00976 | +0.00877 |
| 4 | backward_elimination | 8 | paired | -0.00995 | -0.00877 |
| 4 | best_party | 8 | paired | +0.00000 | +0.00000 |
| 4 | cost_aware | 8 | paired | +0.00000 | +0.00000 |
| 4 | diversity_selection | 8 | paired | -0.00995 | -0.00877 |
| 4 | dynamic_selection | 8 | paired | -0.00995 | -0.00877 |
| 4 | equal_weights | 8 | paired | -0.00995 | -0.00877 |
| 4 | exhaustive_selection | 8 | paired | -0.00995 | -0.00877 |
| 4 | forward_selection | 8 | paired | -0.00995 | -0.00877 |
| 4 | learned_weights | 8 | paired | +0.00000 | +0.00000 |
| 4 | stacking | 8 | paired | +0.00000 | +0.00000 |
| 4 | threshold | 8 | paired | -0.00995 | -0.00877 |
| 4 | top_k | 8 | paired | -0.00995 | -0.00877 |
| 5 | backward_elimination | 9 | paired | -0.02841 | -0.02632 |
| 5 | best_party | 9 | paired | -0.02841 | -0.02632 |
| 5 | cost_aware | 9 | paired | -0.02841 | -0.02632 |
| 5 | diversity_selection | 9 | paired | -0.02841 | -0.02632 |
| 5 | dynamic_selection | 9 | paired | -0.00937 | -0.00877 |
| 5 | equal_weights | 9 | paired | -0.00937 | -0.00877 |
| 5 | exhaustive_selection | 9 | paired | -0.02841 | -0.02632 |
| 5 | forward_selection | 9 | paired | -0.02841 | -0.02632 |
| 5 | learned_weights | 9 | paired | -0.01915 | -0.01754 |
| 5 | stacking | 9 | paired | -0.01915 | -0.01754 |
| 5 | threshold | 9 | paired | -0.00937 | -0.00877 |
| 5 | top_k | 9 | paired | -0.02841 | -0.02632 |
| 6 | – | 8 | paired | +0.00000 | +0.00000 |
| 7 | – | 9 | paired | -0.02841 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00622 | -0.00585 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00953 | -0.00877 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00973 | -0.00877 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01608 | -0.01462 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00953 | -0.00877 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00622 | -0.00585 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00953 | -0.00877 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00967 | -0.00877 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00953 | -0.00877 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00973 | -0.00877 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00973 | -0.00877 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00967 | -0.00877 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00622 | -0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0019 | 0.0016 | – | – | – |
| 2 | – | – | 0.0535 | – | backward_elimination 0.0022, best_party 0.0016, cost_aware 0.0015, diversity_selection 0.0027, dynamic_selection 0.0028, equal_weights 0.0028, exhaustive_selection 0.0014, forward_selection 0.0014, learned_weights 0.0025, stacking 0.0026, threshold 0.0027, top_k 0.0015 | – | – |
| 3 | – | – | 0.0368 | 0.0013 | – | – | – |
| 4 | – | – | 0.0535 | – | backward_elimination 0.0029, best_party 0.0015, cost_aware 0.0014, diversity_selection 0.0028, dynamic_selection 0.0028, equal_weights 0.0026, exhaustive_selection 0.0025, forward_selection 0.0028, learned_weights 0.0028, stacking 0.0025, threshold 0.0025, top_k 0.0028 | – | – |
| 5 | – | – | 0.0523 | – | backward_elimination 0.0015, best_party 0.0015, cost_aware 0.0015, diversity_selection 0.0015, dynamic_selection 0.0029, equal_weights 0.0027, exhaustive_selection 0.0014, forward_selection 0.0014, learned_weights 0.0027, stacking 0.0029, threshold 0.0025, top_k 0.0015 | – | – |
| 6 | – | – | 0.0017 | 0.0018 | – | – | – |
| 7 | – | – | 0.0019 | 0.0016 | – | – | – |
| 8 | – | – | 0.0327 | 0.0012 | – | – | – |
| 9 | – | – | 0.0714 | 0.0015 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
