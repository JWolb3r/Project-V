# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85922 | 0.99937 |
| 2 | credit-card-fraud | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81560 | 0.99926 |
| 3 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85140 | 0.99933 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85140 | 0.99933 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.80537 | 0.99926 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85522 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85140 | 0.99933 |
| 7 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86704 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85922 | 0.99937 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86704 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86704 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.79226 | 0.99923 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86704 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86704 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84410 | 0.99933 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82415 | 0.99932 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86704 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86704 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84694 | 0.99935 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81445 | 0.99907 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84694 | 0.99935 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84694 | 0.99935 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.78282 | 0.99919 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85818 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84694 | 0.99935 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84694 | 0.99935 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86871 | 0.99944 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85818 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84694 | 0.99935 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.00986 | -0.00004 |
| 2 | – | 4 | paired | -0.05348 | -0.00014 |
| 5 | backward_elimination | 3 | paired | -0.01881 | -0.00002 |
| 5 | best_party | 3 | paired | -0.01769 | -0.00007 |
| 5 | cost_aware | 3 | paired | -0.01769 | -0.00007 |
| 5 | diversity_selection | 3 | paired | -0.01881 | -0.00002 |
| 5 | dynamic_selection | 3 | paired | -0.06371 | -0.00014 |
| 5 | equal_weights | 3 | paired | -0.01881 | -0.00002 |
| 5 | exhaustive_selection | 3 | paired | -0.01881 | -0.00002 |
| 5 | forward_selection | 3 | paired | -0.01881 | -0.00002 |
| 5 | learned_weights | 3 | paired | -0.01386 | -0.00002 |
| 5 | stacking | 3 | paired | -0.01330 | +0.00000 |
| 5 | threshold | 3 | paired | -0.01881 | -0.00002 |
| 5 | top_k | 3 | paired | -0.01881 | -0.00002 |
| 6 | – | 3 | paired | -0.01769 | -0.00007 |
| 8 | backward_elimination | 7 | paired | -0.00204 | +0.00000 |
| 8 | best_party | 7 | paired | -0.00986 | -0.00004 |
| 8 | cost_aware | 7 | paired | -0.00204 | +0.00000 |
| 8 | diversity_selection | 7 | paired | -0.00204 | +0.00000 |
| 8 | dynamic_selection | 7 | paired | -0.07682 | -0.00018 |
| 8 | equal_weights | 7 | paired | -0.02713 | -0.00004 |
| 8 | exhaustive_selection | 7 | paired | -0.00204 | +0.00000 |
| 8 | forward_selection | 7 | paired | -0.00204 | +0.00000 |
| 8 | learned_weights | 7 | paired | -0.02499 | -0.00007 |
| 8 | stacking | 7 | paired | -0.04493 | -0.00009 |
| 8 | threshold | 7 | paired | -0.00204 | +0.00000 |
| 8 | top_k | 7 | paired | -0.00204 | +0.00000 |
| 9 | backward_elimination | 4 | paired | -0.02214 | -0.00005 |
| 9 | best_party | 4 | paired | -0.05463 | -0.00033 |
| 9 | cost_aware | 4 | paired | -0.02214 | -0.00005 |
| 9 | diversity_selection | 4 | paired | -0.02214 | -0.00005 |
| 9 | dynamic_selection | 4 | paired | -0.08626 | -0.00021 |
| 9 | equal_weights | 4 | paired | -0.01090 | +0.00000 |
| 9 | exhaustive_selection | 4 | paired | -0.02214 | -0.00005 |
| 9 | forward_selection | 4 | paired | -0.02214 | -0.00005 |
| 9 | learned_weights | 4 | paired | -0.00037 | +0.00004 |
| 9 | stacking | 4 | paired | -0.01881 | -0.00002 |
| 9 | threshold | 4 | paired | -0.01090 | +0.00000 |
| 9 | top_k | 4 | paired | -0.02214 | -0.00005 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02739 | -0.00015 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01058 | -0.00001 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01433 | -0.00002 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01307 | -0.00002 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02568 | -0.00004 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01433 | -0.00002 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07560 | -0.00018 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02701 | -0.00008 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01433 | -0.00002 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01396 | -0.00004 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01895 | -0.00002 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01433 | -0.00002 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01433 | -0.00002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0130 | 0.1263 | – | – | – |
| 2 | – | – | 0.0150 | 0.1432 | – | – | – |
| 3 | – | – | 1.9773 | 0.1519 | – | – | – |
| 4 | – | – | 2.0235 | 0.1488 | – | – | – |
| 5 | – | – | 2.3087 | – | backward_elimination 0.2500, best_party 0.0991, cost_aware 0.0825, diversity_selection 0.2316, dynamic_selection 0.2532, equal_weights 0.2472, exhaustive_selection 0.2473, forward_selection 0.2498, learned_weights 0.2472, stacking 0.2497, threshold 0.2454, top_k 0.2490 | – | – |
| 6 | – | – | 0.0134 | 0.1305 | – | – | – |
| 7 | – | – | 1.9313 | 0.1421 | – | – | – |
| 8 | – | – | 2.2407 | – | backward_elimination 0.1636, best_party 0.0797, cost_aware 0.1563, diversity_selection 0.1552, dynamic_selection 0.2431, equal_weights 0.2317, exhaustive_selection 0.1554, forward_selection 0.1559, learned_weights 0.2359, stacking 0.2268, threshold 0.1582, top_k 0.1682 | – | – |
| 9 | – | – | 2.3175 | – | backward_elimination 0.1953, best_party 0.0909, cost_aware 0.1851, diversity_selection 0.1848, dynamic_selection 0.2830, equal_weights 0.2593, exhaustive_selection 0.1514, forward_selection 0.1671, learned_weights 0.2865, stacking 0.2466, threshold 0.2234, top_k 0.1688 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
