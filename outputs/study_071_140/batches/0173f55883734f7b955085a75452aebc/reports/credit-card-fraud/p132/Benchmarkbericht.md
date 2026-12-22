# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84694 | 0.99935 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84694 | 0.99935 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84694 | 0.99935 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84694 | 0.99935 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80256 | 0.99925 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84467 | 0.99937 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84694 | 0.99935 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84694 | 0.99935 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86051 | 0.99940 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83317 | 0.99933 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84467 | 0.99937 |
| 3 | credit-card-fraud | xgboost | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84694 | 0.99935 |
| 4 | credit-card-fraud | xgboost | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86786 | 0.99942 |
| 5 | credit-card-fraud | xgboost | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72524 | 0.99902 |
| 6 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86871 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86786 | 0.99942 |
| 7 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86871 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86871 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81175 | 0.99928 |
| 7 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87487 | 0.99947 |
| 7 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86871 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86871 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 7 | credit-card-fraud | xgboost | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 7 | credit-card-fraud | xgboost | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86871 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86871 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84694 | 0.99935 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88268 | 0.99947 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88268 | 0.99947 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88697 | 0.99951 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88387 | 0.99949 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88268 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | -0.02214 | -0.00005 |
| 3 | best_party | 2 | paired | -0.02214 | -0.00005 |
| 3 | cost_aware | 2 | paired | -0.02214 | -0.00005 |
| 3 | diversity_selection | 2 | paired | -0.02214 | -0.00005 |
| 3 | dynamic_selection | 2 | paired | -0.06652 | -0.00016 |
| 3 | equal_weights | 2 | paired | -0.02441 | -0.00004 |
| 3 | exhaustive_selection | 2 | paired | -0.02214 | -0.00005 |
| 3 | forward_selection | 2 | paired | -0.02214 | -0.00005 |
| 3 | learned_weights | 2 | paired | -0.00858 | +0.00000 |
| 3 | stacking | 2 | paired | -0.03591 | -0.00007 |
| 3 | threshold | 2 | paired | -0.02441 | -0.00004 |
| 3 | top_k | 2 | paired | -0.02214 | -0.00005 |
| 4 | – | 1 | paired | -0.00123 | +0.00002 |
| 5 | – | 6 | paired | -0.14384 | -0.00039 |
| 7 | backward_elimination | 1 | paired | -0.00037 | +0.00004 |
| 7 | best_party | 1 | paired | -0.00123 | +0.00002 |
| 7 | cost_aware | 1 | paired | -0.00037 | +0.00004 |
| 7 | diversity_selection | 1 | paired | -0.00037 | +0.00004 |
| 7 | dynamic_selection | 1 | paired | -0.05733 | -0.00012 |
| 7 | equal_weights | 1 | paired | +0.00579 | +0.00007 |
| 7 | exhaustive_selection | 1 | paired | -0.00037 | +0.00004 |
| 7 | forward_selection | 1 | paired | -0.00037 | +0.00004 |
| 7 | learned_weights | 1 | paired | +0.01096 | +0.00009 |
| 7 | stacking | 1 | paired | +0.01096 | +0.00009 |
| 7 | threshold | 1 | paired | -0.00037 | +0.00004 |
| 7 | top_k | 1 | paired | -0.00037 | +0.00004 |
| 8 | – | 2 | paired | -0.02214 | -0.00005 |
| 9 | backward_elimination | 6 | paired | +0.00053 | +0.00005 |
| 9 | best_party | 6 | paired | +0.01360 | +0.00007 |
| 9 | cost_aware | 6 | paired | +0.01360 | +0.00007 |
| 9 | diversity_selection | 6 | paired | +0.00053 | +0.00005 |
| 9 | dynamic_selection | 6 | paired | -0.02713 | -0.00004 |
| 9 | equal_weights | 6 | paired | -0.01025 | +0.00002 |
| 9 | exhaustive_selection | 6 | paired | +0.00053 | +0.00005 |
| 9 | forward_selection | 6 | paired | +0.00053 | +0.00005 |
| 9 | learned_weights | 6 | paired | +0.01789 | +0.00011 |
| 9 | stacking | 6 | paired | -0.01025 | +0.00002 |
| 9 | threshold | 6 | paired | +0.01479 | +0.00009 |
| 9 | top_k | 6 | paired | +0.01360 | +0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05573 | -0.00014 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00297 | +0.00002 |
| xgboost | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01174 | +0.00001 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05033 | -0.00011 |
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00733 | +0.00001 |
| xgboost | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00297 | +0.00002 |
| xgboost | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00733 | +0.00001 |
| xgboost | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00325 | +0.00001 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00963 | +0.00002 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00733 | +0.00001 |
| xgboost | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00333 | +0.00003 |
| xgboost | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00676 | +0.00006 |
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00733 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.0088 | 0.1638 | – | – | – |
| 2 | – | – | 2.3730 | 0.1653 | – | – | – |
| 3 | – | – | 2.3248 | – | backward_elimination 0.0833, best_party 0.0782, cost_aware 0.0789, diversity_selection 0.0836, dynamic_selection 0.2587, equal_weights 0.2487, exhaustive_selection 0.0834, forward_selection 0.0842, learned_weights 0.2423, stacking 0.2311, threshold 0.2426, top_k 0.0828 | – | – |
| 4 | – | – | 0.0131 | 0.1317 | – | – | – |
| 5 | – | – | 0.0118 | 0.1301 | – | – | – |
| 6 | – | – | 1.9330 | 0.1477 | – | – | – |
| 7 | – | – | 2.6321 | – | backward_elimination 0.1645, best_party 0.0811, cost_aware 0.1575, diversity_selection 0.1570, dynamic_selection 0.2437, equal_weights 0.2355, exhaustive_selection 0.1546, forward_selection 0.1547, learned_weights 0.2328, stacking 0.2348, threshold 0.1560, top_k 0.1602 | – | – |
| 8 | – | – | 0.0134 | 0.1290 | – | – | – |
| 9 | – | – | 2.4892 | – | backward_elimination 0.1789, best_party 0.1121, cost_aware 0.1018, diversity_selection 0.2214, dynamic_selection 0.2947, equal_weights 0.3555, exhaustive_selection 0.2035, forward_selection 0.1727, learned_weights 0.2386, stacking 0.2515, threshold 0.2024, top_k 0.0846 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
