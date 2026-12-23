# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60730 | 0.73820 |
| 1 | otto-group | xgboost | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51795 | 0.65498 |
| 1 | otto-group | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60730 | 0.73820 |
| 1 | otto-group | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60730 | 0.73820 |
| 1 | otto-group | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61716 | 0.74079 |
| 1 | otto-group | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59428 | 0.73303 |
| 1 | otto-group | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60730 | 0.73820 |
| 1 | otto-group | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60730 | 0.73820 |
| 1 | otto-group | xgboost | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59245 | 0.72447 |
| 1 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.72470 | 0.78176 |
| 1 | otto-group | xgboost | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59623 | 0.72544 |
| 1 | otto-group | xgboost | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60730 | 0.73820 |
| 2 | otto-group | xgboost | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61249 | 0.72988 |
| 2 | otto-group | xgboost | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49587 | 0.61215 |
| 2 | otto-group | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60687 | 0.72285 |
| 2 | otto-group | xgboost | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61249 | 0.72988 |
| 2 | otto-group | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61444 | 0.73473 |
| 2 | otto-group | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60111 | 0.73004 |
| 2 | otto-group | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61249 | 0.72988 |
| 2 | otto-group | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61249 | 0.72988 |
| 2 | otto-group | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59900 | 0.72043 |
| 2 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.72149 | 0.77578 |
| 2 | otto-group | xgboost | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58718 | 0.70839 |
| 2 | otto-group | xgboost | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61249 | 0.72988 |
| 3 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 4 | otto-group | xgboost | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42075 | 0.58153 |
| 5 | otto-group | xgboost | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48111 | 0.61724 |
| 6 | otto-group | xgboost | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.44295 | 0.60795 |
| 7 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 8 | otto-group | xgboost | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60353 | 0.72705 |
| 8 | otto-group | xgboost | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50758 | 0.61320 |
| 8 | otto-group | xgboost | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60229 | 0.72002 |
| 8 | otto-group | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60353 | 0.72705 |
| 8 | otto-group | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61940 | 0.74216 |
| 8 | otto-group | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60414 | 0.73820 |
| 8 | otto-group | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60353 | 0.72705 |
| 8 | otto-group | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60353 | 0.72705 |
| 8 | otto-group | xgboost | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60319 | 0.73416 |
| 8 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.72767 | 0.78474 |
| 8 | otto-group | xgboost | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58649 | 0.70257 |
| 8 | otto-group | xgboost | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60414 | 0.73820 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.13869 | -0.05971 |
| 1 | best_party | 3 | paired | -0.22803 | -0.14294 |
| 1 | cost_aware | 3 | paired | -0.13869 | -0.05971 |
| 1 | diversity_selection | 3 | paired | -0.13869 | -0.05971 |
| 1 | dynamic_selection | 3 | paired | -0.12883 | -0.05713 |
| 1 | equal_weights | 3 | paired | -0.15171 | -0.06488 |
| 1 | exhaustive_selection | 3 | paired | -0.13869 | -0.05971 |
| 1 | forward_selection | 3 | paired | -0.13869 | -0.05971 |
| 1 | learned_weights | 3 | paired | -0.15354 | -0.07345 |
| 1 | stacking | 3 | paired | -0.02129 | -0.01616 |
| 1 | threshold | 3 | paired | -0.14976 | -0.07248 |
| 1 | top_k | 3 | paired | -0.13869 | -0.05971 |
| 2 | backward_elimination | 7 | paired | -0.13397 | -0.06917 |
| 2 | best_party | 7 | paired | -0.25059 | -0.18689 |
| 2 | cost_aware | 7 | paired | -0.13959 | -0.07620 |
| 2 | diversity_selection | 7 | paired | -0.13397 | -0.06917 |
| 2 | dynamic_selection | 7 | paired | -0.13202 | -0.06432 |
| 2 | equal_weights | 7 | paired | -0.14535 | -0.06900 |
| 2 | exhaustive_selection | 7 | paired | -0.13397 | -0.06917 |
| 2 | forward_selection | 7 | paired | -0.13397 | -0.06917 |
| 2 | learned_weights | 7 | paired | -0.14746 | -0.07862 |
| 2 | stacking | 7 | paired | -0.02497 | -0.02327 |
| 2 | threshold | 7 | paired | -0.15927 | -0.09066 |
| 2 | top_k | 7 | paired | -0.13397 | -0.06917 |
| 4 | – | 7 | paired | -0.32571 | -0.21752 |
| 5 | – | 3 | paired | -0.26488 | -0.18067 |
| 6 | – | 9 | paired | -0.30488 | -0.19231 |
| 8 | backward_elimination | 9 | paired | -0.14429 | -0.07321 |
| 8 | best_party | 9 | paired | -0.24024 | -0.18706 |
| 8 | cost_aware | 9 | paired | -0.14553 | -0.08024 |
| 8 | diversity_selection | 9 | paired | -0.14429 | -0.07321 |
| 8 | dynamic_selection | 9 | paired | -0.12842 | -0.05810 |
| 8 | equal_weights | 9 | paired | -0.14369 | -0.06206 |
| 8 | exhaustive_selection | 9 | paired | -0.14429 | -0.07321 |
| 8 | forward_selection | 9 | paired | -0.14429 | -0.07321 |
| 8 | learned_weights | 9 | paired | -0.14464 | -0.06610 |
| 8 | stacking | 9 | paired | -0.02015 | -0.01551 |
| 8 | threshold | 9 | paired | -0.16134 | -0.09769 |
| 8 | top_k | 9 | paired | -0.14369 | -0.06206 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02214 | -0.01832 |
| xgboost | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14855 | -0.07272 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13898 | -0.06736 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12976 | -0.05985 |
| xgboost | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13898 | -0.06736 |
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13898 | -0.06736 |
| xgboost | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13878 | -0.06364 |
| xgboost | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.29849 | -0.19683 |
| xgboost | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14127 | -0.07205 |
| xgboost | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.23962 | -0.17230 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13898 | -0.06736 |
| xgboost | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15679 | -0.08694 |
| xgboost | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14691 | -0.06531 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 26.9596 | – | backward_elimination 1.9115, best_party 0.3496, cost_aware 1.7900, diversity_selection 1.5147, dynamic_selection 1.4074, equal_weights 1.7608, exhaustive_selection 1.5158, forward_selection 1.1745, learned_weights 1.9876, stacking 1.8936, threshold 0.5847, top_k 0.7616 | 10936320 | – |
| 2 | – | – | 28.6179 | – | backward_elimination 1.0026, best_party 0.3488, cost_aware 0.6789, diversity_selection 0.9377, dynamic_selection 1.1104, equal_weights 1.7153, exhaustive_selection 1.4918, forward_selection 1.0609, learned_weights 1.2557, stacking 0.9004, threshold 0.3452, top_k 0.7185 | 11542528 | – |
| 3 | – | – | 14.6145 | 0.5463 | – | – | – |
| 4 | – | – | 0.1131 | 0.2806 | – | 1544192 | – |
| 5 | – | – | 0.1099 | 0.6331 | – | 1277952 | – |
| 6 | – | – | 0.0845 | 0.6300 | – | 1335296 | – |
| 7 | – | – | 9.4570 | 0.3349 | – | – | – |
| 8 | – | – | 28.5275 | – | backward_elimination 0.7696, best_party 0.2435, cost_aware 0.6099, diversity_selection 0.9459, dynamic_selection 1.2511, equal_weights 1.2259, exhaustive_selection 0.9066, forward_selection 0.9622, learned_weights 0.9524, stacking 1.0272, threshold 0.6367, top_k 2.0868 | 11444224 | – |
| 9 | – | – | 13.2140 | 0.3856 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
