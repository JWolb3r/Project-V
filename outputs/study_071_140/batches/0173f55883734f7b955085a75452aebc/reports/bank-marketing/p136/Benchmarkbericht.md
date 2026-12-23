# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59818 | 0.89141 |
| 2 | bank-marketing | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60495 | 0.89108 |
| 2 | bank-marketing | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60495 | 0.89108 |
| 2 | bank-marketing | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60495 | 0.89108 |
| 2 | bank-marketing | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60495 | 0.89108 |
| 2 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.52548 | 0.88698 |
| 2 | bank-marketing | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.54744 | 0.88864 |
| 2 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60495 | 0.89108 |
| 2 | bank-marketing | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60495 | 0.89108 |
| 2 | bank-marketing | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.54441 | 0.88842 |
| 2 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61892 | 0.88986 |
| 2 | bank-marketing | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.54744 | 0.88864 |
| 2 | bank-marketing | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60495 | 0.89108 |
| 3 | bank-marketing | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56238 | 0.88190 |
| 4 | bank-marketing | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59818 | 0.89141 |
| 4 | bank-marketing | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59818 | 0.89141 |
| 4 | bank-marketing | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59818 | 0.89141 |
| 4 | bank-marketing | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59818 | 0.89141 |
| 4 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53424 | 0.88853 |
| 4 | bank-marketing | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55283 | 0.88920 |
| 4 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59818 | 0.89141 |
| 4 | bank-marketing | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59818 | 0.89141 |
| 4 | bank-marketing | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55025 | 0.88864 |
| 4 | bank-marketing | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61451 | 0.89074 |
| 4 | bank-marketing | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55283 | 0.88920 |
| 4 | bank-marketing | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59818 | 0.89141 |
| 5 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 6 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 7 | bank-marketing | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60517 | 0.89262 |
| 7 | bank-marketing | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60517 | 0.89262 |
| 7 | bank-marketing | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60517 | 0.89262 |
| 7 | bank-marketing | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60517 | 0.89262 |
| 7 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.52649 | 0.88732 |
| 7 | bank-marketing | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56294 | 0.88986 |
| 7 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60517 | 0.89262 |
| 7 | bank-marketing | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60517 | 0.89262 |
| 7 | bank-marketing | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56262 | 0.88953 |
| 7 | bank-marketing | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.62107 | 0.89119 |
| 7 | bank-marketing | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56294 | 0.88986 |
| 7 | bank-marketing | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60517 | 0.89262 |
| 8 | bank-marketing | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59441 | 0.88909 |
| 9 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.02970 | +0.00055 |
| 2 | backward_elimination | 5 | paired | -0.04021 | -0.00254 |
| 2 | best_party | 5 | paired | -0.04021 | -0.00254 |
| 2 | cost_aware | 5 | paired | -0.04021 | -0.00254 |
| 2 | diversity_selection | 5 | paired | -0.04021 | -0.00254 |
| 2 | dynamic_selection | 5 | paired | -0.11968 | -0.00663 |
| 2 | equal_weights | 5 | paired | -0.09772 | -0.00498 |
| 2 | exhaustive_selection | 5 | paired | -0.04021 | -0.00254 |
| 2 | forward_selection | 5 | paired | -0.04021 | -0.00254 |
| 2 | learned_weights | 5 | paired | -0.10075 | -0.00520 |
| 2 | stacking | 5 | paired | -0.02624 | -0.00376 |
| 2 | threshold | 5 | paired | -0.09772 | -0.00498 |
| 2 | top_k | 5 | paired | -0.04021 | -0.00254 |
| 3 | – | 5 | paired | -0.08278 | -0.01172 |
| 4 | backward_elimination | 6 | paired | -0.02970 | +0.00055 |
| 4 | best_party | 6 | paired | -0.02970 | +0.00055 |
| 4 | cost_aware | 6 | paired | -0.02970 | +0.00055 |
| 4 | diversity_selection | 6 | paired | -0.02970 | +0.00055 |
| 4 | dynamic_selection | 6 | paired | -0.09364 | -0.00232 |
| 4 | equal_weights | 6 | paired | -0.07505 | -0.00166 |
| 4 | exhaustive_selection | 6 | paired | -0.02970 | +0.00055 |
| 4 | forward_selection | 6 | paired | -0.02970 | +0.00055 |
| 4 | learned_weights | 6 | paired | -0.07763 | -0.00221 |
| 4 | stacking | 6 | paired | -0.01337 | -0.00011 |
| 4 | threshold | 6 | paired | -0.07505 | -0.00166 |
| 4 | top_k | 6 | paired | -0.02970 | +0.00055 |
| 7 | backward_elimination | 9 | paired | -0.03928 | -0.00177 |
| 7 | best_party | 9 | paired | -0.03928 | -0.00177 |
| 7 | cost_aware | 9 | paired | -0.03928 | -0.00177 |
| 7 | diversity_selection | 9 | paired | -0.03928 | -0.00177 |
| 7 | dynamic_selection | 9 | paired | -0.11796 | -0.00708 |
| 7 | equal_weights | 9 | paired | -0.08151 | -0.00453 |
| 7 | exhaustive_selection | 9 | paired | -0.03928 | -0.00177 |
| 7 | forward_selection | 9 | paired | -0.03928 | -0.00177 |
| 7 | learned_weights | 9 | paired | -0.08183 | -0.00487 |
| 7 | stacking | 9 | paired | -0.02338 | -0.00321 |
| 7 | threshold | 9 | paired | -0.08151 | -0.00453 |
| 7 | top_k | 9 | paired | -0.03928 | -0.00177 |
| 8 | – | 9 | paired | -0.05004 | -0.00531 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03640 | -0.00125 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03640 | -0.00125 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08476 | -0.00372 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03640 | -0.00125 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11043 | -0.00534 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08674 | -0.00409 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03640 | -0.00125 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05417 | -0.00549 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03640 | -0.00125 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03640 | -0.00125 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03640 | -0.00125 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02100 | -0.00236 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08476 | -0.00372 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0041 | 0.0196 | – | – | – |
| 2 | – | – | 0.3197 | – | backward_elimination 0.0168, best_party 0.0164, cost_aware 0.0154, diversity_selection 0.0157, dynamic_selection 0.0506, equal_weights 0.0423, exhaustive_selection 0.0152, forward_selection 0.0161, learned_weights 0.0420, stacking 0.0418, threshold 0.0422, top_k 0.0160 | – | – |
| 3 | – | – | 0.0044 | 0.0203 | – | – | – |
| 4 | – | – | 0.3051 | – | backward_elimination 0.0144, best_party 0.0142, cost_aware 0.0144, diversity_selection 0.0139, dynamic_selection 0.0438, equal_weights 0.0451, exhaustive_selection 0.0140, forward_selection 0.0150, learned_weights 0.0426, stacking 0.0435, threshold 0.0435, top_k 0.0147 | – | – |
| 5 | – | – | 0.2929 | 0.0303 | – | – | – |
| 6 | – | – | 0.3033 | 0.0297 | – | – | – |
| 7 | – | – | 0.3077 | – | backward_elimination 0.0152, best_party 0.0147, cost_aware 0.0149, diversity_selection 0.0147, dynamic_selection 0.0432, equal_weights 0.0429, exhaustive_selection 0.0154, forward_selection 0.0151, learned_weights 0.0441, stacking 0.0436, threshold 0.0424, top_k 0.0153 | – | – |
| 8 | – | – | 0.0040 | 0.0193 | – | – | – |
| 9 | – | – | 0.2844 | 0.0281 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
