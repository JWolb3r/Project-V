# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48033 | 0.63727 |
| 2 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 3 | forest-cover-type | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53441 | 0.67978 |
| 4 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 5 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 6 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59754 | 0.70817 |
| 6 | forest-cover-type | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51899 | 0.63339 |
| 6 | forest-cover-type | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59754 | 0.70817 |
| 6 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59754 | 0.70817 |
| 6 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.58203 | 0.74008 |
| 6 | forest-cover-type | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52710 | 0.73002 |
| 6 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59754 | 0.70817 |
| 6 | forest-cover-type | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59754 | 0.70817 |
| 6 | forest-cover-type | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.41156 | 0.71355 |
| 6 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69329 | 0.76236 |
| 6 | forest-cover-type | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51899 | 0.63339 |
| 6 | forest-cover-type | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59754 | 0.70817 |
| 7 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56478 | 0.70261 |
| 7 | forest-cover-type | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48033 | 0.63727 |
| 7 | forest-cover-type | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56478 | 0.70261 |
| 7 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56478 | 0.70261 |
| 7 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54383 | 0.74447 |
| 7 | forest-cover-type | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50049 | 0.73761 |
| 7 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56478 | 0.70261 |
| 7 | forest-cover-type | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56478 | 0.70261 |
| 7 | forest-cover-type | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.41806 | 0.71172 |
| 7 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67428 | 0.76182 |
| 7 | forest-cover-type | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56478 | 0.70261 |
| 7 | forest-cover-type | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56478 | 0.70261 |
| 8 | forest-cover-type | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45904 | 0.65821 |
| 9 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53441 | 0.67978 |
| 9 | forest-cover-type | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53441 | 0.67978 |
| 9 | forest-cover-type | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53441 | 0.67978 |
| 9 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53372 | 0.69836 |
| 9 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54286 | 0.74807 |
| 9 | forest-cover-type | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49980 | 0.73598 |
| 9 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53441 | 0.67978 |
| 9 | forest-cover-type | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53441 | 0.67978 |
| 9 | forest-cover-type | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49401 | 0.72978 |
| 9 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68424 | 0.76313 |
| 9 | forest-cover-type | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53441 | 0.67978 |
| 9 | forest-cover-type | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53441 | 0.67978 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.26752 | -0.17546 |
| 3 | – | 5 | paired | -0.21643 | -0.13130 |
| 6 | backward_elimination | 4 | paired | -0.15503 | -0.10026 |
| 6 | best_party | 4 | paired | -0.23358 | -0.17503 |
| 6 | cost_aware | 4 | paired | -0.15503 | -0.10026 |
| 6 | diversity_selection | 4 | paired | -0.15503 | -0.10026 |
| 6 | dynamic_selection | 4 | paired | -0.17054 | -0.06835 |
| 6 | equal_weights | 4 | paired | -0.22547 | -0.07840 |
| 6 | exhaustive_selection | 4 | paired | -0.15503 | -0.10026 |
| 6 | forward_selection | 4 | paired | -0.15503 | -0.10026 |
| 6 | learned_weights | 4 | paired | -0.34101 | -0.09487 |
| 6 | stacking | 4 | paired | -0.05927 | -0.04607 |
| 6 | threshold | 4 | paired | -0.23358 | -0.17503 |
| 6 | top_k | 4 | paired | -0.15503 | -0.10026 |
| 7 | backward_elimination | 2 | paired | -0.18307 | -0.11013 |
| 7 | best_party | 2 | paired | -0.26752 | -0.17546 |
| 7 | cost_aware | 2 | paired | -0.18307 | -0.11013 |
| 7 | diversity_selection | 2 | paired | -0.18307 | -0.11013 |
| 7 | dynamic_selection | 2 | paired | -0.20403 | -0.06826 |
| 7 | equal_weights | 2 | paired | -0.24737 | -0.07513 |
| 7 | exhaustive_selection | 2 | paired | -0.18307 | -0.11013 |
| 7 | forward_selection | 2 | paired | -0.18307 | -0.11013 |
| 7 | learned_weights | 2 | paired | -0.32980 | -0.10101 |
| 7 | stacking | 2 | paired | -0.07357 | -0.05091 |
| 7 | threshold | 2 | paired | -0.18307 | -0.11013 |
| 7 | top_k | 2 | paired | -0.18307 | -0.11013 |
| 8 | – | 4 | paired | -0.29353 | -0.15021 |
| 9 | backward_elimination | 5 | paired | -0.21643 | -0.13130 |
| 9 | best_party | 5 | paired | -0.21643 | -0.13130 |
| 9 | cost_aware | 5 | paired | -0.21643 | -0.13130 |
| 9 | diversity_selection | 5 | paired | -0.21712 | -0.11272 |
| 9 | dynamic_selection | 5 | paired | -0.20798 | -0.06301 |
| 9 | equal_weights | 5 | paired | -0.25104 | -0.07510 |
| 9 | exhaustive_selection | 5 | paired | -0.21643 | -0.13130 |
| 9 | forward_selection | 5 | paired | -0.21643 | -0.13130 |
| 9 | learned_weights | 5 | paired | -0.25683 | -0.08130 |
| 9 | stacking | 5 | paired | -0.06660 | -0.04795 |
| 9 | threshold | 5 | paired | -0.21643 | -0.13130 |
| 9 | top_k | 5 | paired | -0.21643 | -0.13130 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.18484 | -0.11390 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.21103 | -0.13882 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06648 | -0.04831 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.18484 | -0.11390 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.18484 | -0.11390 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.18507 | -0.10770 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.18484 | -0.11390 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.24129 | -0.07621 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.30921 | -0.09239 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.25916 | -0.15233 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.23918 | -0.16060 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.19418 | -0.06654 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.18484 | -0.11390 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0444 | 0.6106 | – | – | – |
| 2 | – | – | 13.2144 | 0.6281 | – | – | – |
| 3 | – | – | 0.0303 | 0.5945 | – | – | – |
| 4 | – | – | 13.1209 | 0.6207 | – | – | – |
| 5 | – | – | 13.2691 | 0.6498 | – | – | – |
| 6 | – | – | 19.0679 | – | backward_elimination 1.3412, best_party 0.5671, cost_aware 1.1346, diversity_selection 1.2131, dynamic_selection 1.6795, equal_weights 1.6539, exhaustive_selection 1.1094, forward_selection 1.1370, learned_weights 1.6836, stacking 1.6705, threshold 0.5726, top_k 1.1588 | – | – |
| 7 | – | – | 19.3301 | – | backward_elimination 1.1741, best_party 0.6063, cost_aware 1.2555, diversity_selection 1.2874, dynamic_selection 1.9120, equal_weights 1.9041, exhaustive_selection 1.2652, forward_selection 1.2671, learned_weights 1.9008, stacking 1.7729, threshold 1.1649, top_k 1.2086 | – | – |
| 8 | – | – | 0.0439 | 0.6019 | – | – | – |
| 9 | – | – | 18.6077 | – | backward_elimination 0.6447, best_party 0.6620, cost_aware 0.6414, diversity_selection 1.2524, dynamic_selection 1.9053, equal_weights 1.8825, exhaustive_selection 0.6362, forward_selection 0.6403, learned_weights 1.8524, stacking 1.8999, threshold 0.6200, top_k 0.6266 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
