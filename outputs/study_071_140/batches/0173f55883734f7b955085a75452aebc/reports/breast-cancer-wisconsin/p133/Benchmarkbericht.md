# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.92297 | 0.92982 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.01915 | -0.01754 |
| 1 | best_party | 9 | paired | -0.03693 | -0.03509 |
| 1 | cost_aware | 9 | paired | -0.03693 | -0.03509 |
| 1 | diversity_selection | 9 | paired | -0.02841 | -0.02632 |
| 1 | dynamic_selection | 9 | paired | +0.00000 | +0.00000 |
| 1 | equal_weights | 9 | paired | -0.02841 | -0.02632 |
| 1 | exhaustive_selection | 9 | paired | -0.01915 | -0.01754 |
| 1 | forward_selection | 9 | paired | -0.02841 | -0.02632 |
| 1 | learned_weights | 9 | paired | -0.01915 | -0.01754 |
| 1 | stacking | 9 | paired | -0.02841 | -0.02632 |
| 1 | threshold | 9 | paired | -0.02841 | -0.02632 |
| 1 | top_k | 9 | paired | -0.02841 | -0.02632 |
| 2 | backward_elimination | 5 | paired | +0.02779 | +0.02632 |
| 2 | best_party | 5 | paired | +0.00000 | +0.00000 |
| 2 | cost_aware | 5 | paired | +0.00000 | +0.00000 |
| 2 | diversity_selection | 5 | paired | +0.02822 | +0.02632 |
| 2 | dynamic_selection | 5 | paired | -0.01072 | -0.00877 |
| 2 | equal_weights | 5 | paired | +0.02779 | +0.02632 |
| 2 | exhaustive_selection | 5 | paired | +0.00000 | +0.00000 |
| 2 | forward_selection | 5 | paired | +0.00000 | +0.00000 |
| 2 | learned_weights | 5 | paired | +0.00000 | +0.00000 |
| 2 | stacking | 5 | paired | +0.00785 | +0.00877 |
| 2 | threshold | 5 | paired | -0.00071 | +0.00000 |
| 2 | top_k | 5 | paired | +0.00000 | +0.00000 |
| 3 | backward_elimination | 6 | paired | -0.00995 | -0.00877 |
| 3 | best_party | 6 | paired | -0.01923 | -0.01754 |
| 3 | cost_aware | 6 | paired | -0.00995 | -0.00877 |
| 3 | diversity_selection | 6 | paired | -0.00995 | -0.00877 |
| 3 | dynamic_selection | 6 | paired | -0.00059 | +0.00000 |
| 3 | equal_weights | 6 | paired | -0.00995 | -0.00877 |
| 3 | exhaustive_selection | 6 | paired | -0.00995 | -0.00877 |
| 3 | forward_selection | 6 | paired | -0.00995 | -0.00877 |
| 3 | learned_weights | 6 | paired | -0.00995 | -0.00877 |
| 3 | stacking | 6 | paired | -0.00956 | -0.00877 |
| 3 | threshold | 6 | paired | -0.00995 | -0.00877 |
| 3 | top_k | 6 | paired | -0.00995 | -0.00877 |
| 4 | – | 5 | paired | -0.02892 | -0.02632 |
| 7 | – | 6 | paired | -0.01923 | -0.01754 |
| 8 | – | 9 | paired | -0.02905 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02573 | -0.02339 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00352 | -0.00292 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00970 | -0.00877 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00338 | -0.00292 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01279 | -0.01170 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01279 | -0.01170 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01004 | -0.00877 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01872 | -0.01754 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01563 | -0.01462 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00970 | -0.00877 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00377 | -0.00292 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01303 | -0.01170 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00044 | -0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0762 | – | backward_elimination 0.0037, best_party 0.0016, cost_aware 0.0024, diversity_selection 0.0042, dynamic_selection 0.0043, equal_weights 0.0043, exhaustive_selection 0.0031, forward_selection 0.0053, learned_weights 0.0039, stacking 0.0059, threshold 0.0050, top_k 0.0040 | – | – |
| 2 | – | – | 0.0752 | – | backward_elimination 0.0043, best_party 0.0014, cost_aware 0.0016, diversity_selection 0.0028, dynamic_selection 0.0040, equal_weights 0.0035, exhaustive_selection 0.0017, forward_selection 0.0015, learned_weights 0.0046, stacking 0.0044, threshold 0.0030, top_k 0.0015 | – | – |
| 3 | – | – | 0.0737 | – | backward_elimination 0.0028, best_party 0.0017, cost_aware 0.0028, diversity_selection 0.0041, dynamic_selection 0.0042, equal_weights 0.0042, exhaustive_selection 0.0030, forward_selection 0.0029, learned_weights 0.0043, stacking 0.0036, threshold 0.0050, top_k 0.0028 | – | – |
| 4 | – | – | 0.0019 | 0.0016 | – | – | – |
| 5 | – | – | 0.0368 | 0.0013 | – | – | – |
| 6 | – | – | 0.0339 | 0.0012 | – | – | – |
| 7 | – | – | 0.0019 | 0.0016 | – | – | – |
| 8 | – | – | 0.0020 | 0.0015 | – | – | – |
| 9 | – | – | 0.0495 | 0.0014 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
