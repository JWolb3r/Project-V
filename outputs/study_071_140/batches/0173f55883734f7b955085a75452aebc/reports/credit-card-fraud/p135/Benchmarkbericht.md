# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85922 | 0.99937 |
| 2 | credit-card-fraud | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85140 | 0.99933 |
| 3 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86704 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85922 | 0.99937 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86704 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86704 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.79226 | 0.99923 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86704 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86704 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84410 | 0.99933 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82415 | 0.99932 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86704 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86704 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85140 | 0.99933 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85140 | 0.99933 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.80537 | 0.99926 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85522 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 7 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84694 | 0.99935 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81445 | 0.99907 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84694 | 0.99935 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84694 | 0.99935 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.78282 | 0.99919 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85818 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84694 | 0.99935 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84694 | 0.99935 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86871 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85818 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84694 | 0.99935 |
| 9 | credit-card-fraud | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81560 | 0.99926 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.00986 | -0.00004 |
| 2 | – | 3 | paired | -0.01769 | -0.00007 |
| 5 | backward_elimination | 7 | paired | -0.00204 | +0.00000 |
| 5 | best_party | 7 | paired | -0.00986 | -0.00004 |
| 5 | cost_aware | 7 | paired | -0.00204 | +0.00000 |
| 5 | diversity_selection | 7 | paired | -0.00204 | +0.00000 |
| 5 | dynamic_selection | 7 | paired | -0.07682 | -0.00018 |
| 5 | equal_weights | 7 | paired | -0.02713 | -0.00004 |
| 5 | exhaustive_selection | 7 | paired | -0.00204 | +0.00000 |
| 5 | forward_selection | 7 | paired | -0.00204 | +0.00000 |
| 5 | learned_weights | 7 | paired | -0.02499 | -0.00007 |
| 5 | stacking | 7 | paired | -0.04493 | -0.00009 |
| 5 | threshold | 7 | paired | -0.00204 | +0.00000 |
| 5 | top_k | 7 | paired | -0.00204 | +0.00000 |
| 6 | backward_elimination | 3 | paired | -0.01881 | -0.00002 |
| 6 | best_party | 3 | paired | -0.01769 | -0.00007 |
| 6 | cost_aware | 3 | paired | -0.01769 | -0.00007 |
| 6 | diversity_selection | 3 | paired | -0.01881 | -0.00002 |
| 6 | dynamic_selection | 3 | paired | -0.06371 | -0.00014 |
| 6 | equal_weights | 3 | paired | -0.01881 | -0.00002 |
| 6 | exhaustive_selection | 3 | paired | -0.01881 | -0.00002 |
| 6 | forward_selection | 3 | paired | -0.01881 | -0.00002 |
| 6 | learned_weights | 3 | paired | -0.01386 | -0.00002 |
| 6 | stacking | 3 | paired | -0.01330 | +0.00000 |
| 6 | threshold | 3 | paired | -0.01881 | -0.00002 |
| 6 | top_k | 3 | paired | -0.01881 | -0.00002 |
| 8 | backward_elimination | 4 | paired | -0.02214 | -0.00005 |
| 8 | best_party | 4 | paired | -0.05463 | -0.00033 |
| 8 | cost_aware | 4 | paired | -0.02214 | -0.00005 |
| 8 | diversity_selection | 4 | paired | -0.02214 | -0.00005 |
| 8 | dynamic_selection | 4 | paired | -0.08626 | -0.00021 |
| 8 | equal_weights | 4 | paired | -0.01090 | +0.00000 |
| 8 | exhaustive_selection | 4 | paired | -0.02214 | -0.00005 |
| 8 | forward_selection | 4 | paired | -0.02214 | -0.00005 |
| 8 | learned_weights | 4 | paired | -0.00037 | +0.00004 |
| 8 | stacking | 4 | paired | -0.01881 | -0.00002 |
| 8 | threshold | 4 | paired | -0.01090 | +0.00000 |
| 8 | top_k | 4 | paired | -0.02214 | -0.00005 |
| 9 | – | 4 | paired | -0.05348 | -0.00014 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01433 | -0.00002 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01396 | -0.00004 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01433 | -0.00002 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01895 | -0.00002 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01433 | -0.00002 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01433 | -0.00002 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01433 | -0.00002 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07560 | -0.00018 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02701 | -0.00008 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02568 | -0.00004 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02739 | -0.00015 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01058 | -0.00001 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01307 | -0.00002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0135 | 0.1371 | – | – | – |
| 2 | – | – | 0.0160 | 0.1388 | – | – | – |
| 3 | – | – | 1.9300 | 0.1514 | – | – | – |
| 4 | – | – | 1.9497 | 0.1553 | – | – | – |
| 5 | – | – | 2.4070 | – | backward_elimination 0.1730, best_party 0.0842, cost_aware 0.1636, diversity_selection 0.1494, dynamic_selection 0.2598, equal_weights 0.2738, exhaustive_selection 0.1631, forward_selection 0.1571, learned_weights 0.2495, stacking 0.2484, threshold 0.1657, top_k 0.1668 | – | – |
| 6 | – | – | 2.2668 | – | backward_elimination 0.2498, best_party 0.0833, cost_aware 0.0824, diversity_selection 0.2506, dynamic_selection 0.2435, equal_weights 0.2280, exhaustive_selection 0.2400, forward_selection 0.2377, learned_weights 0.2310, stacking 0.2463, threshold 0.2325, top_k 0.2343 | – | – |
| 7 | – | – | 1.8756 | 0.1543 | – | – | – |
| 8 | – | – | 2.2874 | – | backward_elimination 0.1582, best_party 0.0774, cost_aware 0.1566, diversity_selection 0.1627, dynamic_selection 0.2926, equal_weights 0.2682, exhaustive_selection 0.1832, forward_selection 0.2144, learned_weights 0.2752, stacking 0.2689, threshold 0.2349, top_k 0.1671 | – | – |
| 9 | – | – | 0.0135 | 0.1306 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
