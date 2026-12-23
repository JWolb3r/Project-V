# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79894 | 0.81579 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.84056 | 0.85088 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.85293 | 0.86842 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89777 | 0.90351 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89777 | 0.90351 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89777 | 0.90351 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89683 | 0.90351 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89777 | 0.90351 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89777 | 0.90351 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89777 | 0.90351 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90575 | 0.91228 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89777 | 0.90351 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90665 | 0.91228 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90575 | 0.91228 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.13475 | -0.12281 |
| 3 | – | 9 | paired | -0.13072 | -0.12281 |
| 4 | – | 6 | paired | -0.11893 | -0.10526 |
| 5 | backward_elimination | 9 | paired | -0.01864 | -0.01754 |
| 5 | best_party | 9 | paired | -0.01864 | -0.01754 |
| 5 | cost_aware | 9 | paired | -0.01864 | -0.01754 |
| 5 | diversity_selection | 9 | paired | -0.03693 | -0.03509 |
| 5 | dynamic_selection | 9 | paired | -0.00937 | -0.00877 |
| 5 | equal_weights | 9 | paired | -0.01915 | -0.01754 |
| 5 | exhaustive_selection | 9 | paired | -0.01864 | -0.01754 |
| 5 | forward_selection | 9 | paired | -0.01864 | -0.01754 |
| 5 | learned_weights | 9 | paired | -0.00937 | -0.00877 |
| 5 | stacking | 9 | paired | -0.01864 | -0.01754 |
| 5 | threshold | 9 | paired | -0.01915 | -0.01754 |
| 5 | top_k | 9 | paired | -0.01915 | -0.01754 |
| 7 | backward_elimination | 6 | paired | -0.03817 | -0.03509 |
| 7 | best_party | 6 | paired | -0.07409 | -0.07018 |
| 7 | cost_aware | 6 | paired | -0.07409 | -0.07018 |
| 7 | diversity_selection | 6 | paired | -0.03888 | -0.03509 |
| 7 | dynamic_selection | 6 | paired | -0.02963 | -0.02632 |
| 7 | equal_weights | 6 | paired | -0.01973 | -0.01754 |
| 7 | exhaustive_selection | 6 | paired | -0.03888 | -0.03509 |
| 7 | forward_selection | 6 | paired | -0.07409 | -0.07018 |
| 7 | learned_weights | 6 | paired | -0.07503 | -0.07018 |
| 7 | stacking | 6 | paired | -0.03752 | -0.03509 |
| 7 | threshold | 6 | paired | -0.03752 | -0.03509 |
| 7 | top_k | 6 | paired | -0.07409 | -0.07018 |
| 8 | backward_elimination | 2 | paired | +0.00917 | +0.00877 |
| 8 | best_party | 2 | paired | -0.03592 | -0.03509 |
| 8 | cost_aware | 2 | paired | -0.03592 | -0.03509 |
| 8 | diversity_selection | 2 | paired | +0.00917 | +0.00877 |
| 8 | dynamic_selection | 2 | paired | +0.00000 | +0.00000 |
| 8 | equal_weights | 2 | paired | -0.02794 | -0.02632 |
| 8 | exhaustive_selection | 2 | paired | +0.00917 | +0.00877 |
| 8 | forward_selection | 2 | paired | +0.00917 | +0.00877 |
| 8 | learned_weights | 2 | paired | -0.03592 | -0.03509 |
| 8 | stacking | 2 | paired | +0.00000 | +0.00000 |
| 8 | threshold | 2 | paired | -0.02704 | -0.02632 |
| 8 | top_k | 2 | paired | -0.02794 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02221 | -0.02047 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02227 | -0.02047 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01588 | -0.01462 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04011 | -0.03801 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01872 | -0.01754 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04039 | -0.03801 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02785 | -0.02632 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01612 | -0.01462 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12813 | -0.11696 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04288 | -0.04094 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01300 | -0.01170 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04288 | -0.04094 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02790 | -0.02632 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0155 | 0.0077 | – | 20480 | – |
| 2 | – | – | 0.0828 | 0.0046 | – | – | – |
| 3 | – | – | 0.0157 | 0.0056 | – | 28672 | – |
| 4 | – | – | 0.0202 | 0.0080 | – | 16384 | – |
| 5 | – | – | 0.3517 | – | backward_elimination 0.0120, best_party 0.0062, cost_aware 0.0116, diversity_selection 0.0185, dynamic_selection 0.0308, equal_weights 0.0265, exhaustive_selection 0.0111, forward_selection 0.0108, learned_weights 0.0295, stacking 0.0282, threshold 0.0203, top_k 0.0149 | 360448 | – |
| 6 | – | – | 0.0986 | 0.0059 | – | – | – |
| 7 | – | – | 0.4646 | – | backward_elimination 0.0118, best_party 0.0047, cost_aware 0.0044, diversity_selection 0.0187, dynamic_selection 0.0261, equal_weights 0.0255, exhaustive_selection 0.0497, forward_selection 0.0434, learned_weights 0.0180, stacking 0.0170, threshold 0.0180, top_k 0.0136 | 20480 | – |
| 8 | – | – | 0.3666 | – | backward_elimination 0.0329, best_party 0.0081, cost_aware 0.0067, diversity_selection 0.0364, dynamic_selection 0.0249, equal_weights 0.0239, exhaustive_selection 0.0212, forward_selection 0.0223, learned_weights 0.0300, stacking 0.0289, threshold 0.0159, top_k 0.0081 | 20480 | – |
| 9 | – | – | 0.1950 | 0.0033 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
