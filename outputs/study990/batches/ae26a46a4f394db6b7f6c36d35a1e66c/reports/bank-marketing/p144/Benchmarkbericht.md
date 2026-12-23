# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60120 | 0.89207 |
| 2 | bank-marketing | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 3 | bank-marketing | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60489 | 0.88743 |
| 4 | bank-marketing | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60489 | 0.88743 |
| 4 | bank-marketing | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60489 | 0.88743 |
| 4 | bank-marketing | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60489 | 0.88743 |
| 4 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60489 | 0.88743 |
| 4 | bank-marketing | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60489 | 0.88743 |
| 4 | bank-marketing | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.55861 | 0.88953 |
| 4 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.63651 | 0.89285 |
| 4 | bank-marketing | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.55939 | 0.89108 |
| 4 | bank-marketing | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60489 | 0.88743 |
| 5 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 6 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 7 | bank-marketing | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62629 | 0.89185 |
| 7 | bank-marketing | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62629 | 0.89185 |
| 7 | bank-marketing | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62629 | 0.89185 |
| 7 | bank-marketing | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62629 | 0.89185 |
| 7 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46991 | 0.88311 |
| 7 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62629 | 0.89185 |
| 7 | bank-marketing | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62629 | 0.89185 |
| 7 | bank-marketing | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59428 | 0.89097 |
| 7 | bank-marketing | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62128 | 0.89097 |
| 7 | bank-marketing | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62629 | 0.89185 |
| 7 | bank-marketing | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62629 | 0.89185 |
| 8 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |
| 9 | bank-marketing | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60120 | 0.89207 |
| 9 | bank-marketing | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60120 | 0.89207 |
| 9 | bank-marketing | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60120 | 0.89207 |
| 9 | bank-marketing | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60120 | 0.89207 |
| 9 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 9 | bank-marketing | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 9 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60120 | 0.89207 |
| 9 | bank-marketing | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60120 | 0.89207 |
| 9 | bank-marketing | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52215 | 0.88665 |
| 9 | bank-marketing | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61949 | 0.88953 |
| 9 | bank-marketing | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54646 | 0.88997 |
| 9 | bank-marketing | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60120 | 0.89207 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.04325 | -0.00232 |
| 2 | – | 5 | paired | -0.17623 | -0.01062 |
| 3 | – | 6 | paired | -0.15895 | -0.00785 |
| 4 | backward_elimination | 6 | paired | -0.02299 | -0.00343 |
| 4 | best_party | 6 | paired | -0.02299 | -0.00343 |
| 4 | cost_aware | 6 | paired | -0.02299 | -0.00343 |
| 4 | diversity_selection | 6 | paired | -0.02299 | -0.00343 |
| 4 | dynamic_selection | 6 | paired | -0.15895 | -0.00785 |
| 4 | equal_weights | 6 | paired | -0.15895 | -0.00785 |
| 4 | exhaustive_selection | 6 | paired | -0.02299 | -0.00343 |
| 4 | forward_selection | 6 | paired | -0.02299 | -0.00343 |
| 4 | learned_weights | 6 | paired | -0.06927 | -0.00133 |
| 4 | stacking | 6 | paired | +0.00863 | +0.00199 |
| 4 | threshold | 6 | paired | -0.06849 | +0.00022 |
| 4 | top_k | 6 | paired | -0.02299 | -0.00343 |
| 7 | backward_elimination | 5 | paired | -0.01887 | -0.00177 |
| 7 | best_party | 5 | paired | -0.01887 | -0.00177 |
| 7 | cost_aware | 5 | paired | -0.01887 | -0.00177 |
| 7 | diversity_selection | 5 | paired | -0.01887 | -0.00177 |
| 7 | dynamic_selection | 5 | paired | -0.17623 | -0.01062 |
| 7 | equal_weights | 5 | paired | -0.17526 | -0.01051 |
| 7 | exhaustive_selection | 5 | paired | -0.01887 | -0.00177 |
| 7 | forward_selection | 5 | paired | -0.01887 | -0.00177 |
| 7 | learned_weights | 5 | paired | -0.05088 | -0.00265 |
| 7 | stacking | 5 | paired | -0.02388 | -0.00265 |
| 7 | threshold | 5 | paired | -0.01887 | -0.00177 |
| 7 | top_k | 5 | paired | -0.01887 | -0.00177 |
| 9 | backward_elimination | 8 | paired | -0.04325 | -0.00232 |
| 9 | best_party | 8 | paired | -0.04325 | -0.00232 |
| 9 | cost_aware | 8 | paired | -0.04325 | -0.00232 |
| 9 | diversity_selection | 8 | paired | -0.04325 | -0.00232 |
| 9 | dynamic_selection | 8 | paired | -0.17551 | -0.01139 |
| 9 | equal_weights | 8 | paired | -0.17551 | -0.01139 |
| 9 | exhaustive_selection | 8 | paired | -0.04325 | -0.00232 |
| 9 | forward_selection | 8 | paired | -0.04325 | -0.00232 |
| 9 | learned_weights | 8 | paired | -0.12230 | -0.00774 |
| 9 | stacking | 8 | paired | -0.02495 | -0.00487 |
| 9 | threshold | 8 | paired | -0.09799 | -0.00442 |
| 9 | top_k | 8 | paired | -0.04325 | -0.00232 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12614 | -0.00693 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02837 | -0.00251 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02837 | -0.00251 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17023 | -0.00995 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02837 | -0.00251 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01340 | -0.00184 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02837 | -0.00251 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02837 | -0.00251 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06178 | -0.00199 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02837 | -0.00251 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16991 | -0.00992 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08082 | -0.00391 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02837 | -0.00251 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0145 | 0.0336 | – | 806912 | – |
| 2 | – | – | 0.0147 | 0.0367 | – | 135168 | – |
| 3 | – | – | 0.0152 | 0.0372 | – | 40960 | – |
| 4 | – | – | 0.7619 | – | backward_elimination 0.0286, best_party 0.0276, cost_aware 0.0430, diversity_selection 0.0385, dynamic_selection 0.1514, equal_weights 0.1952, exhaustive_selection 0.0352, forward_selection 0.0503, learned_weights 0.1873, stacking 0.1834, threshold 0.0710, top_k 0.0293 | 5574656 | – |
| 5 | – | – | 0.4129 | 0.0588 | – | – | – |
| 6 | – | – | 0.5567 | 0.0520 | – | – | – |
| 7 | – | – | 0.7182 | – | backward_elimination 0.0356, best_party 0.0459, cost_aware 0.0453, diversity_selection 0.0426, dynamic_selection 0.1327, equal_weights 0.1434, exhaustive_selection 0.0308, forward_selection 0.0524, learned_weights 0.1826, stacking 0.1677, threshold 0.0421, top_k 0.0441 | 5480448 | – |
| 8 | – | – | 0.4998 | 0.0526 | – | – | – |
| 9 | – | – | 0.7682 | – | backward_elimination 0.0348, best_party 0.0308, cost_aware 0.0373, diversity_selection 0.0336, dynamic_selection 0.1773, equal_weights 0.2885, exhaustive_selection 0.0384, forward_selection 0.0428, learned_weights 0.1929, stacking 0.1531, threshold 0.0578, top_k 0.0359 | 5337088 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
