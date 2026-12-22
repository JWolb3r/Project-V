# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82726 | 0.99932 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82726 | 0.99932 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82726 | 0.99932 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82726 | 0.99932 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78952 | 0.99921 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82125 | 0.99930 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82726 | 0.99932 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82726 | 0.99932 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83317 | 0.99933 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84943 | 0.99935 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81514 | 0.99928 |
| 2 | credit-card-fraud | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82726 | 0.99932 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79226 | 0.99923 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80537 | 0.99926 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 4 | credit-card-fraud | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85646 | 0.99928 |
| 5 | credit-card-fraud | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 6 | credit-card-fraud | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.76146 | 0.99910 |
| 7 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 8 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85646 | 0.99928 |
| 8 | credit-card-fraud | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85646 | 0.99928 |
| 8 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85646 | 0.99928 |
| 8 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85646 | 0.99928 |
| 8 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.76450 | 0.99916 |
| 8 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79888 | 0.99925 |
| 8 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85646 | 0.99928 |
| 8 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85646 | 0.99928 |
| 8 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86349 | 0.99942 |
| 8 | credit-card-fraud | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |
| 8 | credit-card-fraud | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85646 | 0.99928 |
| 9 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.06945 | -0.00023 |
| 2 | best_party | 9 | paired | -0.06945 | -0.00023 |
| 2 | cost_aware | 9 | paired | -0.06945 | -0.00023 |
| 2 | diversity_selection | 9 | paired | -0.06945 | -0.00023 |
| 2 | dynamic_selection | 9 | paired | -0.10719 | -0.00033 |
| 2 | equal_weights | 9 | paired | -0.07546 | -0.00025 |
| 2 | exhaustive_selection | 9 | paired | -0.06945 | -0.00023 |
| 2 | forward_selection | 9 | paired | -0.06945 | -0.00023 |
| 2 | learned_weights | 9 | paired | -0.06354 | -0.00021 |
| 2 | stacking | 9 | paired | -0.04728 | -0.00019 |
| 2 | threshold | 9 | paired | -0.08158 | -0.00026 |
| 2 | top_k | 9 | paired | -0.06945 | -0.00023 |
| 3 | backward_elimination | 1 | paired | -0.00642 | -0.00002 |
| 3 | best_party | 1 | paired | -0.03185 | -0.00011 |
| 3 | cost_aware | 1 | paired | -0.03185 | -0.00011 |
| 3 | diversity_selection | 1 | paired | -0.00642 | -0.00002 |
| 3 | dynamic_selection | 1 | paired | -0.10921 | -0.00033 |
| 3 | equal_weights | 1 | paired | -0.09609 | -0.00030 |
| 3 | exhaustive_selection | 1 | paired | -0.00642 | -0.00002 |
| 3 | forward_selection | 1 | paired | -0.00642 | -0.00002 |
| 3 | learned_weights | 1 | paired | -0.02660 | -0.00009 |
| 3 | stacking | 1 | paired | -0.02660 | -0.00009 |
| 3 | threshold | 1 | paired | -0.00642 | -0.00002 |
| 3 | top_k | 1 | paired | -0.00642 | -0.00002 |
| 4 | – | 7 | paired | -0.03542 | -0.00025 |
| 5 | – | 1 | paired | -0.03185 | -0.00011 |
| 6 | – | 9 | paired | -0.13525 | -0.00044 |
| 8 | backward_elimination | 7 | paired | -0.03542 | -0.00025 |
| 8 | best_party | 7 | paired | -0.03542 | -0.00025 |
| 8 | cost_aware | 7 | paired | -0.03542 | -0.00025 |
| 8 | diversity_selection | 7 | paired | -0.03542 | -0.00025 |
| 8 | dynamic_selection | 7 | paired | -0.12739 | -0.00037 |
| 8 | equal_weights | 7 | paired | -0.09300 | -0.00028 |
| 8 | exhaustive_selection | 7 | paired | -0.03542 | -0.00025 |
| 8 | forward_selection | 7 | paired | -0.03542 | -0.00025 |
| 8 | learned_weights | 7 | paired | -0.02839 | -0.00011 |
| 8 | stacking | 7 | paired | -0.00801 | -0.00004 |
| 8 | threshold | 7 | paired | -0.04993 | -0.00016 |
| 8 | top_k | 7 | paired | -0.03542 | -0.00025 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03709 | -0.00016 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04557 | -0.00019 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04557 | -0.00019 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08819 | -0.00028 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03709 | -0.00016 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11459 | -0.00035 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06751 | -0.00026 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03951 | -0.00013 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03709 | -0.00016 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02730 | -0.00011 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03709 | -0.00016 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03709 | -0.00016 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04598 | -0.00015 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 75.1331 | 0.2295 | – | – | – |
| 2 | – | – | 151.3767 | – | backward_elimination 0.2213, best_party 0.2484, cost_aware 0.2038, diversity_selection 0.1968, dynamic_selection 0.9693, equal_weights 0.9624, exhaustive_selection 0.1830, forward_selection 0.1800, learned_weights 0.9473, stacking 0.9480, threshold 0.7504, top_k 0.2007 | – | – |
| 3 | – | – | 151.1881 | – | backward_elimination 0.3847, best_party 0.1897, cost_aware 0.1848, diversity_selection 0.3781, dynamic_selection 0.9456, equal_weights 0.9553, exhaustive_selection 0.3712, forward_selection 0.3770, learned_weights 0.9474, stacking 0.9457, threshold 0.3804, top_k 0.3754 | – | – |
| 4 | – | – | 0.0225 | 0.2472 | – | – | – |
| 5 | – | – | 0.0227 | 0.2457 | – | – | – |
| 6 | – | – | 0.0228 | 0.2226 | – | – | – |
| 7 | – | – | 71.5461 | 0.2463 | – | – | – |
| 8 | – | – | 145.1791 | – | backward_elimination 0.1916, best_party 0.1970, cost_aware 0.1928, diversity_selection 0.1903, dynamic_selection 0.9729, equal_weights 0.9629, exhaustive_selection 0.1914, forward_selection 0.1896, learned_weights 0.9691, stacking 0.9669, threshold 0.5846, top_k 0.1979 | – | – |
| 9 | – | – | 74.7926 | 0.2319 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
