# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89789 | 0.99175 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90124 | 0.99194 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90124 | 0.99194 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89789 | 0.99175 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89478 | 0.99169 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89789 | 0.99175 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89789 | 0.99175 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89789 | 0.99175 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89759 | 0.99175 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89882 | 0.99181 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89789 | 0.99175 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89789 | 0.99175 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90926 | 0.99262 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90701 | 0.99238 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90701 | 0.99238 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90926 | 0.99262 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90414 | 0.99231 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90926 | 0.99262 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90926 | 0.99262 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90926 | 0.99262 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90979 | 0.99262 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90990 | 0.99269 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90926 | 0.99262 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90926 | 0.99262 |
| 4 | scania-aps-failure | xgboost | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89270 | 0.99113 |
| 5 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 6 | scania-aps-failure | xgboost | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90486 | 0.99219 |
| 7 | scania-aps-failure | xgboost | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90124 | 0.99194 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89697 | 0.99169 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89697 | 0.99169 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89697 | 0.99169 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89697 | 0.99169 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90141 | 0.99219 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90745 | 0.99250 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89697 | 0.99169 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89697 | 0.99169 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90311 | 0.99213 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90535 | 0.99238 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.90745 | 0.99250 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89697 | 0.99169 |
| 9 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.01190 | -0.00087 |
| 2 | best_party | 9 | paired | -0.00855 | -0.00069 |
| 2 | cost_aware | 9 | paired | -0.00855 | -0.00069 |
| 2 | diversity_selection | 9 | paired | -0.01190 | -0.00087 |
| 2 | dynamic_selection | 9 | paired | -0.01502 | -0.00094 |
| 2 | equal_weights | 9 | paired | -0.01190 | -0.00087 |
| 2 | exhaustive_selection | 9 | paired | -0.01190 | -0.00087 |
| 2 | forward_selection | 9 | paired | -0.01190 | -0.00087 |
| 2 | learned_weights | 9 | paired | -0.01220 | -0.00087 |
| 2 | stacking | 9 | paired | -0.01098 | -0.00081 |
| 2 | threshold | 9 | paired | -0.01190 | -0.00087 |
| 2 | top_k | 9 | paired | -0.01190 | -0.00087 |
| 3 | backward_elimination | 5 | paired | -0.00689 | -0.00050 |
| 3 | best_party | 5 | paired | -0.00915 | -0.00075 |
| 3 | cost_aware | 5 | paired | -0.00915 | -0.00075 |
| 3 | diversity_selection | 5 | paired | -0.00689 | -0.00050 |
| 3 | dynamic_selection | 5 | paired | -0.01201 | -0.00081 |
| 3 | equal_weights | 5 | paired | -0.00689 | -0.00050 |
| 3 | exhaustive_selection | 5 | paired | -0.00689 | -0.00050 |
| 3 | forward_selection | 5 | paired | -0.00689 | -0.00050 |
| 3 | learned_weights | 5 | paired | -0.00636 | -0.00050 |
| 3 | stacking | 5 | paired | -0.00626 | -0.00044 |
| 3 | threshold | 5 | paired | -0.00689 | -0.00050 |
| 3 | top_k | 5 | paired | -0.00689 | -0.00050 |
| 4 | – | 5 | paired | -0.02345 | -0.00200 |
| 6 | – | 1 | paired | -0.01297 | -0.00094 |
| 7 | – | 9 | paired | -0.00855 | -0.00069 |
| 8 | backward_elimination | 1 | paired | -0.02087 | -0.00144 |
| 8 | best_party | 1 | paired | -0.02087 | -0.00144 |
| 8 | cost_aware | 1 | paired | -0.02087 | -0.00144 |
| 8 | diversity_selection | 1 | paired | -0.02087 | -0.00144 |
| 8 | dynamic_selection | 1 | paired | -0.01643 | -0.00094 |
| 8 | equal_weights | 1 | paired | -0.01038 | -0.00062 |
| 8 | exhaustive_selection | 1 | paired | -0.02087 | -0.00144 |
| 8 | forward_selection | 1 | paired | -0.02087 | -0.00144 |
| 8 | learned_weights | 1 | paired | -0.01472 | -0.00100 |
| 8 | stacking | 1 | paired | -0.01249 | -0.00075 |
| 8 | threshold | 1 | paired | -0.01038 | -0.00062 |
| 8 | top_k | 1 | paired | -0.02087 | -0.00144 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01322 | -0.00094 |
| xgboost | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01286 | -0.00096 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01322 | -0.00094 |
| xgboost | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01499 | -0.00121 |
| xgboost | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00973 | -0.00067 |
| xgboost | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01110 | -0.00079 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01448 | -0.00090 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01286 | -0.00096 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01322 | -0.00094 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01322 | -0.00094 |
| xgboost | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01322 | -0.00094 |
| xgboost | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00973 | -0.00067 |
| xgboost | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00991 | -0.00067 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.5684 | 0.0823 | – | – | – |
| 2 | – | – | 2.7798 | – | backward_elimination 0.0972, best_party 0.0410, cost_aware 0.0409, diversity_selection 0.0810, dynamic_selection 0.0813, equal_weights 0.0809, exhaustive_selection 0.0835, forward_selection 0.0814, learned_weights 0.0821, stacking 0.0959, threshold 0.0855, top_k 0.0829 | – | – |
| 3 | – | – | 3.2860 | – | backward_elimination 0.0821, best_party 0.0409, cost_aware 0.0416, diversity_selection 0.0803, dynamic_selection 0.0812, equal_weights 0.0962, exhaustive_selection 0.0805, forward_selection 0.0809, learned_weights 0.0802, stacking 0.0803, threshold 0.0805, top_k 0.0809 | – | – |
| 4 | – | – | 0.0146 | 0.0733 | – | – | – |
| 5 | – | – | 3.4083 | 0.0804 | – | – | – |
| 6 | – | – | 0.0157 | 0.0808 | – | – | – |
| 7 | – | – | 0.0111 | 0.0535 | – | – | – |
| 8 | – | – | 3.2755 | – | backward_elimination 0.0410, best_party 0.0401, cost_aware 0.0431, diversity_selection 0.0406, dynamic_selection 0.0811, equal_weights 0.0800, exhaustive_selection 0.0404, forward_selection 0.0405, learned_weights 0.0965, stacking 0.0850, threshold 0.0814, top_k 0.0420 | – | – |
| 9 | – | – | 4.3998 | 0.0920 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
