# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 3 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 4 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48587 | 0.91916 |
| 4 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48587 | 0.91916 |
| 4 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48587 | 0.91916 |
| 4 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48587 | 0.91916 |
| 4 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48587 | 0.91916 |
| 4 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91926 |
| 4 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51312 | 0.91885 |
| 4 | home-credit-default-risk | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48587 | 0.91916 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47976 | 0.91924 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47976 | 0.91924 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47976 | 0.91924 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47976 | 0.91924 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47976 | 0.91924 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47976 | 0.91924 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50938 | 0.91901 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47976 | 0.91924 |
| 6 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 7 | home-credit-default-risk | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48685 | 0.91917 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48685 | 0.91917 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48685 | 0.91917 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48685 | 0.91917 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48685 | 0.91917 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91926 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51453 | 0.91864 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48685 | 0.91917 |
| 9 | home-credit-default-risk | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.01808 | -0.00011 |
| 4 | backward_elimination | 6 | paired | -0.01808 | -0.00011 |
| 4 | best_party | 6 | paired | -0.01118 | -0.00023 |
| 4 | cost_aware | 6 | paired | -0.01118 | -0.00023 |
| 4 | diversity_selection | 6 | paired | -0.01118 | -0.00023 |
| 4 | dynamic_selection | 6 | paired | -0.01808 | -0.00011 |
| 4 | equal_weights | 6 | paired | -0.01808 | -0.00011 |
| 4 | exhaustive_selection | 6 | paired | -0.01118 | -0.00023 |
| 4 | forward_selection | 6 | paired | -0.01118 | -0.00023 |
| 4 | learned_weights | 6 | paired | -0.01788 | -0.00013 |
| 4 | stacking | 6 | paired | +0.01608 | -0.00054 |
| 4 | threshold | 6 | paired | -0.01808 | -0.00011 |
| 4 | top_k | 6 | paired | -0.01118 | -0.00023 |
| 5 | backward_elimination | 2 | paired | -0.01557 | -0.00050 |
| 5 | best_party | 2 | paired | -0.01557 | -0.00050 |
| 5 | cost_aware | 2 | paired | -0.01557 | -0.00050 |
| 5 | diversity_selection | 2 | paired | -0.01557 | -0.00050 |
| 5 | dynamic_selection | 2 | paired | -0.01637 | -0.00047 |
| 5 | equal_weights | 2 | paired | -0.01637 | -0.00047 |
| 5 | exhaustive_selection | 2 | paired | -0.01557 | -0.00050 |
| 5 | forward_selection | 2 | paired | -0.01557 | -0.00050 |
| 5 | learned_weights | 2 | paired | -0.01637 | -0.00047 |
| 5 | stacking | 2 | paired | +0.01404 | -0.00073 |
| 5 | threshold | 2 | paired | -0.01637 | -0.00047 |
| 5 | top_k | 2 | paired | -0.01557 | -0.00050 |
| 7 | – | 2 | paired | -0.01637 | -0.00047 |
| 8 | backward_elimination | 3 | paired | -0.01723 | -0.00033 |
| 8 | best_party | 3 | paired | -0.00955 | -0.00042 |
| 8 | cost_aware | 3 | paired | -0.00955 | -0.00042 |
| 8 | diversity_selection | 3 | paired | -0.00955 | -0.00042 |
| 8 | dynamic_selection | 3 | paired | -0.01743 | -0.00033 |
| 8 | equal_weights | 3 | paired | -0.01743 | -0.00033 |
| 8 | exhaustive_selection | 3 | paired | -0.00955 | -0.00042 |
| 8 | forward_selection | 3 | paired | -0.00955 | -0.00042 |
| 8 | learned_weights | 3 | paired | -0.01723 | -0.00034 |
| 8 | stacking | 3 | paired | +0.01814 | -0.00096 |
| 8 | threshold | 3 | paired | -0.01743 | -0.00033 |
| 8 | top_k | 3 | paired | -0.00955 | -0.00042 |
| 9 | – | 3 | paired | -0.01723 | -0.00033 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01608 | -0.00074 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01716 | -0.00031 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01210 | -0.00038 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01210 | -0.00038 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01210 | -0.00038 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01722 | -0.00030 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01210 | -0.00038 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01696 | -0.00031 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01210 | -0.00038 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01210 | -0.00038 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0847 | 0.5347 | – | 7372800 | – |
| 2 | – | – | 18.0035 | 1.1324 | – | – | – |
| 3 | – | – | 19.0328 | 1.2919 | – | – | – |
| 4 | – | – | 15.2798 | – | backward_elimination 1.2155, best_party 0.2362, cost_aware 0.2439, diversity_selection 0.3061, dynamic_selection 2.8359, equal_weights 2.3525, exhaustive_selection 0.5678, forward_selection 0.3418, learned_weights 1.7852, stacking 1.8694, threshold 2.7941, top_k 0.3365 | 15118336 | – |
| 5 | – | – | 21.9475 | – | backward_elimination 0.5779, best_party 0.5620, cost_aware 0.2578, diversity_selection 0.5444, dynamic_selection 2.2104, equal_weights 2.2421, exhaustive_selection 0.5723, forward_selection 0.3837, learned_weights 2.1460, stacking 2.4373, threshold 2.1610, top_k 0.2139 | 30060544 | – |
| 6 | – | – | 18.7499 | 1.3486 | – | – | – |
| 7 | – | – | 0.2132 | 1.0835 | – | 7372800 | – |
| 8 | – | – | 17.5838 | – | backward_elimination 0.3729, best_party 0.3619, cost_aware 0.2740, diversity_selection 0.2844, dynamic_selection 1.9407, equal_weights 2.0147, exhaustive_selection 0.2946, forward_selection 0.3319, learned_weights 3.2201, stacking 1.7075, threshold 2.7884, top_k 0.2389 | 35897344 | – |
| 9 | – | – | 0.1136 | 0.8624 | – | 8241152 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
