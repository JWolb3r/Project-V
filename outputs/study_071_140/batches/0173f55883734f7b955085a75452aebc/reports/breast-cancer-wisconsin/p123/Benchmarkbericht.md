# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87150 | 0.87719 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88690 | 0.89474 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97186 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97186 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97186 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.09978 | -0.09649 |
| 3 | backward_elimination | 2 | paired | +0.00976 | +0.00877 |
| 3 | best_party | 2 | paired | +0.00976 | +0.00877 |
| 3 | cost_aware | 2 | paired | +0.00976 | +0.00877 |
| 3 | diversity_selection | 2 | paired | +0.00976 | +0.00877 |
| 3 | dynamic_selection | 2 | paired | -0.01894 | -0.01754 |
| 3 | equal_weights | 2 | paired | -0.01894 | -0.01754 |
| 3 | exhaustive_selection | 2 | paired | +0.00976 | +0.00877 |
| 3 | forward_selection | 2 | paired | +0.00976 | +0.00877 |
| 3 | learned_weights | 2 | paired | +0.00976 | +0.00877 |
| 3 | stacking | 2 | paired | -0.00987 | -0.00877 |
| 3 | threshold | 2 | paired | -0.01894 | -0.01754 |
| 3 | top_k | 2 | paired | +0.00976 | +0.00877 |
| 4 | – | 7 | paired | -0.08496 | -0.07895 |
| 5 | – | 2 | paired | +0.00976 | +0.00877 |
| 6 | backward_elimination | 7 | paired | -0.02900 | -0.02632 |
| 6 | best_party | 7 | paired | +0.00000 | +0.00000 |
| 6 | cost_aware | 7 | paired | +0.00000 | +0.00000 |
| 6 | diversity_selection | 7 | paired | -0.02900 | -0.02632 |
| 6 | dynamic_selection | 7 | paired | -0.01923 | -0.01754 |
| 6 | equal_weights | 7 | paired | -0.02900 | -0.02632 |
| 6 | exhaustive_selection | 7 | paired | -0.02900 | -0.02632 |
| 6 | forward_selection | 7 | paired | -0.02900 | -0.02632 |
| 6 | learned_weights | 7 | paired | +0.00000 | +0.00000 |
| 6 | stacking | 7 | paired | -0.00956 | -0.00877 |
| 6 | threshold | 7 | paired | -0.02900 | -0.02632 |
| 6 | top_k | 7 | paired | -0.02900 | -0.02632 |
| 8 | backward_elimination | 9 | paired | +0.00000 | +0.00000 |
| 8 | best_party | 9 | paired | +0.00000 | +0.00000 |
| 8 | cost_aware | 9 | paired | +0.00000 | +0.00000 |
| 8 | diversity_selection | 9 | paired | +0.00000 | +0.00000 |
| 8 | dynamic_selection | 9 | paired | +0.00968 | +0.00877 |
| 8 | equal_weights | 9 | paired | +0.00059 | +0.00000 |
| 8 | exhaustive_selection | 9 | paired | +0.00000 | +0.00000 |
| 8 | forward_selection | 9 | paired | +0.00000 | +0.00000 |
| 8 | learned_weights | 9 | paired | +0.00000 | +0.00000 |
| 8 | stacking | 9 | paired | +0.00000 | +0.00000 |
| 8 | threshold | 9 | paired | +0.00000 | +0.00000 |
| 8 | top_k | 9 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00325 | +0.00292 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00641 | -0.00585 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00325 | +0.00292 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00950 | -0.00877 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01579 | -0.01462 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00641 | -0.00585 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01598 | -0.01462 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00648 | -0.00585 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00641 | -0.00585 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05833 | -0.05556 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00641 | -0.00585 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00325 | +0.00292 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00641 | -0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0020 | 0.0016 | – | – | – |
| 2 | – | – | 0.0385 | 0.0015 | – | – | – |
| 3 | – | – | 0.0690 | – | backward_elimination 0.0024, best_party 0.0017, cost_aware 0.0021, diversity_selection 0.0020, dynamic_selection 0.0031, equal_weights 0.0029, exhaustive_selection 0.0015, forward_selection 0.0020, learned_weights 0.0030, stacking 0.0032, threshold 0.0032, top_k 0.0016 | – | – |
| 4 | – | – | 0.0024 | 0.0018 | – | – | – |
| 5 | – | – | 0.0019 | 0.0015 | – | – | – |
| 6 | – | – | 0.0633 | – | backward_elimination 0.0031, best_party 0.0017, cost_aware 0.0016, diversity_selection 0.0035, dynamic_selection 0.0029, equal_weights 0.0037, exhaustive_selection 0.0032, forward_selection 0.0034, learned_weights 0.0036, stacking 0.0032, threshold 0.0037, top_k 0.0030 | – | – |
| 7 | – | – | 0.0352 | 0.0013 | – | – | – |
| 8 | – | – | 0.0620 | – | backward_elimination 0.0019, best_party 0.0019, cost_aware 0.0022, diversity_selection 0.0017, dynamic_selection 0.0034, equal_weights 0.0032, exhaustive_selection 0.0018, forward_selection 0.0018, learned_weights 0.0028, stacking 0.0029, threshold 0.0017, top_k 0.0015 | – | – |
| 9 | – | – | 0.0510 | 0.0017 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
