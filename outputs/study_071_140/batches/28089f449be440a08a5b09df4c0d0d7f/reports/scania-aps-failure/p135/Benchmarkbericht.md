# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90418 | 0.99206 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89512 | 0.99144 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89512 | 0.99144 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90418 | 0.99206 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90772 | 0.99250 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91235 | 0.99275 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90418 | 0.99206 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90418 | 0.99206 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91184 | 0.99275 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90772 | 0.99250 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91235 | 0.99275 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90418 | 0.99206 |
| 2 | scania-aps-failure | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88884 | 0.99113 |
| 3 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 4 | scania-aps-failure | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89512 | 0.99144 |
| 5 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91285 | 0.99287 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90746 | 0.99231 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90746 | 0.99231 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91285 | 0.99287 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90598 | 0.99244 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91132 | 0.99275 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91285 | 0.99287 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91285 | 0.99287 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91132 | 0.99275 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91776 | 0.99319 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91132 | 0.99275 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91285 | 0.99287 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90162 | 0.99206 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89850 | 0.99175 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89850 | 0.99175 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90162 | 0.99206 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89128 | 0.99144 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89479 | 0.99162 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90162 | 0.99206 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90162 | 0.99206 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89914 | 0.99187 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90095 | 0.99194 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89479 | 0.99162 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89850 | 0.99175 |
| 8 | scania-aps-failure | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90746 | 0.99231 |
| 9 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.01366 | -0.00106 |
| 1 | best_party | 3 | paired | -0.02272 | -0.00169 |
| 1 | cost_aware | 3 | paired | -0.02272 | -0.00169 |
| 1 | diversity_selection | 3 | paired | -0.01366 | -0.00106 |
| 1 | dynamic_selection | 3 | paired | -0.01011 | -0.00062 |
| 1 | equal_weights | 3 | paired | -0.00548 | -0.00038 |
| 1 | exhaustive_selection | 3 | paired | -0.01366 | -0.00106 |
| 1 | forward_selection | 3 | paired | -0.01366 | -0.00106 |
| 1 | learned_weights | 3 | paired | -0.00600 | -0.00038 |
| 1 | stacking | 3 | paired | -0.01011 | -0.00062 |
| 1 | threshold | 3 | paired | -0.00548 | -0.00038 |
| 1 | top_k | 3 | paired | -0.01366 | -0.00106 |
| 2 | – | 9 | paired | -0.02095 | -0.00150 |
| 4 | – | 3 | paired | -0.02272 | -0.00169 |
| 6 | backward_elimination | 5 | paired | -0.00330 | -0.00025 |
| 6 | best_party | 5 | paired | -0.00869 | -0.00081 |
| 6 | cost_aware | 5 | paired | -0.00869 | -0.00081 |
| 6 | diversity_selection | 5 | paired | -0.00330 | -0.00025 |
| 6 | dynamic_selection | 5 | paired | -0.01017 | -0.00069 |
| 6 | equal_weights | 5 | paired | -0.00483 | -0.00038 |
| 6 | exhaustive_selection | 5 | paired | -0.00330 | -0.00025 |
| 6 | forward_selection | 5 | paired | -0.00330 | -0.00025 |
| 6 | learned_weights | 5 | paired | -0.00483 | -0.00038 |
| 6 | stacking | 5 | paired | +0.00160 | +0.00006 |
| 6 | threshold | 5 | paired | -0.00483 | -0.00038 |
| 6 | top_k | 5 | paired | -0.00330 | -0.00025 |
| 7 | backward_elimination | 9 | paired | -0.00818 | -0.00056 |
| 7 | best_party | 9 | paired | -0.01130 | -0.00087 |
| 7 | cost_aware | 9 | paired | -0.01130 | -0.00087 |
| 7 | diversity_selection | 9 | paired | -0.00818 | -0.00056 |
| 7 | dynamic_selection | 9 | paired | -0.01851 | -0.00119 |
| 7 | equal_weights | 9 | paired | -0.01501 | -0.00100 |
| 7 | exhaustive_selection | 9 | paired | -0.00818 | -0.00056 |
| 7 | forward_selection | 9 | paired | -0.00818 | -0.00056 |
| 7 | learned_weights | 9 | paired | -0.01065 | -0.00075 |
| 7 | stacking | 9 | paired | -0.00884 | -0.00069 |
| 7 | threshold | 9 | paired | -0.01501 | -0.00100 |
| 7 | top_k | 9 | paired | -0.01130 | -0.00087 |
| 8 | – | 5 | paired | -0.00869 | -0.00081 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01424 | -0.00113 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01746 | -0.00133 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00838 | -0.00063 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00942 | -0.00073 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00578 | -0.00042 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01424 | -0.00113 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00844 | -0.00058 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00838 | -0.00063 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00716 | -0.00050 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00838 | -0.00063 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00838 | -0.00063 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00844 | -0.00058 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01293 | -0.00083 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.6548 | – | backward_elimination 0.0705, best_party 0.0381, cost_aware 0.0375, diversity_selection 0.1057, dynamic_selection 0.1264, equal_weights 0.1236, exhaustive_selection 0.0811, forward_selection 0.0814, learned_weights 0.1606, stacking 0.1942, threshold 0.1556, top_k 0.0832 | – | – |
| 2 | – | – | 0.0087 | 0.0440 | – | – | – |
| 3 | – | – | 3.8630 | 0.0814 | – | – | – |
| 4 | – | – | 0.0087 | 0.0442 | – | – | – |
| 5 | – | – | 3.5109 | 0.0821 | – | – | – |
| 6 | – | – | 2.6768 | – | backward_elimination 0.0831, best_party 0.0365, cost_aware 0.0429, diversity_selection 0.0913, dynamic_selection 0.1195, equal_weights 0.1044, exhaustive_selection 0.0652, forward_selection 0.0703, learned_weights 0.1136, stacking 0.1046, threshold 0.1119, top_k 0.1263 | – | – |
| 7 | – | – | 3.8654 | – | backward_elimination 0.0994, best_party 0.0624, cost_aware 0.1042, diversity_selection 0.1050, dynamic_selection 0.1417, equal_weights 0.1174, exhaustive_selection 0.0756, forward_selection 0.0704, learned_weights 0.0975, stacking 0.0977, threshold 0.0966, top_k 0.0329 | – | – |
| 8 | – | – | 0.0090 | 0.0440 | – | – | – |
| 9 | – | – | 3.5019 | 0.1145 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
