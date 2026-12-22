# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66332 | 0.76277 |
| 1 | otto-group | xgboost | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56932 | 0.68439 |
| 1 | otto-group | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66332 | 0.76277 |
| 1 | otto-group | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66332 | 0.76277 |
| 1 | otto-group | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66294 | 0.76228 |
| 1 | otto-group | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66332 | 0.76277 |
| 1 | otto-group | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66332 | 0.76277 |
| 1 | otto-group | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66332 | 0.76277 |
| 1 | otto-group | xgboost | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65264 | 0.75808 |
| 1 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.73474 | 0.78919 |
| 1 | otto-group | xgboost | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62738 | 0.73925 |
| 1 | otto-group | xgboost | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66332 | 0.76277 |
| 2 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 3 | otto-group | xgboost | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55351 | 0.67445 |
| 4 | otto-group | xgboost | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67184 | 0.76705 |
| 4 | otto-group | xgboost | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62054 | 0.71000 |
| 4 | otto-group | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66726 | 0.75485 |
| 4 | otto-group | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67184 | 0.76705 |
| 4 | otto-group | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66884 | 0.76503 |
| 4 | otto-group | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67184 | 0.76705 |
| 4 | otto-group | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67184 | 0.76705 |
| 4 | otto-group | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67184 | 0.76705 |
| 4 | otto-group | xgboost | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66401 | 0.75420 |
| 4 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.73284 | 0.78571 |
| 4 | otto-group | xgboost | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62054 | 0.71000 |
| 4 | otto-group | xgboost | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67184 | 0.76705 |
| 5 | otto-group | xgboost | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56932 | 0.68439 |
| 6 | otto-group | xgboost | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54348 | 0.65789 |
| 7 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 8 | otto-group | xgboost | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67957 | 0.76713 |
| 8 | otto-group | xgboost | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.58802 | 0.67380 |
| 8 | otto-group | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67957 | 0.76713 |
| 8 | otto-group | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67957 | 0.76713 |
| 8 | otto-group | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67597 | 0.76414 |
| 8 | otto-group | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67957 | 0.76713 |
| 8 | otto-group | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67957 | 0.76713 |
| 8 | otto-group | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67957 | 0.76713 |
| 8 | otto-group | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67808 | 0.76689 |
| 8 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.73608 | 0.78895 |
| 8 | otto-group | xgboost | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67957 | 0.76713 |
| 8 | otto-group | xgboost | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67957 | 0.76713 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.08451 | -0.03749 |
| 1 | best_party | 9 | paired | -0.17850 | -0.11587 |
| 1 | cost_aware | 9 | paired | -0.08451 | -0.03749 |
| 1 | diversity_selection | 9 | paired | -0.08451 | -0.03749 |
| 1 | dynamic_selection | 9 | paired | -0.08488 | -0.03798 |
| 1 | equal_weights | 9 | paired | -0.08451 | -0.03749 |
| 1 | exhaustive_selection | 9 | paired | -0.08451 | -0.03749 |
| 1 | forward_selection | 9 | paired | -0.08451 | -0.03749 |
| 1 | learned_weights | 9 | paired | -0.09519 | -0.04218 |
| 1 | stacking | 9 | paired | -0.01308 | -0.01107 |
| 1 | threshold | 9 | paired | -0.12045 | -0.06101 |
| 1 | top_k | 9 | paired | -0.08451 | -0.03749 |
| 3 | – | 2 | paired | -0.19248 | -0.12346 |
| 4 | backward_elimination | 2 | paired | -0.07415 | -0.03087 |
| 4 | best_party | 2 | paired | -0.12544 | -0.08791 |
| 4 | cost_aware | 2 | paired | -0.07873 | -0.04307 |
| 4 | diversity_selection | 2 | paired | -0.07415 | -0.03087 |
| 4 | dynamic_selection | 2 | paired | -0.07715 | -0.03289 |
| 4 | equal_weights | 2 | paired | -0.07415 | -0.03087 |
| 4 | exhaustive_selection | 2 | paired | -0.07415 | -0.03087 |
| 4 | forward_selection | 2 | paired | -0.07415 | -0.03087 |
| 4 | learned_weights | 2 | paired | -0.08198 | -0.04371 |
| 4 | stacking | 2 | paired | -0.01315 | -0.01220 |
| 4 | threshold | 2 | paired | -0.12544 | -0.08791 |
| 4 | top_k | 2 | paired | -0.07415 | -0.03087 |
| 5 | – | 9 | paired | -0.17850 | -0.11587 |
| 6 | – | 7 | paired | -0.20298 | -0.14116 |
| 8 | backward_elimination | 7 | paired | -0.06689 | -0.03192 |
| 8 | best_party | 7 | paired | -0.15844 | -0.12524 |
| 8 | cost_aware | 7 | paired | -0.06689 | -0.03192 |
| 8 | diversity_selection | 7 | paired | -0.06689 | -0.03192 |
| 8 | dynamic_selection | 7 | paired | -0.07048 | -0.03491 |
| 8 | equal_weights | 7 | paired | -0.06689 | -0.03192 |
| 8 | exhaustive_selection | 7 | paired | -0.06689 | -0.03192 |
| 8 | forward_selection | 7 | paired | -0.06689 | -0.03192 |
| 8 | learned_weights | 7 | paired | -0.06838 | -0.03216 |
| 8 | stacking | 7 | paired | -0.01038 | -0.01010 |
| 8 | threshold | 7 | paired | -0.06689 | -0.03192 |
| 8 | top_k | 7 | paired | -0.06689 | -0.03192 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07518 | -0.03342 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07671 | -0.03749 |
| xgboost | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10426 | -0.06028 |
| xgboost | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07518 | -0.03342 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07518 | -0.03342 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07751 | -0.03526 |
| xgboost | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15413 | -0.10967 |
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07518 | -0.03342 |
| xgboost | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01220 | -0.01112 |
| xgboost | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19132 | -0.12683 |
| xgboost | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07518 | -0.03342 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07518 | -0.03342 |
| xgboost | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08185 | -0.03935 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.2361 | – | backward_elimination 0.2853, best_party 0.0934, cost_aware 0.3026, diversity_selection 0.2972, dynamic_selection 0.3634, equal_weights 0.3329, exhaustive_selection 0.2929, forward_selection 0.2732, learned_weights 0.2729, stacking 0.3209, threshold 0.2032, top_k 0.3244 | – | – |
| 2 | – | – | 4.4837 | 0.1271 | – | – | – |
| 3 | – | – | 0.0175 | 0.1120 | – | – | – |
| 4 | – | – | 5.6655 | – | backward_elimination 0.3741, best_party 0.1134, cost_aware 0.1998, diversity_selection 0.2822, dynamic_selection 0.2769, equal_weights 0.2752, exhaustive_selection 0.2740, forward_selection 0.2741, learned_weights 0.2850, stacking 0.2756, threshold 0.0918, top_k 0.2711 | – | – |
| 5 | – | – | 0.0159 | 0.1038 | – | – | – |
| 6 | – | – | 0.0157 | 0.1015 | – | – | – |
| 7 | – | – | 4.4655 | 0.1258 | – | – | – |
| 8 | – | – | 5.7510 | – | backward_elimination 0.2713, best_party 0.0908, cost_aware 0.2915, diversity_selection 0.3333, dynamic_selection 0.3055, equal_weights 0.3549, exhaustive_selection 0.2966, forward_selection 0.2772, learned_weights 0.2764, stacking 0.2744, threshold 0.2715, top_k 0.2667 | – | – |
| 9 | – | – | 4.9012 | 0.1432 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
