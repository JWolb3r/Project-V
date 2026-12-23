# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 2 | scania-aps-failure | xgboost | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90124 | 0.99194 |
| 3 | scania-aps-failure | xgboost | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90486 | 0.99219 |
| 4 | scania-aps-failure | xgboost | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89270 | 0.99113 |
| 5 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89789 | 0.99175 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90124 | 0.99194 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90124 | 0.99194 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89789 | 0.99175 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89478 | 0.99169 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89789 | 0.99175 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89789 | 0.99175 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89789 | 0.99175 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89759 | 0.99175 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89882 | 0.99181 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89789 | 0.99175 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89789 | 0.99175 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89697 | 0.99169 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89697 | 0.99169 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89697 | 0.99169 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89697 | 0.99169 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90141 | 0.99219 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90745 | 0.99250 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89697 | 0.99169 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89697 | 0.99169 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90311 | 0.99213 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90535 | 0.99238 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90745 | 0.99250 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89697 | 0.99169 |
| 8 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90926 | 0.99262 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90701 | 0.99238 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90701 | 0.99238 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90926 | 0.99262 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90414 | 0.99231 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90926 | 0.99262 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90926 | 0.99262 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90926 | 0.99262 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90979 | 0.99262 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90990 | 0.99269 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90926 | 0.99262 |
| 9 | scania-aps-failure | xgboost | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.90926 | 0.99262 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.00855 | -0.00069 |
| 3 | – | 1 | paired | -0.01297 | -0.00094 |
| 4 | – | 5 | paired | -0.02345 | -0.00200 |
| 6 | backward_elimination | 8 | paired | -0.01190 | -0.00087 |
| 6 | best_party | 8 | paired | -0.00855 | -0.00069 |
| 6 | cost_aware | 8 | paired | -0.00855 | -0.00069 |
| 6 | diversity_selection | 8 | paired | -0.01190 | -0.00087 |
| 6 | dynamic_selection | 8 | paired | -0.01502 | -0.00094 |
| 6 | equal_weights | 8 | paired | -0.01190 | -0.00087 |
| 6 | exhaustive_selection | 8 | paired | -0.01190 | -0.00087 |
| 6 | forward_selection | 8 | paired | -0.01190 | -0.00087 |
| 6 | learned_weights | 8 | paired | -0.01220 | -0.00087 |
| 6 | stacking | 8 | paired | -0.01098 | -0.00081 |
| 6 | threshold | 8 | paired | -0.01190 | -0.00087 |
| 6 | top_k | 8 | paired | -0.01190 | -0.00087 |
| 7 | backward_elimination | 1 | paired | -0.02087 | -0.00144 |
| 7 | best_party | 1 | paired | -0.02087 | -0.00144 |
| 7 | cost_aware | 1 | paired | -0.02087 | -0.00144 |
| 7 | diversity_selection | 1 | paired | -0.02087 | -0.00144 |
| 7 | dynamic_selection | 1 | paired | -0.01643 | -0.00094 |
| 7 | equal_weights | 1 | paired | -0.01038 | -0.00062 |
| 7 | exhaustive_selection | 1 | paired | -0.02087 | -0.00144 |
| 7 | forward_selection | 1 | paired | -0.02087 | -0.00144 |
| 7 | learned_weights | 1 | paired | -0.01472 | -0.00100 |
| 7 | stacking | 1 | paired | -0.01249 | -0.00075 |
| 7 | threshold | 1 | paired | -0.01038 | -0.00062 |
| 7 | top_k | 1 | paired | -0.02087 | -0.00144 |
| 9 | backward_elimination | 5 | paired | -0.00689 | -0.00050 |
| 9 | best_party | 5 | paired | -0.00915 | -0.00075 |
| 9 | cost_aware | 5 | paired | -0.00915 | -0.00075 |
| 9 | diversity_selection | 5 | paired | -0.00689 | -0.00050 |
| 9 | dynamic_selection | 5 | paired | -0.01201 | -0.00081 |
| 9 | equal_weights | 5 | paired | -0.00689 | -0.00050 |
| 9 | exhaustive_selection | 5 | paired | -0.00689 | -0.00050 |
| 9 | forward_selection | 5 | paired | -0.00689 | -0.00050 |
| 9 | learned_weights | 5 | paired | -0.00636 | -0.00050 |
| 9 | stacking | 5 | paired | -0.00626 | -0.00044 |
| 9 | threshold | 5 | paired | -0.00689 | -0.00050 |
| 9 | top_k | 5 | paired | -0.00689 | -0.00050 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00991 | -0.00067 |
| xgboost | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01322 | -0.00094 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01322 | -0.00094 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01322 | -0.00094 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01286 | -0.00096 |
| xgboost | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00973 | -0.00067 |
| xgboost | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01110 | -0.00079 |
| xgboost | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01286 | -0.00096 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01448 | -0.00090 |
| xgboost | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01322 | -0.00094 |
| xgboost | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00973 | -0.00067 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01322 | -0.00094 |
| xgboost | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01499 | -0.00121 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.5904 | 0.0933 | – | – | – |
| 2 | – | – | 0.0113 | 0.0523 | – | – | – |
| 3 | – | – | 0.0231 | 0.0805 | – | – | – |
| 4 | – | – | 0.0151 | 0.0728 | – | – | – |
| 5 | – | – | 3.4317 | 0.0864 | – | – | – |
| 6 | – | – | 2.7714 | – | backward_elimination 0.0963, best_party 0.0407, cost_aware 0.0404, diversity_selection 0.0825, dynamic_selection 0.0851, equal_weights 0.0815, exhaustive_selection 0.0845, forward_selection 0.0811, learned_weights 0.0862, stacking 0.0980, threshold 0.0813, top_k 0.0834 | – | – |
| 7 | – | – | 3.2488 | – | backward_elimination 0.0407, best_party 0.0404, cost_aware 0.0406, diversity_selection 0.0404, dynamic_selection 0.0814, equal_weights 0.0800, exhaustive_selection 0.0399, forward_selection 0.0403, learned_weights 0.0951, stacking 0.0804, threshold 0.0801, top_k 0.0407 | – | – |
| 8 | – | – | 4.3913 | 0.0897 | – | – | – |
| 9 | – | – | 3.2735 | – | backward_elimination 0.0809, best_party 0.0408, cost_aware 0.0404, diversity_selection 0.0964, dynamic_selection 0.0814, equal_weights 0.0803, exhaustive_selection 0.0802, forward_selection 0.0805, learned_weights 0.0873, stacking 0.0822, threshold 0.0823, top_k 0.0988 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
