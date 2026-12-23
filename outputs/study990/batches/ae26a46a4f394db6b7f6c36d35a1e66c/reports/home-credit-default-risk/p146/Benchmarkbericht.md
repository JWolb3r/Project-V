# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 2 | home-credit-default-risk | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 3 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 4 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 5 | home-credit-default-risk | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48016 | 0.91924 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48016 | 0.91924 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48016 | 0.91924 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48016 | 0.91924 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48016 | 0.91924 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50776 | 0.91898 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48016 | 0.91924 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48095 | 0.91919 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48095 | 0.91919 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48095 | 0.91919 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48095 | 0.91919 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48095 | 0.91919 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50517 | 0.91882 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48095 | 0.91919 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48015 | 0.91921 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48015 | 0.91921 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48015 | 0.91921 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48015 | 0.91921 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48015 | 0.91921 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48015 | 0.91921 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50391 | 0.91914 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48015 | 0.91921 |
| 9 | home-credit-default-risk | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.01616 | -0.00046 |
| 5 | – | 4 | paired | -0.01808 | -0.00011 |
| 6 | backward_elimination | 4 | paired | -0.01808 | -0.00011 |
| 6 | best_party | 4 | paired | -0.01688 | -0.00015 |
| 6 | cost_aware | 4 | paired | -0.01688 | -0.00015 |
| 6 | diversity_selection | 4 | paired | -0.01688 | -0.00015 |
| 6 | dynamic_selection | 4 | paired | -0.01808 | -0.00011 |
| 6 | equal_weights | 4 | paired | -0.01808 | -0.00011 |
| 6 | exhaustive_selection | 4 | paired | -0.01688 | -0.00015 |
| 6 | forward_selection | 4 | paired | -0.01688 | -0.00015 |
| 6 | learned_weights | 4 | paired | -0.01808 | -0.00011 |
| 6 | stacking | 4 | paired | +0.01072 | -0.00041 |
| 6 | threshold | 4 | paired | -0.01808 | -0.00011 |
| 6 | top_k | 4 | paired | -0.01688 | -0.00015 |
| 7 | backward_elimination | 3 | paired | -0.01722 | -0.00031 |
| 7 | best_party | 3 | paired | -0.01545 | -0.00041 |
| 7 | cost_aware | 3 | paired | -0.01545 | -0.00041 |
| 7 | diversity_selection | 3 | paired | -0.01545 | -0.00041 |
| 7 | dynamic_selection | 3 | paired | -0.01743 | -0.00033 |
| 7 | equal_weights | 3 | paired | -0.01743 | -0.00033 |
| 7 | exhaustive_selection | 3 | paired | -0.01545 | -0.00041 |
| 7 | forward_selection | 3 | paired | -0.01545 | -0.00041 |
| 7 | learned_weights | 3 | paired | -0.01722 | -0.00031 |
| 7 | stacking | 3 | paired | +0.00877 | -0.00078 |
| 7 | threshold | 3 | paired | -0.01743 | -0.00033 |
| 7 | top_k | 3 | paired | -0.01545 | -0.00041 |
| 8 | backward_elimination | 1 | paired | -0.01518 | -0.00054 |
| 8 | best_party | 1 | paired | -0.01518 | -0.00054 |
| 8 | cost_aware | 1 | paired | -0.01518 | -0.00054 |
| 8 | diversity_selection | 1 | paired | -0.01518 | -0.00054 |
| 8 | dynamic_selection | 1 | paired | -0.01637 | -0.00047 |
| 8 | equal_weights | 1 | paired | -0.01637 | -0.00047 |
| 8 | exhaustive_selection | 1 | paired | -0.01518 | -0.00054 |
| 8 | forward_selection | 1 | paired | -0.01518 | -0.00054 |
| 8 | learned_weights | 1 | paired | -0.01637 | -0.00047 |
| 8 | stacking | 1 | paired | +0.00858 | -0.00060 |
| 8 | threshold | 1 | paired | -0.01637 | -0.00047 |
| 8 | top_k | 1 | paired | -0.01518 | -0.00054 |
| 9 | – | 3 | paired | -0.01722 | -0.00031 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00935 | -0.00060 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01584 | -0.00036 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01584 | -0.00036 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01584 | -0.00036 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01584 | -0.00036 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01584 | -0.00036 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01715 | -0.00029 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01722 | -0.00030 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01683 | -0.00032 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01584 | -0.00036 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 19.2264 | 1.1165 | – | – | – |
| 2 | – | – | 0.1870 | 1.1496 | – | 7630848 | – |
| 3 | – | – | 18.7203 | 1.0431 | – | – | – |
| 4 | – | – | 18.6076 | 1.0371 | – | – | – |
| 5 | – | – | 0.0860 | 0.4245 | – | 7397376 | – |
| 6 | – | – | 15.8934 | – | backward_elimination 0.3719, best_party 0.5088, cost_aware 0.3938, diversity_selection 0.6286, dynamic_selection 2.6117, equal_weights 2.7341, exhaustive_selection 0.3575, forward_selection 0.5452, learned_weights 1.8083, stacking 2.0787, threshold 2.7016, top_k 0.5625 | 17739776 | – |
| 7 | – | – | 15.8265 | – | backward_elimination 0.7768, best_party 0.2844, cost_aware 0.4458, diversity_selection 0.4055, dynamic_selection 2.3265, equal_weights 2.3175, exhaustive_selection 0.5729, forward_selection 0.2597, learned_weights 2.6810, stacking 2.4235, threshold 2.3422, top_k 0.3414 | 34910208 | – |
| 8 | – | – | 21.7342 | – | backward_elimination 0.8361, best_party 0.4416, cost_aware 0.4948, diversity_selection 0.3232, dynamic_selection 2.0009, equal_weights 2.6660, exhaustive_selection 0.6976, forward_selection 0.6396, learned_weights 1.8311, stacking 2.3982, threshold 1.6549, top_k 0.4629 | 30076928 | – |
| 9 | – | – | 0.0929 | 0.4710 | – | 7372800 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
