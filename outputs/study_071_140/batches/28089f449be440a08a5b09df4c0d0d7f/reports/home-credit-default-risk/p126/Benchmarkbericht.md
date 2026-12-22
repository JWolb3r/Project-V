# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49207 | 0.91968 |
| 2 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 3 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 4 | home-credit-default-risk | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49457 | 0.91930 |
| 5 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 6 | home-credit-default-risk | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48177 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49457 | 0.91930 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49457 | 0.91930 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49457 | 0.91930 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49457 | 0.91930 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49457 | 0.91930 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49457 | 0.91930 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48512 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.52358 | 0.91878 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49457 | 0.91930 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49207 | 0.91968 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49207 | 0.91968 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49207 | 0.91968 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49207 | 0.91968 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49207 | 0.91968 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49207 | 0.91968 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48501 | 0.91952 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.52313 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49207 | 0.91968 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48177 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48177 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48177 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48177 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48177 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48177 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51724 | 0.91883 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48177 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.00327 | -0.00007 |
| 4 | – | 5 | paired | -0.00248 | -0.00008 |
| 6 | – | 3 | paired | -0.01463 | -0.00033 |
| 7 | backward_elimination | 5 | paired | -0.00248 | -0.00008 |
| 7 | best_party | 5 | paired | -0.00248 | -0.00008 |
| 7 | cost_aware | 5 | paired | -0.00248 | -0.00008 |
| 7 | diversity_selection | 5 | paired | -0.00248 | -0.00008 |
| 7 | dynamic_selection | 5 | paired | -0.01808 | -0.00011 |
| 7 | equal_weights | 5 | paired | -0.01808 | -0.00011 |
| 7 | exhaustive_selection | 5 | paired | -0.00248 | -0.00008 |
| 7 | forward_selection | 5 | paired | -0.00248 | -0.00008 |
| 7 | learned_weights | 5 | paired | -0.01192 | -0.00011 |
| 7 | stacking | 5 | paired | +0.02654 | -0.00060 |
| 7 | threshold | 5 | paired | -0.01808 | -0.00011 |
| 7 | top_k | 5 | paired | -0.00248 | -0.00008 |
| 8 | backward_elimination | 2 | paired | -0.00327 | -0.00007 |
| 8 | best_party | 2 | paired | -0.00327 | -0.00007 |
| 8 | cost_aware | 2 | paired | -0.00327 | -0.00007 |
| 8 | diversity_selection | 2 | paired | -0.00327 | -0.00007 |
| 8 | dynamic_selection | 2 | paired | -0.01637 | -0.00047 |
| 8 | equal_weights | 2 | paired | -0.01637 | -0.00047 |
| 8 | exhaustive_selection | 2 | paired | -0.00327 | -0.00007 |
| 8 | forward_selection | 2 | paired | -0.00327 | -0.00007 |
| 8 | learned_weights | 2 | paired | -0.01032 | -0.00023 |
| 8 | stacking | 2 | paired | +0.02779 | -0.00047 |
| 8 | threshold | 2 | paired | -0.01637 | -0.00047 |
| 8 | top_k | 2 | paired | -0.00327 | -0.00007 |
| 9 | backward_elimination | 3 | paired | -0.01463 | -0.00033 |
| 9 | best_party | 3 | paired | -0.01463 | -0.00033 |
| 9 | cost_aware | 3 | paired | -0.01463 | -0.00033 |
| 9 | diversity_selection | 3 | paired | -0.01463 | -0.00033 |
| 9 | dynamic_selection | 3 | paired | -0.01743 | -0.00033 |
| 9 | equal_weights | 3 | paired | -0.01743 | -0.00033 |
| 9 | exhaustive_selection | 3 | paired | -0.01463 | -0.00033 |
| 9 | forward_selection | 3 | paired | -0.01463 | -0.00033 |
| 9 | learned_weights | 3 | paired | -0.01722 | -0.00031 |
| 9 | stacking | 3 | paired | +0.02084 | -0.00076 |
| 9 | threshold | 3 | paired | -0.01743 | -0.00033 |
| 9 | top_k | 3 | paired | -0.01463 | -0.00033 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00679 | -0.00016 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00679 | -0.00016 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02505 | -0.00061 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00679 | -0.00016 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00679 | -0.00016 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00679 | -0.00016 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00679 | -0.00016 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01316 | -0.00022 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00679 | -0.00016 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00679 | -0.00016 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0230 | 0.2582 | – | – | – |
| 2 | – | – | 8.4722 | 0.3432 | – | – | – |
| 3 | – | – | 8.5799 | 0.3326 | – | – | – |
| 4 | – | – | 0.0214 | 0.2500 | – | – | – |
| 5 | – | – | 8.5669 | 0.3720 | – | – | – |
| 6 | – | – | 0.0254 | 0.2641 | – | – | – |
| 7 | – | – | 6.6701 | – | backward_elimination 0.1755, best_party 0.1522, cost_aware 0.1536, diversity_selection 0.1707, dynamic_selection 0.3263, equal_weights 0.3125, exhaustive_selection 0.1578, forward_selection 0.1623, learned_weights 0.3420, stacking 0.3449, threshold 0.3190, top_k 0.1523 | – | – |
| 8 | – | – | 6.6531 | – | backward_elimination 0.1879, best_party 0.1647, cost_aware 0.1828, diversity_selection 0.1756, dynamic_selection 0.3559, equal_weights 0.3297, exhaustive_selection 0.1632, forward_selection 0.1627, learned_weights 0.3089, stacking 0.3178, threshold 0.3120, top_k 0.1714 | – | – |
| 9 | – | – | 6.9110 | – | backward_elimination 0.1833, best_party 0.1659, cost_aware 0.1720, diversity_selection 0.1680, dynamic_selection 0.3557, equal_weights 0.3900, exhaustive_selection 0.1852, forward_selection 0.1798, learned_weights 0.3190, stacking 0.3256, threshold 0.3196, top_k 0.1542 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
