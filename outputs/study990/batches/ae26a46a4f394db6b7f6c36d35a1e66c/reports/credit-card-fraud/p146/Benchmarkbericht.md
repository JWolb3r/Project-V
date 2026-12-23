# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82213 | 0.99905 |
| 2 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 3 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 4 | credit-card-fraud | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 4 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 4 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 4 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78552 | 0.99921 |
| 4 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82415 | 0.99932 |
| 4 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 4 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 4 | credit-card-fraud | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 4 | credit-card-fraud | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 5 | credit-card-fraud | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61465 | 0.99882 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84150 | 0.99933 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86419 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86419 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86419 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68453 | 0.99898 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81175 | 0.99928 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84150 | 0.99933 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86419 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86275 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84150 | 0.99933 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84150 | 0.99933 |
| 7 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86653 | 0.99944 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86653 | 0.99944 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.74978 | 0.99912 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.77164 | 0.99917 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87487 | 0.99947 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86120 | 0.99942 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.04695 | -0.00035 |
| 4 | backward_elimination | 3 | paired | +0.00053 | +0.00005 |
| 4 | best_party | 3 | paired | -0.02141 | -0.00002 |
| 4 | cost_aware | 3 | paired | +0.00053 | +0.00005 |
| 4 | diversity_selection | 3 | paired | +0.00053 | +0.00005 |
| 4 | dynamic_selection | 3 | paired | -0.08356 | -0.00019 |
| 4 | equal_weights | 3 | paired | -0.04493 | -0.00009 |
| 4 | exhaustive_selection | 3 | paired | +0.00053 | +0.00005 |
| 4 | forward_selection | 3 | paired | +0.00053 | +0.00005 |
| 4 | learned_weights | 3 | paired | -0.01578 | +0.00000 |
| 4 | stacking | 3 | paired | -0.00482 | +0.00004 |
| 4 | threshold | 3 | paired | -0.02141 | -0.00002 |
| 4 | top_k | 3 | paired | +0.00053 | +0.00005 |
| 5 | – | 3 | paired | -0.25443 | -0.00058 |
| 6 | backward_elimination | 2 | paired | -0.02758 | -0.00007 |
| 6 | best_party | 2 | paired | -0.00489 | -0.00002 |
| 6 | cost_aware | 2 | paired | -0.00489 | -0.00002 |
| 6 | diversity_selection | 2 | paired | -0.00489 | -0.00002 |
| 6 | dynamic_selection | 2 | paired | -0.18455 | -0.00042 |
| 6 | equal_weights | 2 | paired | -0.05733 | -0.00012 |
| 6 | exhaustive_selection | 2 | paired | -0.02758 | -0.00007 |
| 6 | forward_selection | 2 | paired | -0.00489 | -0.00002 |
| 6 | learned_weights | 2 | paired | -0.00633 | +0.00000 |
| 6 | stacking | 2 | paired | -0.00788 | +0.00002 |
| 6 | threshold | 2 | paired | -0.02758 | -0.00007 |
| 6 | top_k | 2 | paired | -0.02758 | -0.00007 |
| 8 | – | 7 | paired | -0.00256 | +0.00004 |
| 9 | backward_elimination | 7 | paired | -0.00788 | +0.00002 |
| 9 | best_party | 7 | paired | -0.00256 | +0.00004 |
| 9 | cost_aware | 7 | paired | -0.00788 | +0.00002 |
| 9 | diversity_selection | 7 | paired | -0.00788 | +0.00002 |
| 9 | dynamic_selection | 7 | paired | -0.11930 | -0.00028 |
| 9 | equal_weights | 7 | paired | -0.09744 | -0.00023 |
| 9 | exhaustive_selection | 7 | paired | -0.00788 | +0.00002 |
| 9 | forward_selection | 7 | paired | -0.00788 | +0.00002 |
| 9 | learned_weights | 7 | paired | +0.00579 | +0.00007 |
| 9 | stacking | 7 | paired | -0.01025 | +0.00002 |
| 9 | threshold | 7 | paired | -0.00788 | +0.00002 |
| 9 | top_k | 7 | paired | -0.00788 | +0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12914 | -0.00030 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06657 | -0.00015 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00962 | +0.00000 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10131 | -0.00030 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01896 | -0.00002 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00765 | +0.00002 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01164 | +0.00000 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01164 | +0.00000 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00408 | +0.00002 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01164 | +0.00000 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00408 | +0.00002 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00544 | +0.00002 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00408 | +0.00002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0419 | 0.3034 | – | 7127040 | – |
| 2 | – | – | 5.1047 | 0.2533 | – | – | – |
| 3 | – | – | 3.8795 | 0.3231 | – | – | – |
| 4 | – | – | 6.8637 | – | backward_elimination 0.3656, best_party 0.1473, cost_aware 0.3742, diversity_selection 0.3226, dynamic_selection 0.7428, equal_weights 0.7220, exhaustive_selection 0.3001, forward_selection 0.3009, learned_weights 0.7526, stacking 0.6463, threshold 0.5282, top_k 0.2801 | 8101888 | – |
| 5 | – | – | 0.0373 | 0.2783 | – | 5623808 | – |
| 6 | – | – | 6.4496 | – | backward_elimination 0.3923, best_party 0.1540, cost_aware 0.1621, diversity_selection 0.1400, dynamic_selection 0.5804, equal_weights 0.6913, exhaustive_selection 0.4423, forward_selection 0.1599, learned_weights 0.7803, stacking 0.6788, threshold 0.4305, top_k 0.3906 | 12410880 | – |
| 7 | – | – | 3.8410 | 0.3568 | – | – | – |
| 8 | – | – | 0.0414 | 0.2908 | – | 6660096 | – |
| 9 | – | – | 6.3324 | – | backward_elimination 0.2643, best_party 0.1482, cost_aware 0.2669, diversity_selection 0.2826, dynamic_selection 1.0635, equal_weights 0.5332, exhaustive_selection 0.2540, forward_selection 0.1939, learned_weights 0.5506, stacking 0.6566, threshold 0.3049, top_k 0.2843 | 10883072 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
