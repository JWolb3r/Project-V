# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89777 | 0.90351 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89777 | 0.90351 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90575 | 0.91228 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89777 | 0.90351 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90665 | 0.91228 |
| 1 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90575 | 0.91228 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89777 | 0.90351 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89777 | 0.90351 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89777 | 0.90351 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.90351 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89777 | 0.90351 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85293 | 0.86842 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84056 | 0.85088 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79894 | 0.81579 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.00917 | +0.00877 |
| 1 | best_party | 3 | paired | -0.03592 | -0.03509 |
| 1 | cost_aware | 3 | paired | -0.03592 | -0.03509 |
| 1 | diversity_selection | 3 | paired | +0.00917 | +0.00877 |
| 1 | dynamic_selection | 3 | paired | +0.00000 | +0.00000 |
| 1 | equal_weights | 3 | paired | -0.02794 | -0.02632 |
| 1 | exhaustive_selection | 3 | paired | +0.00917 | +0.00877 |
| 1 | forward_selection | 3 | paired | +0.00917 | +0.00877 |
| 1 | learned_weights | 3 | paired | -0.03592 | -0.03509 |
| 1 | stacking | 3 | paired | +0.00000 | +0.00000 |
| 1 | threshold | 3 | paired | -0.02704 | -0.02632 |
| 1 | top_k | 3 | paired | -0.02794 | -0.02632 |
| 2 | backward_elimination | 7 | paired | -0.03817 | -0.03509 |
| 2 | best_party | 7 | paired | -0.07409 | -0.07018 |
| 2 | cost_aware | 7 | paired | -0.07409 | -0.07018 |
| 2 | diversity_selection | 7 | paired | -0.03888 | -0.03509 |
| 2 | dynamic_selection | 7 | paired | -0.02963 | -0.02632 |
| 2 | equal_weights | 7 | paired | -0.01973 | -0.01754 |
| 2 | exhaustive_selection | 7 | paired | -0.03888 | -0.03509 |
| 2 | forward_selection | 7 | paired | -0.07409 | -0.07018 |
| 2 | learned_weights | 7 | paired | -0.07503 | -0.07018 |
| 2 | stacking | 7 | paired | -0.03752 | -0.03509 |
| 2 | threshold | 7 | paired | -0.03752 | -0.03509 |
| 2 | top_k | 7 | paired | -0.07409 | -0.07018 |
| 4 | – | 7 | paired | -0.11893 | -0.10526 |
| 5 | – | 9 | paired | -0.13072 | -0.12281 |
| 6 | backward_elimination | 9 | paired | -0.01864 | -0.01754 |
| 6 | best_party | 9 | paired | -0.01864 | -0.01754 |
| 6 | cost_aware | 9 | paired | -0.01864 | -0.01754 |
| 6 | diversity_selection | 9 | paired | -0.03693 | -0.03509 |
| 6 | dynamic_selection | 9 | paired | -0.00937 | -0.00877 |
| 6 | equal_weights | 9 | paired | -0.01915 | -0.01754 |
| 6 | exhaustive_selection | 9 | paired | -0.01864 | -0.01754 |
| 6 | forward_selection | 9 | paired | -0.01864 | -0.01754 |
| 6 | learned_weights | 9 | paired | -0.00937 | -0.00877 |
| 6 | stacking | 9 | paired | -0.01864 | -0.01754 |
| 6 | threshold | 9 | paired | -0.01915 | -0.01754 |
| 6 | top_k | 9 | paired | -0.01915 | -0.01754 |
| 8 | – | 3 | paired | -0.13475 | -0.12281 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01300 | -0.01170 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01612 | -0.01462 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02221 | -0.02047 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02227 | -0.02047 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02790 | -0.02632 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04288 | -0.04094 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02785 | -0.02632 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01872 | -0.01754 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01588 | -0.01462 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12813 | -0.11696 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04039 | -0.03801 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04288 | -0.04094 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04011 | -0.03801 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3395 | – | backward_elimination 0.0196, best_party 0.0043, cost_aware 0.0137, diversity_selection 0.0240, dynamic_selection 0.0301, equal_weights 0.0252, exhaustive_selection 0.0279, forward_selection 0.0141, learned_weights 0.0259, stacking 0.0254, threshold 0.0163, top_k 0.0109 | 20480 | – |
| 2 | – | – | 0.3246 | – | backward_elimination 0.0169, best_party 0.0088, cost_aware 0.0046, diversity_selection 0.0108, dynamic_selection 0.0343, equal_weights 0.0290, exhaustive_selection 0.0541, forward_selection 0.0065, learned_weights 0.0249, stacking 0.0334, threshold 0.0110, top_k 0.0042 | 20480 | – |
| 3 | – | – | 0.0776 | 0.0042 | – | – | – |
| 4 | – | – | 0.0145 | 0.0060 | – | 16384 | – |
| 5 | – | – | 0.0110 | 0.0069 | – | 28672 | – |
| 6 | – | – | 0.3073 | – | backward_elimination 0.0114, best_party 0.0068, cost_aware 0.0111, diversity_selection 0.0157, dynamic_selection 0.0250, equal_weights 0.0305, exhaustive_selection 0.0109, forward_selection 0.0159, learned_weights 0.0317, stacking 0.0275, threshold 0.0153, top_k 0.0215 | 528384 | – |
| 7 | – | – | 0.0755 | 0.0054 | – | – | – |
| 8 | – | – | 0.0166 | 0.0045 | – | 16384 | – |
| 9 | – | – | 0.1735 | 0.0032 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
