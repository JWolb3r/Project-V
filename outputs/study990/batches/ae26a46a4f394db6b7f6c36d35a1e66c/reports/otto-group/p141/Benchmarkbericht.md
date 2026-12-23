# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 2 | otto-group | xgboost | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60730 | 0.73820 |
| 2 | otto-group | xgboost | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51795 | 0.65498 |
| 2 | otto-group | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60730 | 0.73820 |
| 2 | otto-group | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60730 | 0.73820 |
| 2 | otto-group | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61716 | 0.74079 |
| 2 | otto-group | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59428 | 0.73303 |
| 2 | otto-group | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60730 | 0.73820 |
| 2 | otto-group | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60730 | 0.73820 |
| 2 | otto-group | xgboost | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59245 | 0.72447 |
| 2 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72470 | 0.78176 |
| 2 | otto-group | xgboost | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59623 | 0.72544 |
| 2 | otto-group | xgboost | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60730 | 0.73820 |
| 3 | otto-group | xgboost | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60353 | 0.72705 |
| 3 | otto-group | xgboost | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50758 | 0.61320 |
| 3 | otto-group | xgboost | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60229 | 0.72002 |
| 3 | otto-group | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60353 | 0.72705 |
| 3 | otto-group | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61940 | 0.74216 |
| 3 | otto-group | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60414 | 0.73820 |
| 3 | otto-group | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60353 | 0.72705 |
| 3 | otto-group | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60353 | 0.72705 |
| 3 | otto-group | xgboost | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60319 | 0.73416 |
| 3 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72767 | 0.78474 |
| 3 | otto-group | xgboost | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58649 | 0.70257 |
| 3 | otto-group | xgboost | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60414 | 0.73820 |
| 4 | otto-group | xgboost | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.44295 | 0.60795 |
| 5 | otto-group | xgboost | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48111 | 0.61724 |
| 6 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 7 | otto-group | xgboost | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42075 | 0.58153 |
| 8 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |
| 9 | otto-group | xgboost | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61249 | 0.72988 |
| 9 | otto-group | xgboost | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49587 | 0.61215 |
| 9 | otto-group | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60687 | 0.72285 |
| 9 | otto-group | xgboost | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61249 | 0.72988 |
| 9 | otto-group | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61444 | 0.73473 |
| 9 | otto-group | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60111 | 0.73004 |
| 9 | otto-group | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61249 | 0.72988 |
| 9 | otto-group | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61249 | 0.72988 |
| 9 | otto-group | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59900 | 0.72043 |
| 9 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72149 | 0.77578 |
| 9 | otto-group | xgboost | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58718 | 0.70839 |
| 9 | otto-group | xgboost | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61249 | 0.72988 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.13869 | -0.05971 |
| 2 | best_party | 1 | paired | -0.22803 | -0.14294 |
| 2 | cost_aware | 1 | paired | -0.13869 | -0.05971 |
| 2 | diversity_selection | 1 | paired | -0.13869 | -0.05971 |
| 2 | dynamic_selection | 1 | paired | -0.12883 | -0.05713 |
| 2 | equal_weights | 1 | paired | -0.15171 | -0.06488 |
| 2 | exhaustive_selection | 1 | paired | -0.13869 | -0.05971 |
| 2 | forward_selection | 1 | paired | -0.13869 | -0.05971 |
| 2 | learned_weights | 1 | paired | -0.15354 | -0.07345 |
| 2 | stacking | 1 | paired | -0.02129 | -0.01616 |
| 2 | threshold | 1 | paired | -0.14976 | -0.07248 |
| 2 | top_k | 1 | paired | -0.13869 | -0.05971 |
| 3 | backward_elimination | 8 | paired | -0.14429 | -0.07321 |
| 3 | best_party | 8 | paired | -0.24024 | -0.18706 |
| 3 | cost_aware | 8 | paired | -0.14553 | -0.08024 |
| 3 | diversity_selection | 8 | paired | -0.14429 | -0.07321 |
| 3 | dynamic_selection | 8 | paired | -0.12842 | -0.05810 |
| 3 | equal_weights | 8 | paired | -0.14369 | -0.06206 |
| 3 | exhaustive_selection | 8 | paired | -0.14429 | -0.07321 |
| 3 | forward_selection | 8 | paired | -0.14429 | -0.07321 |
| 3 | learned_weights | 8 | paired | -0.14464 | -0.06610 |
| 3 | stacking | 8 | paired | -0.02015 | -0.01551 |
| 3 | threshold | 8 | paired | -0.16134 | -0.09769 |
| 3 | top_k | 8 | paired | -0.14369 | -0.06206 |
| 4 | – | 8 | paired | -0.30488 | -0.19231 |
| 5 | – | 1 | paired | -0.26488 | -0.18067 |
| 7 | – | 6 | paired | -0.32571 | -0.21752 |
| 9 | backward_elimination | 6 | paired | -0.13397 | -0.06917 |
| 9 | best_party | 6 | paired | -0.25059 | -0.18689 |
| 9 | cost_aware | 6 | paired | -0.13959 | -0.07620 |
| 9 | diversity_selection | 6 | paired | -0.13397 | -0.06917 |
| 9 | dynamic_selection | 6 | paired | -0.13202 | -0.06432 |
| 9 | equal_weights | 6 | paired | -0.14535 | -0.06900 |
| 9 | exhaustive_selection | 6 | paired | -0.13397 | -0.06917 |
| 9 | forward_selection | 6 | paired | -0.13397 | -0.06917 |
| 9 | learned_weights | 6 | paired | -0.14746 | -0.07862 |
| 9 | stacking | 6 | paired | -0.02497 | -0.02327 |
| 9 | threshold | 6 | paired | -0.15927 | -0.09066 |
| 9 | top_k | 6 | paired | -0.13397 | -0.06917 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14691 | -0.06531 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12976 | -0.05985 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13898 | -0.06736 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13898 | -0.06736 |
| xgboost | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02214 | -0.01832 |
| xgboost | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.29849 | -0.19683 |
| xgboost | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13898 | -0.06736 |
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13898 | -0.06736 |
| xgboost | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14127 | -0.07205 |
| xgboost | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14855 | -0.07272 |
| xgboost | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15679 | -0.08694 |
| xgboost | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.23962 | -0.17230 |
| xgboost | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13878 | -0.06364 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 12.2432 | 0.7190 | – | – | – |
| 2 | – | – | 26.7676 | – | backward_elimination 1.1334, best_party 0.5875, cost_aware 0.8841, diversity_selection 1.2927, dynamic_selection 1.3547, equal_weights 1.9433, exhaustive_selection 1.5762, forward_selection 1.7483, learned_weights 2.1659, stacking 2.3093, threshold 1.1922, top_k 1.5450 | 11415552 | – |
| 3 | – | – | 24.1754 | – | backward_elimination 1.2593, best_party 0.2230, cost_aware 0.6410, diversity_selection 1.4071, dynamic_selection 2.0653, equal_weights 0.9912, exhaustive_selection 0.6616, forward_selection 0.8761, learned_weights 1.1790, stacking 1.1902, threshold 0.3666, top_k 1.0588 | 11038720 | – |
| 4 | – | – | 4.6803 | 0.2380 | – | 1486848 | – |
| 5 | – | – | 0.0979 | 0.3146 | – | 1789952 | – |
| 6 | – | – | 8.4893 | 0.2741 | – | – | – |
| 7 | – | – | 0.0775 | 0.2616 | – | 1576960 | – |
| 8 | – | – | 12.2081 | 0.2721 | – | – | – |
| 9 | – | – | 26.7506 | – | backward_elimination 1.0730, best_party 0.1878, cost_aware 0.4907, diversity_selection 0.9235, dynamic_selection 1.0725, equal_weights 0.8194, exhaustive_selection 0.9112, forward_selection 0.8759, learned_weights 0.9261, stacking 1.3414, threshold 0.5019, top_k 1.0511 | 11632640 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
