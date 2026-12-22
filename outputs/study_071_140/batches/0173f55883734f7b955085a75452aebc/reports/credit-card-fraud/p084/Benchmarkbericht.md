# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90614 | 0.99958 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90614 | 0.99958 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90614 | 0.99958 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90614 | 0.99958 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71851 | 0.99905 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77164 | 0.99917 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90614 | 0.99958 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90614 | 0.99958 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90614 | 0.99958 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88697 | 0.99951 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90614 | 0.99958 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90614 | 0.99958 |
| 3 | credit-card-fraud | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82726 | 0.99932 |
| 4 | credit-card-fraud | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52532 | 0.99870 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.75721 | 0.99914 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77164 | 0.99917 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91075 | 0.99960 |
| 6 | credit-card-fraud | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.74220 | 0.99910 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.75721 | 0.99914 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86653 | 0.99944 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 7 | credit-card-fraud | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 8 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 9 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | +0.01426 | +0.00005 |
| 2 | best_party | 8 | paired | +0.01426 | +0.00005 |
| 2 | cost_aware | 8 | paired | +0.01426 | +0.00005 |
| 2 | diversity_selection | 8 | paired | +0.01426 | +0.00005 |
| 2 | dynamic_selection | 8 | paired | -0.17337 | -0.00047 |
| 2 | equal_weights | 8 | paired | -0.12024 | -0.00035 |
| 2 | exhaustive_selection | 8 | paired | +0.01426 | +0.00005 |
| 2 | forward_selection | 8 | paired | +0.01426 | +0.00005 |
| 2 | learned_weights | 8 | paired | +0.01426 | +0.00005 |
| 2 | stacking | 8 | paired | -0.00491 | -0.00002 |
| 2 | threshold | 8 | paired | +0.01426 | +0.00005 |
| 2 | top_k | 8 | paired | +0.01426 | +0.00005 |
| 3 | – | 8 | paired | -0.06462 | -0.00021 |
| 4 | – | 1 | paired | -0.37615 | -0.00086 |
| 5 | backward_elimination | 1 | paired | +0.00929 | +0.00004 |
| 5 | best_party | 1 | paired | +0.00929 | +0.00004 |
| 5 | cost_aware | 1 | paired | +0.00929 | +0.00004 |
| 5 | diversity_selection | 1 | paired | +0.00929 | +0.00004 |
| 5 | dynamic_selection | 1 | paired | -0.14425 | -0.00042 |
| 5 | equal_weights | 1 | paired | -0.12983 | -0.00039 |
| 5 | exhaustive_selection | 1 | paired | +0.00929 | +0.00004 |
| 5 | forward_selection | 1 | paired | +0.00929 | +0.00004 |
| 5 | learned_weights | 1 | paired | +0.00929 | +0.00004 |
| 5 | stacking | 1 | paired | -0.02970 | -0.00011 |
| 5 | threshold | 1 | paired | +0.00929 | +0.00004 |
| 5 | top_k | 1 | paired | +0.00929 | +0.00004 |
| 6 | – | 9 | paired | -0.01472 | -0.00005 |
| 7 | backward_elimination | 9 | paired | -0.01472 | -0.00005 |
| 7 | best_party | 9 | paired | -0.01472 | -0.00005 |
| 7 | cost_aware | 9 | paired | -0.01472 | -0.00005 |
| 7 | diversity_selection | 9 | paired | -0.01472 | -0.00005 |
| 7 | dynamic_selection | 9 | paired | -0.15451 | -0.00044 |
| 7 | equal_weights | 9 | paired | -0.13950 | -0.00040 |
| 7 | exhaustive_selection | 9 | paired | -0.01472 | -0.00005 |
| 7 | forward_selection | 9 | paired | -0.01472 | -0.00005 |
| 7 | learned_weights | 9 | paired | -0.03019 | -0.00011 |
| 7 | stacking | 9 | paired | -0.03551 | -0.00012 |
| 7 | threshold | 9 | paired | -0.05774 | -0.00019 |
| 7 | top_k | 9 | paired | -0.01472 | -0.00005 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00294 | +0.00001 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00294 | +0.00001 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15183 | -0.00037 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00221 | -0.00001 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00294 | +0.00001 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02337 | -0.00008 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15738 | -0.00044 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00294 | +0.00001 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00294 | +0.00001 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00294 | +0.00001 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01140 | -0.00004 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00294 | +0.00001 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12986 | -0.00038 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 71.0466 | 0.2316 | – | – | – |
| 2 | – | – | 145.6701 | – | backward_elimination 0.1915, best_party 0.1932, cost_aware 0.1951, diversity_selection 0.1867, dynamic_selection 0.9502, equal_weights 0.9235, exhaustive_selection 0.1858, forward_selection 0.1866, learned_weights 0.9340, stacking 0.9429, threshold 0.1914, top_k 0.1879 | – | – |
| 3 | – | – | 0.0229 | 0.2588 | – | – | – |
| 4 | – | – | 0.0229 | 0.1990 | – | – | – |
| 5 | – | – | 149.7605 | – | backward_elimination 0.2036, best_party 0.2042, cost_aware 0.2011, diversity_selection 0.2016, dynamic_selection 0.9737, equal_weights 0.9547, exhaustive_selection 0.2010, forward_selection 0.1992, learned_weights 0.9650, stacking 0.9709, threshold 0.2017, top_k 0.2020 | – | – |
| 6 | – | – | 0.0208 | 0.2403 | – | – | – |
| 7 | – | – | 153.2003 | – | backward_elimination 0.1981, best_party 0.1992, cost_aware 0.1952, diversity_selection 0.1991, dynamic_selection 0.9717, equal_weights 0.9889, exhaustive_selection 0.1947, forward_selection 0.2001, learned_weights 0.9715, stacking 0.9843, threshold 0.5188, top_k 0.2764 | – | – |
| 8 | – | – | 71.2822 | 0.2316 | – | – | – |
| 9 | – | – | 74.5802 | 0.2310 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
