# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 2 | otto-group | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.45781 | 0.59817 |
| 3 | otto-group | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38889 | 0.55608 |
| 4 | otto-group | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49990 | 0.61304 |
| 5 | otto-group | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61597 | 0.73400 |
| 5 | otto-group | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53828 | 0.62597 |
| 5 | otto-group | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61597 | 0.73400 |
| 5 | otto-group | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61597 | 0.73400 |
| 5 | otto-group | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61752 | 0.74006 |
| 5 | otto-group | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60118 | 0.73594 |
| 5 | otto-group | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61597 | 0.73400 |
| 5 | otto-group | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61597 | 0.73400 |
| 5 | otto-group | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61312 | 0.73053 |
| 5 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72905 | 0.78717 |
| 5 | otto-group | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53828 | 0.62597 |
| 5 | otto-group | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61292 | 0.73820 |
| 6 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 7 | otto-group | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61205 | 0.73780 |
| 7 | otto-group | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50437 | 0.61942 |
| 7 | otto-group | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61156 | 0.72681 |
| 7 | otto-group | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61205 | 0.73780 |
| 7 | otto-group | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61421 | 0.73853 |
| 7 | otto-group | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59993 | 0.73570 |
| 7 | otto-group | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61205 | 0.73780 |
| 7 | otto-group | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61205 | 0.73780 |
| 7 | otto-group | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60397 | 0.72891 |
| 7 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71923 | 0.77537 |
| 7 | otto-group | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58614 | 0.69990 |
| 7 | otto-group | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61205 | 0.73780 |
| 8 | otto-group | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60742 | 0.73481 |
| 8 | otto-group | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49990 | 0.61304 |
| 8 | otto-group | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59480 | 0.72164 |
| 8 | otto-group | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60742 | 0.73481 |
| 8 | otto-group | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61187 | 0.73885 |
| 8 | otto-group | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60611 | 0.73804 |
| 8 | otto-group | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60742 | 0.73481 |
| 8 | otto-group | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60742 | 0.73481 |
| 8 | otto-group | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59758 | 0.72972 |
| 8 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71968 | 0.77885 |
| 8 | otto-group | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57853 | 0.69101 |
| 8 | otto-group | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59480 | 0.72164 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.28865 | -0.20087 |
| 3 | – | 9 | paired | -0.35894 | -0.24418 |
| 4 | – | 1 | paired | -0.24609 | -0.18487 |
| 5 | backward_elimination | 9 | paired | -0.13185 | -0.06626 |
| 5 | best_party | 9 | paired | -0.20955 | -0.17429 |
| 5 | cost_aware | 9 | paired | -0.13185 | -0.06626 |
| 5 | diversity_selection | 9 | paired | -0.13185 | -0.06626 |
| 5 | dynamic_selection | 9 | paired | -0.13030 | -0.06020 |
| 5 | equal_weights | 9 | paired | -0.14664 | -0.06432 |
| 5 | exhaustive_selection | 9 | paired | -0.13185 | -0.06626 |
| 5 | forward_selection | 9 | paired | -0.13185 | -0.06626 |
| 5 | learned_weights | 9 | paired | -0.13470 | -0.06973 |
| 5 | stacking | 9 | paired | -0.01877 | -0.01309 |
| 5 | threshold | 9 | paired | -0.20955 | -0.17429 |
| 5 | top_k | 9 | paired | -0.13490 | -0.06206 |
| 7 | backward_elimination | 6 | paired | -0.13441 | -0.06125 |
| 7 | best_party | 6 | paired | -0.24209 | -0.17962 |
| 7 | cost_aware | 6 | paired | -0.13490 | -0.07224 |
| 7 | diversity_selection | 6 | paired | -0.13441 | -0.06125 |
| 7 | dynamic_selection | 6 | paired | -0.13225 | -0.06052 |
| 7 | equal_weights | 6 | paired | -0.14653 | -0.06335 |
| 7 | exhaustive_selection | 6 | paired | -0.13441 | -0.06125 |
| 7 | forward_selection | 6 | paired | -0.13441 | -0.06125 |
| 7 | learned_weights | 6 | paired | -0.14249 | -0.07014 |
| 7 | stacking | 6 | paired | -0.02723 | -0.02367 |
| 7 | threshold | 6 | paired | -0.16032 | -0.09914 |
| 7 | top_k | 6 | paired | -0.13441 | -0.06125 |
| 8 | backward_elimination | 1 | paired | -0.13857 | -0.06311 |
| 8 | best_party | 1 | paired | -0.24609 | -0.18487 |
| 8 | cost_aware | 1 | paired | -0.15119 | -0.07628 |
| 8 | diversity_selection | 1 | paired | -0.13857 | -0.06311 |
| 8 | dynamic_selection | 1 | paired | -0.13412 | -0.05907 |
| 8 | equal_weights | 1 | paired | -0.13988 | -0.05987 |
| 8 | exhaustive_selection | 1 | paired | -0.13857 | -0.06311 |
| 8 | forward_selection | 1 | paired | -0.13857 | -0.06311 |
| 8 | learned_weights | 1 | paired | -0.14841 | -0.06820 |
| 8 | stacking | 1 | paired | -0.02631 | -0.01907 |
| 8 | threshold | 1 | paired | -0.16746 | -0.10690 |
| 8 | top_k | 1 | paired | -0.15119 | -0.07628 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.23257 | -0.17959 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.13931 | -0.07159 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.14017 | -0.06653 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.13494 | -0.06354 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.14435 | -0.06251 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.29789 | -0.20998 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.13494 | -0.06354 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.14187 | -0.06935 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.13494 | -0.06354 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.13494 | -0.06354 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02410 | -0.01861 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.13222 | -0.05993 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.17911 | -0.12678 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 12.7032 | 0.5007 | – | – | – |
| 2 | – | – | 0.1037 | 0.3886 | – | 1675264 | – |
| 3 | – | – | 0.1265 | 0.4100 | – | 1478656 | – |
| 4 | – | – | 0.1168 | 0.6067 | – | 1585152 | – |
| 5 | – | – | 30.1874 | – | backward_elimination 0.9160, best_party 0.2996, cost_aware 0.8323, diversity_selection 1.1696, dynamic_selection 2.0837, equal_weights 1.2363, exhaustive_selection 0.9467, forward_selection 1.0641, learned_weights 3.3532, stacking 1.2476, threshold 0.2036, top_k 0.7774 | 10977280 | – |
| 6 | – | – | 12.0459 | 0.3679 | – | – | – |
| 7 | – | – | 24.0798 | – | backward_elimination 0.9804, best_party 0.2325, cost_aware 0.8987, diversity_selection 1.6194, dynamic_selection 1.1694, equal_weights 1.0351, exhaustive_selection 1.1723, forward_selection 0.9234, learned_weights 1.1163, stacking 1.1322, threshold 0.4504, top_k 0.9345 | 11280384 | – |
| 8 | – | – | 28.3111 | – | backward_elimination 1.0018, best_party 0.3075, cost_aware 0.6173, diversity_selection 1.4391, dynamic_selection 6.0296, equal_weights 2.4893, exhaustive_selection 1.6522, forward_selection 1.3945, learned_weights 1.4685, stacking 1.9014, threshold 0.4797, top_k 1.1958 | 11120640 | – |
| 9 | – | – | 9.6949 | 0.2395 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
