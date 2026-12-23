# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 2 | home-credit-default-risk | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48096 | 0.91922 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48096 | 0.91922 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48096 | 0.91922 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48096 | 0.91922 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48096 | 0.91922 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48096 | 0.91922 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48096 | 0.91922 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50975 | 0.91904 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48096 | 0.91922 |
| 4 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 5 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48015 | 0.91919 |
| 5 | home-credit-default-risk | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48118 | 0.91929 |
| 5 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48118 | 0.91929 |
| 5 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48118 | 0.91929 |
| 5 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48118 | 0.91929 |
| 5 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48118 | 0.91929 |
| 5 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51387 | 0.91893 |
| 5 | home-credit-default-risk | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48118 | 0.91929 |
| 6 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 7 | home-credit-default-risk | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48077 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47915 | 0.91919 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48058 | 0.91930 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48058 | 0.91930 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48058 | 0.91930 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48058 | 0.91930 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48058 | 0.91930 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48058 | 0.91930 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50981 | 0.91887 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48058 | 0.91930 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.01438 | -0.00052 |
| 3 | backward_elimination | 1 | paired | -0.01438 | -0.00052 |
| 3 | best_party | 1 | paired | -0.01438 | -0.00052 |
| 3 | cost_aware | 1 | paired | -0.01438 | -0.00052 |
| 3 | diversity_selection | 1 | paired | -0.01438 | -0.00052 |
| 3 | dynamic_selection | 1 | paired | -0.01637 | -0.00047 |
| 3 | equal_weights | 1 | paired | -0.01637 | -0.00047 |
| 3 | exhaustive_selection | 1 | paired | -0.01438 | -0.00052 |
| 3 | forward_selection | 1 | paired | -0.01438 | -0.00052 |
| 3 | learned_weights | 1 | paired | -0.01637 | -0.00047 |
| 3 | stacking | 1 | paired | +0.01442 | -0.00070 |
| 3 | threshold | 1 | paired | -0.01637 | -0.00047 |
| 3 | top_k | 1 | paired | -0.01438 | -0.00052 |
| 5 | backward_elimination | 4 | paired | -0.01625 | -0.00041 |
| 5 | best_party | 4 | paired | -0.01522 | -0.00031 |
| 5 | cost_aware | 4 | paired | -0.01522 | -0.00031 |
| 5 | diversity_selection | 4 | paired | -0.01522 | -0.00031 |
| 5 | dynamic_selection | 4 | paired | -0.01743 | -0.00033 |
| 5 | equal_weights | 4 | paired | -0.01743 | -0.00033 |
| 5 | exhaustive_selection | 4 | paired | -0.01522 | -0.00031 |
| 5 | forward_selection | 4 | paired | -0.01522 | -0.00031 |
| 5 | learned_weights | 4 | paired | -0.01743 | -0.00033 |
| 5 | stacking | 4 | paired | +0.01747 | -0.00067 |
| 5 | threshold | 4 | paired | -0.01743 | -0.00033 |
| 5 | top_k | 4 | paired | -0.01522 | -0.00031 |
| 7 | – | 6 | paired | -0.01627 | -0.00011 |
| 8 | – | 4 | paired | -0.01725 | -0.00041 |
| 9 | backward_elimination | 6 | paired | -0.01646 | -0.00008 |
| 9 | best_party | 6 | paired | -0.01646 | -0.00008 |
| 9 | cost_aware | 6 | paired | -0.01646 | -0.00008 |
| 9 | diversity_selection | 6 | paired | -0.01646 | -0.00008 |
| 9 | dynamic_selection | 6 | paired | -0.01808 | -0.00011 |
| 9 | equal_weights | 6 | paired | -0.01808 | -0.00011 |
| 9 | exhaustive_selection | 6 | paired | -0.01646 | -0.00008 |
| 9 | forward_selection | 6 | paired | -0.01646 | -0.00008 |
| 9 | learned_weights | 6 | paired | -0.01808 | -0.00011 |
| 9 | stacking | 6 | paired | +0.01277 | -0.00052 |
| 9 | threshold | 6 | paired | -0.01808 | -0.00011 |
| 9 | top_k | 6 | paired | -0.01646 | -0.00008 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01536 | -0.00030 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01536 | -0.00030 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01536 | -0.00030 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01489 | -0.00063 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01536 | -0.00030 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01536 | -0.00030 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01597 | -0.00035 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01536 | -0.00030 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01570 | -0.00034 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.0583 | 0.3428 | – | – | – |
| 2 | – | – | 0.0246 | 0.2732 | – | – | – |
| 3 | – | – | 7.6383 | – | backward_elimination 0.2257, best_party 0.1537, cost_aware 0.1745, diversity_selection 0.1710, dynamic_selection 0.4548, equal_weights 0.3898, exhaustive_selection 0.1444, forward_selection 0.1935, learned_weights 0.4389, stacking 0.4485, threshold 0.6088, top_k 0.1699 | – | – |
| 4 | – | – | 8.4361 | 0.3319 | – | – | – |
| 5 | – | – | 6.9067 | – | backward_elimination 0.1189, best_party 0.1344, cost_aware 0.1335, diversity_selection 0.1346, dynamic_selection 0.3828, equal_weights 0.3881, exhaustive_selection 0.1459, forward_selection 0.1348, learned_weights 0.3830, stacking 0.3941, threshold 0.3880, top_k 0.1534 | – | – |
| 6 | – | – | 8.6455 | 0.3367 | – | – | – |
| 7 | – | – | 0.0169 | 0.1848 | – | – | – |
| 8 | – | – | 0.0226 | 0.2338 | – | – | – |
| 9 | – | – | 6.9303 | – | backward_elimination 0.1294, best_party 0.1312, cost_aware 0.1277, diversity_selection 0.1273, dynamic_selection 0.3851, equal_weights 0.4652, exhaustive_selection 0.1377, forward_selection 0.1378, learned_weights 0.3813, stacking 0.3818, threshold 0.3830, top_k 0.1257 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
