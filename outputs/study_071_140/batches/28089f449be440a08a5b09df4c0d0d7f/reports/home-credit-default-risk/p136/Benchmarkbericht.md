# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48081 | 0.91940 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48081 | 0.91940 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48081 | 0.91940 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48081 | 0.91940 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48081 | 0.91940 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48081 | 0.91940 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51217 | 0.91872 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48081 | 0.91940 |
| 2 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 3 | home-credit-default-risk | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48081 | 0.91940 |
| 4 | home-credit-default-risk | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48341 | 0.91945 |
| 5 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 6 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 7 | home-credit-default-risk | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91930 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48177 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48177 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48177 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48177 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48177 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48177 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47979 | 0.91934 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51311 | 0.91857 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48177 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91926 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48158 | 0.91930 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48158 | 0.91930 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48158 | 0.91930 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48158 | 0.91930 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48158 | 0.91930 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50973 | 0.91901 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48158 | 0.91930 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.01624 | +0.00002 |
| 1 | best_party | 6 | paired | -0.01624 | +0.00002 |
| 1 | cost_aware | 6 | paired | -0.01624 | +0.00002 |
| 1 | diversity_selection | 6 | paired | -0.01624 | +0.00002 |
| 1 | dynamic_selection | 6 | paired | -0.01808 | -0.00011 |
| 1 | equal_weights | 6 | paired | -0.01808 | -0.00011 |
| 1 | exhaustive_selection | 6 | paired | -0.01624 | +0.00002 |
| 1 | forward_selection | 6 | paired | -0.01624 | +0.00002 |
| 1 | learned_weights | 6 | paired | -0.01808 | -0.00011 |
| 1 | stacking | 6 | paired | +0.01512 | -0.00067 |
| 1 | threshold | 6 | paired | -0.01808 | -0.00011 |
| 1 | top_k | 6 | paired | -0.01624 | +0.00002 |
| 3 | – | 6 | paired | -0.01624 | +0.00002 |
| 4 | – | 2 | paired | -0.01192 | -0.00029 |
| 7 | – | 5 | paired | -0.01702 | -0.00029 |
| 8 | backward_elimination | 2 | paired | -0.01357 | -0.00047 |
| 8 | best_party | 2 | paired | -0.01357 | -0.00047 |
| 8 | cost_aware | 2 | paired | -0.01357 | -0.00047 |
| 8 | diversity_selection | 2 | paired | -0.01357 | -0.00047 |
| 8 | dynamic_selection | 2 | paired | -0.01637 | -0.00047 |
| 8 | equal_weights | 2 | paired | -0.01637 | -0.00047 |
| 8 | exhaustive_selection | 2 | paired | -0.01357 | -0.00047 |
| 8 | forward_selection | 2 | paired | -0.01357 | -0.00047 |
| 8 | learned_weights | 2 | paired | -0.01555 | -0.00041 |
| 8 | stacking | 2 | paired | +0.01778 | -0.00117 |
| 8 | threshold | 2 | paired | -0.01637 | -0.00047 |
| 8 | top_k | 2 | paired | -0.01357 | -0.00047 |
| 9 | backward_elimination | 5 | paired | -0.01723 | -0.00034 |
| 9 | best_party | 5 | paired | -0.01482 | -0.00029 |
| 9 | cost_aware | 5 | paired | -0.01482 | -0.00029 |
| 9 | diversity_selection | 5 | paired | -0.01482 | -0.00029 |
| 9 | dynamic_selection | 5 | paired | -0.01743 | -0.00033 |
| 9 | equal_weights | 5 | paired | -0.01743 | -0.00033 |
| 9 | exhaustive_selection | 5 | paired | -0.01482 | -0.00029 |
| 9 | forward_selection | 5 | paired | -0.01482 | -0.00029 |
| 9 | learned_weights | 5 | paired | -0.01743 | -0.00033 |
| 9 | stacking | 5 | paired | +0.01333 | -0.00059 |
| 9 | threshold | 5 | paired | -0.01743 | -0.00033 |
| 9 | top_k | 5 | paired | -0.01482 | -0.00029 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01487 | -0.00025 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01487 | -0.00025 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01487 | -0.00025 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01487 | -0.00025 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01487 | -0.00025 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01487 | -0.00025 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01702 | -0.00028 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01541 | -0.00081 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01506 | -0.00019 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01568 | -0.00027 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.4476 | – | backward_elimination 0.1447, best_party 0.1323, cost_aware 0.1359, diversity_selection 0.1362, dynamic_selection 0.3804, equal_weights 0.4083, exhaustive_selection 0.1370, forward_selection 0.1330, learned_weights 0.3756, stacking 0.3771, threshold 0.3822, top_k 0.1333 | – | – |
| 2 | – | – | 8.4577 | 0.3324 | – | – | – |
| 3 | – | – | 0.0189 | 0.2173 | – | – | – |
| 4 | – | – | 0.0179 | 0.1998 | – | – | – |
| 5 | – | – | 8.7756 | 0.3370 | – | – | – |
| 6 | – | – | 10.5120 | 0.4444 | – | – | – |
| 7 | – | – | 0.0181 | 0.2137 | – | – | – |
| 8 | – | – | 6.9057 | – | backward_elimination 0.1453, best_party 0.1373, cost_aware 0.1406, diversity_selection 0.1404, dynamic_selection 0.3850, equal_weights 0.3808, exhaustive_selection 0.1383, forward_selection 0.1373, learned_weights 0.3795, stacking 0.3866, threshold 0.3965, top_k 0.1427 | – | – |
| 9 | – | – | 7.2054 | – | backward_elimination 0.1223, best_party 0.1381, cost_aware 0.1386, diversity_selection 0.1379, dynamic_selection 0.3883, equal_weights 0.3787, exhaustive_selection 0.1395, forward_selection 0.1425, learned_weights 0.3827, stacking 0.3780, threshold 0.3864, top_k 0.1387 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
