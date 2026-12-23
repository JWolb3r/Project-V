# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49573 | 0.91939 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49573 | 0.91939 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49573 | 0.91939 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49573 | 0.91939 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49573 | 0.91939 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49573 | 0.91939 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49557 | 0.91943 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.52717 | 0.91856 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49573 | 0.91939 |
| 2 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 3 | home-credit-default-risk | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48660 | 0.91956 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48660 | 0.91956 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48660 | 0.91956 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48660 | 0.91956 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48660 | 0.91956 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48660 | 0.91956 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48660 | 0.91956 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48061 | 0.91939 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.52033 | 0.91890 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48660 | 0.91956 |
| 5 | home-credit-default-risk | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49573 | 0.91939 |
| 6 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49377 | 0.91921 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49377 | 0.91921 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49377 | 0.91921 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49377 | 0.91921 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49377 | 0.91921 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49377 | 0.91921 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49377 | 0.91921 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.52693 | 0.91846 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49377 | 0.91921 |
| 8 | home-credit-default-risk | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49377 | 0.91921 |
| 9 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00131 | +0.00000 |
| 1 | best_party | 9 | paired | -0.00131 | +0.00000 |
| 1 | cost_aware | 9 | paired | -0.00131 | +0.00000 |
| 1 | diversity_selection | 9 | paired | -0.00131 | +0.00000 |
| 1 | dynamic_selection | 9 | paired | -0.01808 | -0.00011 |
| 1 | equal_weights | 9 | paired | -0.01808 | -0.00011 |
| 1 | exhaustive_selection | 9 | paired | -0.00131 | +0.00000 |
| 1 | forward_selection | 9 | paired | -0.00131 | +0.00000 |
| 1 | learned_weights | 9 | paired | -0.00148 | +0.00005 |
| 1 | stacking | 9 | paired | +0.03013 | -0.00083 |
| 1 | threshold | 9 | paired | -0.01808 | -0.00011 |
| 1 | top_k | 9 | paired | -0.00131 | +0.00000 |
| 3 | – | 2 | paired | -0.00874 | -0.00018 |
| 4 | backward_elimination | 2 | paired | -0.00874 | -0.00018 |
| 4 | best_party | 2 | paired | -0.00874 | -0.00018 |
| 4 | cost_aware | 2 | paired | -0.00874 | -0.00018 |
| 4 | diversity_selection | 2 | paired | -0.00874 | -0.00018 |
| 4 | dynamic_selection | 2 | paired | -0.01616 | -0.00046 |
| 4 | equal_weights | 2 | paired | -0.01616 | -0.00046 |
| 4 | exhaustive_selection | 2 | paired | -0.00874 | -0.00018 |
| 4 | forward_selection | 2 | paired | -0.00874 | -0.00018 |
| 4 | learned_weights | 2 | paired | -0.01473 | -0.00036 |
| 4 | stacking | 2 | paired | +0.02499 | -0.00085 |
| 4 | threshold | 2 | paired | -0.01616 | -0.00046 |
| 4 | top_k | 2 | paired | -0.00874 | -0.00018 |
| 5 | – | 9 | paired | -0.00131 | +0.00000 |
| 7 | backward_elimination | 6 | paired | -0.00263 | -0.00039 |
| 7 | best_party | 6 | paired | -0.00263 | -0.00039 |
| 7 | cost_aware | 6 | paired | -0.00263 | -0.00039 |
| 7 | diversity_selection | 6 | paired | -0.00263 | -0.00039 |
| 7 | dynamic_selection | 6 | paired | -0.01743 | -0.00033 |
| 7 | equal_weights | 6 | paired | -0.01743 | -0.00033 |
| 7 | exhaustive_selection | 6 | paired | -0.00263 | -0.00039 |
| 7 | forward_selection | 6 | paired | -0.00263 | -0.00039 |
| 7 | learned_weights | 6 | paired | -0.00263 | -0.00039 |
| 7 | stacking | 6 | paired | +0.03053 | -0.00114 |
| 7 | threshold | 6 | paired | -0.01743 | -0.00033 |
| 7 | top_k | 6 | paired | -0.00263 | -0.00039 |
| 8 | – | 6 | paired | -0.00263 | -0.00039 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01722 | -0.00030 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00423 | -0.00019 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00423 | -0.00019 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00423 | -0.00019 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01722 | -0.00030 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00423 | -0.00019 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00423 | -0.00019 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02855 | -0.00094 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00423 | -0.00019 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00628 | -0.00023 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00423 | -0.00019 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00423 | -0.00019 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01722 | -0.00030 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.7320 | – | backward_elimination 0.1896, best_party 0.1880, cost_aware 0.1823, diversity_selection 0.1972, dynamic_selection 0.3230, equal_weights 0.3701, exhaustive_selection 0.1949, forward_selection 0.2245, learned_weights 0.3291, stacking 0.3096, threshold 0.3321, top_k 0.1832 | – | – |
| 2 | – | – | 9.8014 | 0.4534 | – | – | – |
| 3 | – | – | 0.0184 | 0.2744 | – | – | – |
| 4 | – | – | 7.3862 | – | backward_elimination 0.1824, best_party 0.1974, cost_aware 0.1869, diversity_selection 0.1881, dynamic_selection 0.3633, equal_weights 0.3296, exhaustive_selection 0.1886, forward_selection 0.1874, learned_weights 0.3154, stacking 0.3090, threshold 0.2981, top_k 0.1704 | – | – |
| 5 | – | – | 0.0270 | 0.3554 | – | – | – |
| 6 | – | – | 9.0236 | 0.4180 | – | – | – |
| 7 | – | – | 7.2223 | – | backward_elimination 0.1963, best_party 0.1871, cost_aware 0.1884, diversity_selection 0.1780, dynamic_selection 0.3585, equal_weights 0.3125, exhaustive_selection 0.1856, forward_selection 0.1909, learned_weights 0.2950, stacking 0.3469, threshold 0.3440, top_k 0.1965 | – | – |
| 8 | – | – | 0.0232 | 0.3008 | – | – | – |
| 9 | – | – | 9.3923 | 0.4167 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
