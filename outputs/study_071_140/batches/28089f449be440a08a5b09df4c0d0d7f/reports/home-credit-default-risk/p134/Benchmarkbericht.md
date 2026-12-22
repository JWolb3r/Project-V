# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47937 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 3 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48749 | 0.91934 |
| 3 | home-credit-default-risk | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48749 | 0.91934 |
| 3 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48749 | 0.91934 |
| 3 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48749 | 0.91934 |
| 3 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48749 | 0.91934 |
| 3 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48749 | 0.91934 |
| 3 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48000 | 0.91935 |
| 3 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.51986 | 0.91872 |
| 3 | home-credit-default-risk | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48749 | 0.91934 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47937 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48434 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48434 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48434 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48434 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48434 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48016 | 0.91922 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.51937 | 0.91874 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48434 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48749 | 0.91934 |
| 6 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47955 | 0.91921 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48556 | 0.91940 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48556 | 0.91940 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48556 | 0.91940 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48556 | 0.91940 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48556 | 0.91940 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47978 | 0.91930 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.52250 | 0.91911 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48556 | 0.91940 |
| 8 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 9 | home-credit-default-risk | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91922 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.01703 | -0.00033 |
| 3 | backward_elimination | 8 | paired | -0.00955 | -0.00005 |
| 3 | best_party | 8 | paired | -0.00955 | -0.00005 |
| 3 | cost_aware | 8 | paired | -0.00955 | -0.00005 |
| 3 | diversity_selection | 8 | paired | -0.00955 | -0.00005 |
| 3 | dynamic_selection | 8 | paired | -0.01808 | -0.00011 |
| 3 | equal_weights | 8 | paired | -0.01808 | -0.00011 |
| 3 | exhaustive_selection | 8 | paired | -0.00955 | -0.00005 |
| 3 | forward_selection | 8 | paired | -0.00955 | -0.00005 |
| 3 | learned_weights | 8 | paired | -0.01705 | -0.00003 |
| 3 | stacking | 8 | paired | +0.02282 | -0.00067 |
| 3 | threshold | 8 | paired | -0.01808 | -0.00011 |
| 3 | top_k | 8 | paired | -0.00955 | -0.00005 |
| 4 | backward_elimination | 6 | paired | -0.01703 | -0.00033 |
| 4 | best_party | 6 | paired | -0.01206 | -0.00033 |
| 4 | cost_aware | 6 | paired | -0.01206 | -0.00033 |
| 4 | diversity_selection | 6 | paired | -0.01206 | -0.00033 |
| 4 | dynamic_selection | 6 | paired | -0.01743 | -0.00033 |
| 4 | equal_weights | 6 | paired | -0.01743 | -0.00033 |
| 4 | exhaustive_selection | 6 | paired | -0.01206 | -0.00033 |
| 4 | forward_selection | 6 | paired | -0.01206 | -0.00033 |
| 4 | learned_weights | 6 | paired | -0.01624 | -0.00037 |
| 4 | stacking | 6 | paired | +0.02297 | -0.00086 |
| 4 | threshold | 6 | paired | -0.01743 | -0.00033 |
| 4 | top_k | 6 | paired | -0.01206 | -0.00033 |
| 5 | – | 8 | paired | -0.00955 | -0.00005 |
| 7 | backward_elimination | 2 | paired | -0.01578 | -0.00054 |
| 7 | best_party | 2 | paired | -0.00977 | -0.00034 |
| 7 | cost_aware | 2 | paired | -0.00977 | -0.00034 |
| 7 | diversity_selection | 2 | paired | -0.00977 | -0.00034 |
| 7 | dynamic_selection | 2 | paired | -0.01637 | -0.00047 |
| 7 | equal_weights | 2 | paired | -0.01637 | -0.00047 |
| 7 | exhaustive_selection | 2 | paired | -0.00977 | -0.00034 |
| 7 | forward_selection | 2 | paired | -0.00977 | -0.00034 |
| 7 | learned_weights | 2 | paired | -0.01555 | -0.00044 |
| 7 | stacking | 2 | paired | +0.02717 | -0.00063 |
| 7 | threshold | 2 | paired | -0.01637 | -0.00047 |
| 7 | top_k | 2 | paired | -0.00977 | -0.00034 |
| 9 | – | 2 | paired | -0.01638 | -0.00052 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01046 | -0.00024 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01046 | -0.00024 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01046 | -0.00024 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02432 | -0.00072 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01046 | -0.00024 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01046 | -0.00024 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01432 | -0.00030 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01628 | -0.00028 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01412 | -0.00030 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01046 | -0.00024 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0163 | 0.1775 | – | – | – |
| 2 | – | – | 8.5797 | 0.3291 | – | – | – |
| 3 | – | – | 6.8522 | – | backward_elimination 0.1021, best_party 0.1174, cost_aware 0.1180, diversity_selection 0.0980, dynamic_selection 0.4488, equal_weights 0.4451, exhaustive_selection 0.0993, forward_selection 0.0991, learned_weights 0.4303, stacking 0.3851, threshold 0.4260, top_k 0.1011 | – | – |
| 4 | – | – | 7.2464 | – | backward_elimination 0.1378, best_party 0.2077, cost_aware 0.2296, diversity_selection 0.1988, dynamic_selection 0.3855, equal_weights 0.3772, exhaustive_selection 0.1986, forward_selection 0.1894, learned_weights 0.4188, stacking 0.4224, threshold 0.4053, top_k 0.1955 | – | – |
| 5 | – | – | 0.0188 | 0.1546 | – | – | – |
| 6 | – | – | 8.5103 | 0.3221 | – | – | – |
| 7 | – | – | 8.0069 | – | backward_elimination 0.1106, best_party 0.2428, cost_aware 0.2113, diversity_selection 0.2251, dynamic_selection 0.4614, equal_weights 0.4127, exhaustive_selection 0.2105, forward_selection 0.2872, learned_weights 0.4424, stacking 0.4321, threshold 0.4791, top_k 0.2484 | – | – |
| 8 | – | – | 8.8271 | 0.3534 | – | – | – |
| 9 | – | – | 0.0190 | 0.1922 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
