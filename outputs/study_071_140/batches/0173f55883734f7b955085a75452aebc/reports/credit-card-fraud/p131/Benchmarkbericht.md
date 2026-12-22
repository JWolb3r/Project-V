# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86786 | 0.99942 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86871 | 0.99944 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86786 | 0.99942 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86871 | 0.99944 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86871 | 0.99944 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.81175 | 0.99928 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87487 | 0.99947 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86871 | 0.99944 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86871 | 0.99944 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86871 | 0.99944 |
| 2 | credit-card-fraud | xgboost | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86871 | 0.99944 |
| 3 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84694 | 0.99935 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84694 | 0.99935 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84694 | 0.99935 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84694 | 0.99935 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.80256 | 0.99925 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84467 | 0.99937 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84694 | 0.99935 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84694 | 0.99935 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86051 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83317 | 0.99933 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84467 | 0.99937 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84694 | 0.99935 |
| 6 | credit-card-fraud | xgboost | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72524 | 0.99902 |
| 7 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84694 | 0.99935 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88268 | 0.99947 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88268 | 0.99947 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88697 | 0.99951 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88387 | 0.99949 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88268 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.00123 | +0.00002 |
| 2 | backward_elimination | 3 | paired | -0.00037 | +0.00004 |
| 2 | best_party | 3 | paired | -0.00123 | +0.00002 |
| 2 | cost_aware | 3 | paired | -0.00037 | +0.00004 |
| 2 | diversity_selection | 3 | paired | -0.00037 | +0.00004 |
| 2 | dynamic_selection | 3 | paired | -0.05733 | -0.00012 |
| 2 | equal_weights | 3 | paired | +0.00579 | +0.00007 |
| 2 | exhaustive_selection | 3 | paired | -0.00037 | +0.00004 |
| 2 | forward_selection | 3 | paired | -0.00037 | +0.00004 |
| 2 | learned_weights | 3 | paired | +0.01096 | +0.00009 |
| 2 | stacking | 3 | paired | +0.01096 | +0.00009 |
| 2 | threshold | 3 | paired | -0.00037 | +0.00004 |
| 2 | top_k | 3 | paired | -0.00037 | +0.00004 |
| 5 | backward_elimination | 4 | paired | -0.02214 | -0.00005 |
| 5 | best_party | 4 | paired | -0.02214 | -0.00005 |
| 5 | cost_aware | 4 | paired | -0.02214 | -0.00005 |
| 5 | diversity_selection | 4 | paired | -0.02214 | -0.00005 |
| 5 | dynamic_selection | 4 | paired | -0.06652 | -0.00016 |
| 5 | equal_weights | 4 | paired | -0.02441 | -0.00004 |
| 5 | exhaustive_selection | 4 | paired | -0.02214 | -0.00005 |
| 5 | forward_selection | 4 | paired | -0.02214 | -0.00005 |
| 5 | learned_weights | 4 | paired | -0.00858 | +0.00000 |
| 5 | stacking | 4 | paired | -0.03591 | -0.00007 |
| 5 | threshold | 4 | paired | -0.02441 | -0.00004 |
| 5 | top_k | 4 | paired | -0.02214 | -0.00005 |
| 6 | – | 7 | paired | -0.14384 | -0.00039 |
| 8 | – | 4 | paired | -0.02214 | -0.00005 |
| 9 | backward_elimination | 7 | paired | +0.00053 | +0.00005 |
| 9 | best_party | 7 | paired | +0.01360 | +0.00007 |
| 9 | cost_aware | 7 | paired | +0.01360 | +0.00007 |
| 9 | diversity_selection | 7 | paired | +0.00053 | +0.00005 |
| 9 | dynamic_selection | 7 | paired | -0.02713 | -0.00004 |
| 9 | equal_weights | 7 | paired | -0.01025 | +0.00002 |
| 9 | exhaustive_selection | 7 | paired | +0.00053 | +0.00005 |
| 9 | forward_selection | 7 | paired | +0.00053 | +0.00005 |
| 9 | learned_weights | 7 | paired | +0.01789 | +0.00011 |
| 9 | stacking | 7 | paired | -0.01025 | +0.00002 |
| 9 | threshold | 7 | paired | +0.01479 | +0.00009 |
| 9 | top_k | 7 | paired | +0.01360 | +0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00733 | +0.00001 |
| xgboost | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00297 | +0.00002 |
| xgboost | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00333 | +0.00003 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00963 | +0.00002 |
| xgboost | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00733 | +0.00001 |
| xgboost | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05573 | -0.00014 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00297 | +0.00002 |
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00733 | +0.00001 |
| xgboost | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01174 | +0.00001 |
| xgboost | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00676 | +0.00006 |
| xgboost | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00325 | +0.00001 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05033 | -0.00011 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00733 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0149 | 0.1317 | – | – | – |
| 2 | – | – | 2.8582 | – | backward_elimination 0.1591, best_party 0.0814, cost_aware 0.1622, diversity_selection 0.1530, dynamic_selection 0.2533, equal_weights 0.2385, exhaustive_selection 0.1538, forward_selection 0.1643, learned_weights 0.2613, stacking 0.2451, threshold 0.1673, top_k 0.1671 | – | – |
| 3 | – | – | 2.0770 | 0.1617 | – | – | – |
| 4 | – | – | 2.5450 | 0.1745 | – | – | – |
| 5 | – | – | 2.4030 | – | backward_elimination 0.0843, best_party 0.0836, cost_aware 0.0855, diversity_selection 0.0795, dynamic_selection 0.2587, equal_weights 0.2458, exhaustive_selection 0.0833, forward_selection 0.0799, learned_weights 0.2376, stacking 0.2378, threshold 0.2494, top_k 0.0788 | – | – |
| 6 | – | – | 0.0139 | 0.1342 | – | – | – |
| 7 | – | – | 1.8597 | 0.1392 | – | – | – |
| 8 | – | – | 0.0146 | 0.1259 | – | – | – |
| 9 | – | – | 2.4545 | – | backward_elimination 0.1619, best_party 0.0767, cost_aware 0.1071, diversity_selection 0.1960, dynamic_selection 0.3033, equal_weights 0.3200, exhaustive_selection 0.2019, forward_selection 0.1685, learned_weights 0.2574, stacking 0.3158, threshold 0.1681, top_k 0.0802 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
