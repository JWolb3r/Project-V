# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48360 | 0.91942 |
| 2 | home-credit-default-risk | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48236 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 4 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 5 | home-credit-default-risk | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48175 | 0.91922 |
| 6 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48360 | 0.91942 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48360 | 0.91942 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48360 | 0.91942 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48360 | 0.91942 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47917 | 0.91929 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48360 | 0.91942 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48360 | 0.91942 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47917 | 0.91929 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51802 | 0.91851 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47917 | 0.91929 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48360 | 0.91942 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48236 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48236 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48236 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48236 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48236 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48236 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51906 | 0.91901 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48236 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48299 | 0.91937 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48299 | 0.91937 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48299 | 0.91937 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48299 | 0.91937 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48299 | 0.91937 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48299 | 0.91937 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47959 | 0.91932 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52060 | 0.91903 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48299 | 0.91937 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.01280 | -0.00018 |
| 2 | – | 6 | paired | -0.01468 | -0.00011 |
| 5 | – | 3 | paired | -0.01358 | -0.00052 |
| 7 | backward_elimination | 4 | paired | -0.01280 | -0.00018 |
| 7 | best_party | 4 | paired | -0.01280 | -0.00018 |
| 7 | cost_aware | 4 | paired | -0.01280 | -0.00018 |
| 7 | diversity_selection | 4 | paired | -0.01280 | -0.00018 |
| 7 | dynamic_selection | 4 | paired | -0.01743 | -0.00033 |
| 7 | equal_weights | 4 | paired | -0.01722 | -0.00031 |
| 7 | exhaustive_selection | 4 | paired | -0.01280 | -0.00018 |
| 7 | forward_selection | 4 | paired | -0.01280 | -0.00018 |
| 7 | learned_weights | 4 | paired | -0.01722 | -0.00031 |
| 7 | stacking | 4 | paired | +0.02162 | -0.00109 |
| 7 | threshold | 4 | paired | -0.01722 | -0.00031 |
| 7 | top_k | 4 | paired | -0.01280 | -0.00018 |
| 8 | backward_elimination | 6 | paired | -0.01468 | -0.00011 |
| 8 | best_party | 6 | paired | -0.01468 | -0.00011 |
| 8 | cost_aware | 6 | paired | -0.01468 | -0.00011 |
| 8 | diversity_selection | 6 | paired | -0.01468 | -0.00011 |
| 8 | dynamic_selection | 6 | paired | -0.01808 | -0.00011 |
| 8 | equal_weights | 6 | paired | -0.01808 | -0.00011 |
| 8 | exhaustive_selection | 6 | paired | -0.01468 | -0.00011 |
| 8 | forward_selection | 6 | paired | -0.01468 | -0.00011 |
| 8 | learned_weights | 6 | paired | -0.01808 | -0.00011 |
| 8 | stacking | 6 | paired | +0.02202 | -0.00037 |
| 8 | threshold | 6 | paired | -0.01808 | -0.00011 |
| 8 | top_k | 6 | paired | -0.01468 | -0.00011 |
| 9 | backward_elimination | 3 | paired | -0.01235 | -0.00037 |
| 9 | best_party | 3 | paired | -0.01235 | -0.00037 |
| 9 | cost_aware | 3 | paired | -0.01235 | -0.00037 |
| 9 | diversity_selection | 3 | paired | -0.01235 | -0.00037 |
| 9 | dynamic_selection | 3 | paired | -0.01637 | -0.00047 |
| 9 | equal_weights | 3 | paired | -0.01637 | -0.00047 |
| 9 | exhaustive_selection | 3 | paired | -0.01235 | -0.00037 |
| 9 | forward_selection | 3 | paired | -0.01235 | -0.00037 |
| 9 | learned_weights | 3 | paired | -0.01575 | -0.00042 |
| 9 | stacking | 3 | paired | +0.02526 | -0.00072 |
| 9 | threshold | 3 | paired | -0.01637 | -0.00047 |
| 9 | top_k | 3 | paired | -0.01235 | -0.00037 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01702 | -0.00028 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01722 | -0.00030 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01722 | -0.00030 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01328 | -0.00022 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01328 | -0.00022 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01328 | -0.00022 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01328 | -0.00022 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.02297 | -0.00073 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01328 | -0.00022 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01369 | -0.00027 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01328 | -0.00022 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01328 | -0.00022 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0196 | 0.2887 | – | – | – |
| 2 | – | – | 0.0201 | 0.3232 | – | – | – |
| 3 | – | – | 8.4045 | 0.3385 | – | – | – |
| 4 | – | – | 9.3060 | 0.3859 | – | – | – |
| 5 | – | – | 0.0210 | 0.2801 | – | – | – |
| 6 | – | – | 8.9570 | 0.3339 | – | – | – |
| 7 | – | – | 7.6980 | – | backward_elimination 0.2050, best_party 0.2066, cost_aware 0.2133, diversity_selection 0.2297, dynamic_selection 0.4368, equal_weights 0.4177, exhaustive_selection 0.2030, forward_selection 0.2483, learned_weights 0.4203, stacking 0.4100, threshold 0.4114, top_k 0.2087 | – | – |
| 8 | – | – | 7.2850 | – | backward_elimination 0.2158, best_party 0.2132, cost_aware 0.2110, diversity_selection 0.2087, dynamic_selection 0.4220, equal_weights 0.4200, exhaustive_selection 0.2120, forward_selection 0.2114, learned_weights 0.4315, stacking 0.4116, threshold 0.4131, top_k 0.2110 | – | – |
| 9 | – | – | 6.8080 | – | backward_elimination 0.2351, best_party 0.2150, cost_aware 0.2214, diversity_selection 0.2137, dynamic_selection 0.4151, equal_weights 0.4220, exhaustive_selection 0.2360, forward_selection 0.2532, learned_weights 0.4636, stacking 0.4095, threshold 0.4239, top_k 0.2151 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
