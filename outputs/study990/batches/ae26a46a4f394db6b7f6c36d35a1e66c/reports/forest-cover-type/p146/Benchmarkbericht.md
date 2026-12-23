# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53879 | 0.71150 |
| 1 | forest-cover-type | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53879 | 0.71150 |
| 1 | forest-cover-type | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53879 | 0.71150 |
| 1 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53099 | 0.72582 |
| 1 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48665 | 0.73330 |
| 1 | forest-cover-type | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36039 | 0.68703 |
| 1 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53879 | 0.71150 |
| 1 | forest-cover-type | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53879 | 0.71150 |
| 1 | forest-cover-type | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53879 | 0.71150 |
| 1 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66992 | 0.76081 |
| 1 | forest-cover-type | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53879 | 0.71150 |
| 1 | forest-cover-type | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53879 | 0.71150 |
| 2 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 3 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43625 | 0.70464 |
| 3 | forest-cover-type | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41368 | 0.70249 |
| 3 | forest-cover-type | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43625 | 0.70464 |
| 3 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43625 | 0.70464 |
| 3 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43597 | 0.72005 |
| 3 | forest-cover-type | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.31860 | 0.68374 |
| 3 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43625 | 0.70464 |
| 3 | forest-cover-type | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43625 | 0.70464 |
| 3 | forest-cover-type | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41314 | 0.70253 |
| 3 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.64765 | 0.74938 |
| 3 | forest-cover-type | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41368 | 0.70249 |
| 3 | forest-cover-type | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43625 | 0.70464 |
| 4 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.63642 | 0.75150 |
| 4 | forest-cover-type | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.63642 | 0.75150 |
| 4 | forest-cover-type | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.63642 | 0.75150 |
| 4 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.63642 | 0.75150 |
| 4 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56779 | 0.74787 |
| 4 | forest-cover-type | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.39391 | 0.69986 |
| 4 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.63642 | 0.75150 |
| 4 | forest-cover-type | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.63642 | 0.75150 |
| 4 | forest-cover-type | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.63642 | 0.75150 |
| 4 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69373 | 0.76847 |
| 4 | forest-cover-type | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.63642 | 0.75150 |
| 4 | forest-cover-type | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.63642 | 0.75150 |
| 5 | forest-cover-type | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.37702 | 0.60209 |
| 6 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 7 | forest-cover-type | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27879 | 0.56233 |
| 8 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 9 | forest-cover-type | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.26425 | 0.54542 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.21205 | -0.09958 |
| 1 | best_party | 8 | paired | -0.21205 | -0.09958 |
| 1 | cost_aware | 8 | paired | -0.21205 | -0.09958 |
| 1 | diversity_selection | 8 | paired | -0.21985 | -0.08526 |
| 1 | dynamic_selection | 8 | paired | -0.26419 | -0.07778 |
| 1 | equal_weights | 8 | paired | -0.39045 | -0.12405 |
| 1 | exhaustive_selection | 8 | paired | -0.21205 | -0.09958 |
| 1 | forward_selection | 8 | paired | -0.21205 | -0.09958 |
| 1 | learned_weights | 8 | paired | -0.21205 | -0.09958 |
| 1 | stacking | 8 | paired | -0.08092 | -0.05027 |
| 1 | threshold | 8 | paired | -0.21205 | -0.09958 |
| 1 | top_k | 8 | paired | -0.21205 | -0.09958 |
| 3 | backward_elimination | 6 | paired | -0.31632 | -0.10378 |
| 3 | best_party | 6 | paired | -0.33889 | -0.10594 |
| 3 | cost_aware | 6 | paired | -0.31632 | -0.10378 |
| 3 | diversity_selection | 6 | paired | -0.31632 | -0.10378 |
| 3 | dynamic_selection | 6 | paired | -0.31660 | -0.08837 |
| 3 | equal_weights | 6 | paired | -0.43397 | -0.12468 |
| 3 | exhaustive_selection | 6 | paired | -0.31632 | -0.10378 |
| 3 | forward_selection | 6 | paired | -0.31632 | -0.10378 |
| 3 | learned_weights | 6 | paired | -0.33943 | -0.10589 |
| 3 | stacking | 6 | paired | -0.10492 | -0.05904 |
| 3 | threshold | 6 | paired | -0.33889 | -0.10594 |
| 3 | top_k | 6 | paired | -0.31632 | -0.10378 |
| 4 | backward_elimination | 2 | paired | -0.11144 | -0.06123 |
| 4 | best_party | 2 | paired | -0.11144 | -0.06123 |
| 4 | cost_aware | 2 | paired | -0.11144 | -0.06123 |
| 4 | diversity_selection | 2 | paired | -0.11144 | -0.06123 |
| 4 | dynamic_selection | 2 | paired | -0.18007 | -0.06486 |
| 4 | equal_weights | 2 | paired | -0.35395 | -0.11287 |
| 4 | exhaustive_selection | 2 | paired | -0.11144 | -0.06123 |
| 4 | forward_selection | 2 | paired | -0.11144 | -0.06123 |
| 4 | learned_weights | 2 | paired | -0.11144 | -0.06123 |
| 4 | stacking | 2 | paired | -0.05412 | -0.04427 |
| 4 | threshold | 2 | paired | -0.11144 | -0.06123 |
| 4 | top_k | 2 | paired | -0.11144 | -0.06123 |
| 5 | – | 8 | paired | -0.37382 | -0.20899 |
| 7 | – | 6 | paired | -0.47378 | -0.24610 |
| 9 | – | 2 | paired | -0.48361 | -0.26731 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.25362 | -0.07700 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.44374 | -0.24080 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21327 | -0.08820 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.22079 | -0.08892 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.22079 | -0.08892 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21587 | -0.08343 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07999 | -0.05119 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21327 | -0.08820 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.39279 | -0.12053 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21327 | -0.08820 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21327 | -0.08820 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.22097 | -0.08890 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21327 | -0.08820 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 131.7908 | – | backward_elimination 1.3976, best_party 1.7760, cost_aware 1.4805, diversity_selection 2.8901, dynamic_selection 7.1085, equal_weights 7.2449, exhaustive_selection 1.2990, forward_selection 1.3897, learned_weights 6.8620, stacking 6.6460, threshold 1.3761, top_k 1.3545 | 19636224 | – |
| 2 | – | – | 46.8397 | 2.8011 | – | – | – |
| 3 | – | – | 118.3394 | – | backward_elimination 2.8997, best_party 1.5325, cost_aware 2.8624, diversity_selection 2.6023, dynamic_selection 7.1590, equal_weights 6.6763, exhaustive_selection 2.7109, forward_selection 2.8198, learned_weights 7.5429, stacking 7.3051, threshold 1.4827, top_k 2.8037 | 18862080 | – |
| 4 | – | – | 117.2767 | – | backward_elimination 1.6001, best_party 1.6837, cost_aware 1.3344, diversity_selection 1.2926, dynamic_selection 6.7992, equal_weights 6.8633, exhaustive_selection 1.5726, forward_selection 1.5701, learned_weights 6.8169, stacking 6.4286, threshold 1.4282, top_k 2.0138 | 18980864 | – |
| 5 | – | – | 0.2343 | 1.7061 | – | 16166912 | – |
| 6 | – | – | 47.4670 | 2.2983 | – | – | – |
| 7 | – | – | 0.2344 | 2.1295 | – | 15912960 | – |
| 8 | – | – | 45.4188 | 2.0429 | – | – | – |
| 9 | – | – | 0.1666 | 2.0845 | – | 15536128 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
