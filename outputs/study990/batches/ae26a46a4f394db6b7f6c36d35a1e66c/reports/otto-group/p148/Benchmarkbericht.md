# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 2 | otto-group | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.45781 | 0.59817 |
| 3 | otto-group | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38889 | 0.55608 |
| 4 | otto-group | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61597 | 0.73400 |
| 4 | otto-group | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.53828 | 0.62597 |
| 4 | otto-group | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61597 | 0.73400 |
| 4 | otto-group | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61597 | 0.73400 |
| 4 | otto-group | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61752 | 0.74006 |
| 4 | otto-group | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60118 | 0.73594 |
| 4 | otto-group | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61597 | 0.73400 |
| 4 | otto-group | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61597 | 0.73400 |
| 4 | otto-group | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61312 | 0.73053 |
| 4 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.72905 | 0.78717 |
| 4 | otto-group | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.53828 | 0.62597 |
| 4 | otto-group | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61292 | 0.73820 |
| 5 | otto-group | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61205 | 0.73780 |
| 5 | otto-group | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50437 | 0.61942 |
| 5 | otto-group | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61156 | 0.72681 |
| 5 | otto-group | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61205 | 0.73780 |
| 5 | otto-group | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61421 | 0.73853 |
| 5 | otto-group | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59993 | 0.73570 |
| 5 | otto-group | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61205 | 0.73780 |
| 5 | otto-group | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61205 | 0.73780 |
| 5 | otto-group | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60397 | 0.72891 |
| 5 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71923 | 0.77537 |
| 5 | otto-group | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58614 | 0.69990 |
| 5 | otto-group | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61205 | 0.73780 |
| 6 | otto-group | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49990 | 0.61304 |
| 7 | otto-group | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60742 | 0.73481 |
| 7 | otto-group | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49990 | 0.61304 |
| 7 | otto-group | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59480 | 0.72164 |
| 7 | otto-group | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60742 | 0.73481 |
| 7 | otto-group | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61187 | 0.73885 |
| 7 | otto-group | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60611 | 0.73804 |
| 7 | otto-group | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60742 | 0.73481 |
| 7 | otto-group | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60742 | 0.73481 |
| 7 | otto-group | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59758 | 0.72972 |
| 7 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71968 | 0.77885 |
| 7 | otto-group | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.57853 | 0.69101 |
| 7 | otto-group | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59480 | 0.72164 |
| 8 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.28865 | -0.20087 |
| 3 | – | 9 | paired | -0.35894 | -0.24418 |
| 4 | backward_elimination | 9 | paired | -0.13185 | -0.06626 |
| 4 | best_party | 9 | paired | -0.20955 | -0.17429 |
| 4 | cost_aware | 9 | paired | -0.13185 | -0.06626 |
| 4 | diversity_selection | 9 | paired | -0.13185 | -0.06626 |
| 4 | dynamic_selection | 9 | paired | -0.13030 | -0.06020 |
| 4 | equal_weights | 9 | paired | -0.14664 | -0.06432 |
| 4 | exhaustive_selection | 9 | paired | -0.13185 | -0.06626 |
| 4 | forward_selection | 9 | paired | -0.13185 | -0.06626 |
| 4 | learned_weights | 9 | paired | -0.13470 | -0.06973 |
| 4 | stacking | 9 | paired | -0.01877 | -0.01309 |
| 4 | threshold | 9 | paired | -0.20955 | -0.17429 |
| 4 | top_k | 9 | paired | -0.13490 | -0.06206 |
| 5 | backward_elimination | 8 | paired | -0.13441 | -0.06125 |
| 5 | best_party | 8 | paired | -0.24209 | -0.17962 |
| 5 | cost_aware | 8 | paired | -0.13490 | -0.07224 |
| 5 | diversity_selection | 8 | paired | -0.13441 | -0.06125 |
| 5 | dynamic_selection | 8 | paired | -0.13225 | -0.06052 |
| 5 | equal_weights | 8 | paired | -0.14653 | -0.06335 |
| 5 | exhaustive_selection | 8 | paired | -0.13441 | -0.06125 |
| 5 | forward_selection | 8 | paired | -0.13441 | -0.06125 |
| 5 | learned_weights | 8 | paired | -0.14249 | -0.07014 |
| 5 | stacking | 8 | paired | -0.02723 | -0.02367 |
| 5 | threshold | 8 | paired | -0.16032 | -0.09914 |
| 5 | top_k | 8 | paired | -0.13441 | -0.06125 |
| 6 | – | 1 | paired | -0.24609 | -0.18487 |
| 7 | backward_elimination | 1 | paired | -0.13857 | -0.06311 |
| 7 | best_party | 1 | paired | -0.24609 | -0.18487 |
| 7 | cost_aware | 1 | paired | -0.15119 | -0.07628 |
| 7 | diversity_selection | 1 | paired | -0.13857 | -0.06311 |
| 7 | dynamic_selection | 1 | paired | -0.13412 | -0.05907 |
| 7 | equal_weights | 1 | paired | -0.13988 | -0.05987 |
| 7 | exhaustive_selection | 1 | paired | -0.13857 | -0.06311 |
| 7 | forward_selection | 1 | paired | -0.13857 | -0.06311 |
| 7 | learned_weights | 1 | paired | -0.14841 | -0.06820 |
| 7 | stacking | 1 | paired | -0.02631 | -0.01907 |
| 7 | threshold | 1 | paired | -0.16746 | -0.10690 |
| 7 | top_k | 1 | paired | -0.15119 | -0.07628 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.13931 | -0.07159 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.29789 | -0.20998 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.13494 | -0.06354 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.14187 | -0.06935 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.13494 | -0.06354 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.17911 | -0.12678 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.14017 | -0.06653 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.14435 | -0.06251 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.13494 | -0.06354 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.13222 | -0.05993 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.13494 | -0.06354 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.23257 | -0.17959 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02410 | -0.01861 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.1115 | 0.6262 | – | – | – |
| 2 | – | – | 0.0954 | 0.3033 | – | 1138688 | – |
| 3 | – | – | 0.1107 | 0.4066 | – | 1327104 | – |
| 4 | – | – | 30.9754 | – | backward_elimination 0.5630, best_party 0.1898, cost_aware 1.2729, diversity_selection 1.7050, dynamic_selection 1.6447, equal_weights 1.8425, exhaustive_selection 1.2593, forward_selection 1.2042, learned_weights 2.5133, stacking 1.8596, threshold 0.3199, top_k 0.9050 | 10633216 | – |
| 5 | – | – | 25.5318 | – | backward_elimination 1.7810, best_party 0.3029, cost_aware 0.7109, diversity_selection 1.5945, dynamic_selection 1.8139, equal_weights 1.4641, exhaustive_selection 0.9857, forward_selection 1.5209, learned_weights 2.1949, stacking 1.2587, threshold 0.3953, top_k 1.7904 | 11350016 | – |
| 6 | – | – | 0.0824 | 0.4467 | – | 1581056 | – |
| 7 | – | – | 28.3405 | – | backward_elimination 1.8868, best_party 0.3301, cost_aware 0.4866, diversity_selection 1.3480, dynamic_selection 1.4208, equal_weights 1.6895, exhaustive_selection 0.8695, forward_selection 0.9903, learned_weights 1.2698, stacking 1.2478, threshold 0.4639, top_k 0.7056 | 11235328 | – |
| 8 | – | – | 10.6481 | 0.3511 | – | – | – |
| 9 | – | – | 10.2139 | 0.5916 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
