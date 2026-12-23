# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 2 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62272 | 0.74099 |
| 2 | forest-cover-type | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62272 | 0.74099 |
| 2 | forest-cover-type | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62272 | 0.74099 |
| 2 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62272 | 0.74099 |
| 2 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54686 | 0.74120 |
| 2 | forest-cover-type | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31523 | 0.66719 |
| 2 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62272 | 0.74099 |
| 2 | forest-cover-type | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62272 | 0.74099 |
| 2 | forest-cover-type | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62272 | 0.74099 |
| 2 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68667 | 0.77492 |
| 2 | forest-cover-type | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62272 | 0.74099 |
| 2 | forest-cover-type | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62272 | 0.74099 |
| 3 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 4 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.63611 | 0.74956 |
| 4 | forest-cover-type | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.63611 | 0.74956 |
| 4 | forest-cover-type | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.63611 | 0.74956 |
| 4 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.63611 | 0.74956 |
| 4 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56723 | 0.75048 |
| 4 | forest-cover-type | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.29519 | 0.67262 |
| 4 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.63611 | 0.74956 |
| 4 | forest-cover-type | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.63611 | 0.74956 |
| 4 | forest-cover-type | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.63611 | 0.74956 |
| 4 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69357 | 0.77903 |
| 4 | forest-cover-type | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.63611 | 0.74956 |
| 4 | forest-cover-type | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.63611 | 0.74956 |
| 5 | forest-cover-type | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.22691 | 0.54230 |
| 6 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56320 | 0.71609 |
| 6 | forest-cover-type | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56320 | 0.71609 |
| 6 | forest-cover-type | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56320 | 0.71609 |
| 6 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56320 | 0.71609 |
| 6 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49936 | 0.72488 |
| 6 | forest-cover-type | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30540 | 0.67533 |
| 6 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56320 | 0.71609 |
| 6 | forest-cover-type | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56320 | 0.71609 |
| 6 | forest-cover-type | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56320 | 0.71609 |
| 6 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64728 | 0.75437 |
| 6 | forest-cover-type | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56320 | 0.71609 |
| 6 | forest-cover-type | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56320 | 0.71609 |
| 7 | forest-cover-type | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.22531 | 0.51482 |
| 8 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 9 | forest-cover-type | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.11592 | 0.49038 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.12513 | -0.07175 |
| 2 | best_party | 1 | paired | -0.12513 | -0.07175 |
| 2 | cost_aware | 1 | paired | -0.12513 | -0.07175 |
| 2 | diversity_selection | 1 | paired | -0.12513 | -0.07175 |
| 2 | dynamic_selection | 1 | paired | -0.20099 | -0.07153 |
| 2 | equal_weights | 1 | paired | -0.43263 | -0.14555 |
| 2 | exhaustive_selection | 1 | paired | -0.12513 | -0.07175 |
| 2 | forward_selection | 1 | paired | -0.12513 | -0.07175 |
| 2 | learned_weights | 1 | paired | -0.12513 | -0.07175 |
| 2 | stacking | 1 | paired | -0.06119 | -0.03781 |
| 2 | threshold | 1 | paired | -0.12513 | -0.07175 |
| 2 | top_k | 1 | paired | -0.12513 | -0.07175 |
| 4 | backward_elimination | 8 | paired | -0.11473 | -0.06152 |
| 4 | best_party | 8 | paired | -0.11473 | -0.06152 |
| 4 | cost_aware | 8 | paired | -0.11473 | -0.06152 |
| 4 | diversity_selection | 8 | paired | -0.11473 | -0.06152 |
| 4 | dynamic_selection | 8 | paired | -0.18361 | -0.06060 |
| 4 | equal_weights | 8 | paired | -0.45564 | -0.13846 |
| 4 | exhaustive_selection | 8 | paired | -0.11473 | -0.06152 |
| 4 | forward_selection | 8 | paired | -0.11473 | -0.06152 |
| 4 | learned_weights | 8 | paired | -0.11473 | -0.06152 |
| 4 | stacking | 8 | paired | -0.05727 | -0.03205 |
| 4 | threshold | 8 | paired | -0.11473 | -0.06152 |
| 4 | top_k | 8 | paired | -0.11473 | -0.06152 |
| 5 | – | 1 | paired | -0.52095 | -0.27043 |
| 6 | backward_elimination | 3 | paired | -0.18937 | -0.09233 |
| 6 | best_party | 3 | paired | -0.18937 | -0.09233 |
| 6 | cost_aware | 3 | paired | -0.18937 | -0.09233 |
| 6 | diversity_selection | 3 | paired | -0.18937 | -0.09233 |
| 6 | dynamic_selection | 3 | paired | -0.25321 | -0.08354 |
| 6 | equal_weights | 3 | paired | -0.44717 | -0.13309 |
| 6 | exhaustive_selection | 3 | paired | -0.18937 | -0.09233 |
| 6 | forward_selection | 3 | paired | -0.18937 | -0.09233 |
| 6 | learned_weights | 3 | paired | -0.18937 | -0.09233 |
| 6 | stacking | 3 | paired | -0.10529 | -0.05405 |
| 6 | threshold | 3 | paired | -0.18937 | -0.09233 |
| 6 | top_k | 3 | paired | -0.18937 | -0.09233 |
| 7 | – | 3 | paired | -0.52726 | -0.29360 |
| 9 | – | 8 | paired | -0.63491 | -0.32070 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21261 | -0.07189 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.44515 | -0.13903 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14308 | -0.07520 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14308 | -0.07520 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14308 | -0.07520 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14308 | -0.07520 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14308 | -0.07520 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14308 | -0.07520 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14308 | -0.07520 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14308 | -0.07520 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14308 | -0.07520 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.56104 | -0.29491 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07458 | -0.04130 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 46.2204 | 2.2554 | – | – | – |
| 2 | – | – | 131.7284 | – | backward_elimination 1.5495, best_party 1.4222, cost_aware 1.3896, diversity_selection 1.5354, dynamic_selection 6.8262, equal_weights 7.6918, exhaustive_selection 1.5050, forward_selection 1.3598, learned_weights 6.8973, stacking 6.3187, threshold 1.4013, top_k 1.4782 | 18690048 | – |
| 3 | – | – | 41.8370 | 2.4044 | – | – | – |
| 4 | – | – | 123.8740 | – | backward_elimination 1.5846, best_party 1.5799, cost_aware 2.0857, diversity_selection 1.3430, dynamic_selection 6.2301, equal_weights 6.7027, exhaustive_selection 1.4389, forward_selection 1.4040, learned_weights 7.1859, stacking 6.5981, threshold 1.2884, top_k 1.4592 | 19353600 | – |
| 5 | – | – | 0.1923 | 1.7560 | – | 15630336 | – |
| 6 | – | – | 114.4871 | – | backward_elimination 1.3884, best_party 1.4511, cost_aware 1.4424, diversity_selection 1.4585, dynamic_selection 6.9090, equal_weights 6.2625, exhaustive_selection 1.3878, forward_selection 1.3233, learned_weights 6.2159, stacking 6.0563, threshold 1.5320, top_k 1.3985 | 17494016 | – |
| 7 | – | – | 0.2400 | 2.1297 | – | 11890688 | – |
| 8 | – | – | 45.3060 | 2.1471 | – | – | – |
| 9 | – | – | 0.2890 | 1.6143 | – | 15958016 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
