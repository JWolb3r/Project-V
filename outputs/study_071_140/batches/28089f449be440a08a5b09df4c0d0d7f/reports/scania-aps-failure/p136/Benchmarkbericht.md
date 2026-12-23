# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88884 | 0.99113 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90162 | 0.99206 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89850 | 0.99175 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89850 | 0.99175 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90162 | 0.99206 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89128 | 0.99144 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89479 | 0.99162 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90162 | 0.99206 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90162 | 0.99206 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89914 | 0.99187 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90095 | 0.99194 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89479 | 0.99162 |
| 2 | scania-aps-failure | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89850 | 0.99175 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91285 | 0.99287 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90746 | 0.99231 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90746 | 0.99231 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91285 | 0.99287 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90598 | 0.99244 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91132 | 0.99275 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91285 | 0.99287 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91285 | 0.99287 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91132 | 0.99275 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91776 | 0.99319 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91132 | 0.99275 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91285 | 0.99287 |
| 4 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 5 | scania-aps-failure | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89512 | 0.99144 |
| 6 | scania-aps-failure | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90746 | 0.99231 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90418 | 0.99206 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89512 | 0.99144 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89512 | 0.99144 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90418 | 0.99206 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90772 | 0.99250 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91235 | 0.99275 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90418 | 0.99206 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90418 | 0.99206 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91184 | 0.99275 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90772 | 0.99250 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.91235 | 0.99275 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90418 | 0.99206 |
| 8 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 9 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.02095 | -0.00150 |
| 2 | backward_elimination | 9 | paired | -0.00818 | -0.00056 |
| 2 | best_party | 9 | paired | -0.01130 | -0.00087 |
| 2 | cost_aware | 9 | paired | -0.01130 | -0.00087 |
| 2 | diversity_selection | 9 | paired | -0.00818 | -0.00056 |
| 2 | dynamic_selection | 9 | paired | -0.01851 | -0.00119 |
| 2 | equal_weights | 9 | paired | -0.01501 | -0.00100 |
| 2 | exhaustive_selection | 9 | paired | -0.00818 | -0.00056 |
| 2 | forward_selection | 9 | paired | -0.00818 | -0.00056 |
| 2 | learned_weights | 9 | paired | -0.01065 | -0.00075 |
| 2 | stacking | 9 | paired | -0.00884 | -0.00069 |
| 2 | threshold | 9 | paired | -0.01501 | -0.00100 |
| 2 | top_k | 9 | paired | -0.01130 | -0.00087 |
| 3 | backward_elimination | 8 | paired | -0.00330 | -0.00025 |
| 3 | best_party | 8 | paired | -0.00869 | -0.00081 |
| 3 | cost_aware | 8 | paired | -0.00869 | -0.00081 |
| 3 | diversity_selection | 8 | paired | -0.00330 | -0.00025 |
| 3 | dynamic_selection | 8 | paired | -0.01017 | -0.00069 |
| 3 | equal_weights | 8 | paired | -0.00483 | -0.00038 |
| 3 | exhaustive_selection | 8 | paired | -0.00330 | -0.00025 |
| 3 | forward_selection | 8 | paired | -0.00330 | -0.00025 |
| 3 | learned_weights | 8 | paired | -0.00483 | -0.00038 |
| 3 | stacking | 8 | paired | +0.00160 | +0.00006 |
| 3 | threshold | 8 | paired | -0.00483 | -0.00038 |
| 3 | top_k | 8 | paired | -0.00330 | -0.00025 |
| 5 | – | 4 | paired | -0.02272 | -0.00169 |
| 6 | – | 8 | paired | -0.00869 | -0.00081 |
| 7 | backward_elimination | 4 | paired | -0.01366 | -0.00106 |
| 7 | best_party | 4 | paired | -0.02272 | -0.00169 |
| 7 | cost_aware | 4 | paired | -0.02272 | -0.00169 |
| 7 | diversity_selection | 4 | paired | -0.01366 | -0.00106 |
| 7 | dynamic_selection | 4 | paired | -0.01011 | -0.00062 |
| 7 | equal_weights | 4 | paired | -0.00548 | -0.00038 |
| 7 | exhaustive_selection | 4 | paired | -0.01366 | -0.00106 |
| 7 | forward_selection | 4 | paired | -0.01366 | -0.00106 |
| 7 | learned_weights | 4 | paired | -0.00600 | -0.00038 |
| 7 | stacking | 4 | paired | -0.01011 | -0.00062 |
| 7 | threshold | 4 | paired | -0.00548 | -0.00038 |
| 7 | top_k | 4 | paired | -0.01366 | -0.00106 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01746 | -0.00133 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00838 | -0.00063 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00844 | -0.00058 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01424 | -0.00113 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00838 | -0.00063 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00838 | -0.00063 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00844 | -0.00058 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01424 | -0.00113 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00838 | -0.00063 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00716 | -0.00050 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01293 | -0.00083 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00578 | -0.00042 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00942 | -0.00073 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0092 | 0.0438 | – | – | – |
| 2 | – | – | 3.8564 | – | backward_elimination 0.0779, best_party 0.0402, cost_aware 0.0435, diversity_selection 0.0854, dynamic_selection 0.1294, equal_weights 0.1199, exhaustive_selection 0.0807, forward_selection 0.0977, learned_weights 0.2048, stacking 0.1667, threshold 0.1307, top_k 0.0407 | – | – |
| 3 | – | – | 2.6826 | – | backward_elimination 0.0871, best_party 0.0439, cost_aware 0.0445, diversity_selection 0.0716, dynamic_selection 0.1255, equal_weights 0.1237, exhaustive_selection 0.0723, forward_selection 0.0712, learned_weights 0.0988, stacking 0.1074, threshold 0.1040, top_k 0.0760 | – | – |
| 4 | – | – | 3.8552 | 0.0815 | – | – | – |
| 5 | – | – | 0.0087 | 0.0434 | – | – | – |
| 6 | – | – | 0.0089 | 0.0428 | – | – | – |
| 7 | – | – | 2.6715 | – | backward_elimination 0.1142, best_party 0.0657, cost_aware 0.0679, diversity_selection 0.0984, dynamic_selection 0.1289, equal_weights 0.1152, exhaustive_selection 0.0693, forward_selection 0.0713, learned_weights 0.0980, stacking 0.0970, threshold 0.0973, top_k 0.0662 | – | – |
| 8 | – | – | 3.4920 | 0.0815 | – | – | – |
| 9 | – | – | 3.5030 | 0.1089 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
