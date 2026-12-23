# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82482 | 0.99926 |
| 2 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87486 | 0.99944 |
| 3 | credit-card-fraud | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87486 | 0.99944 |
| 3 | credit-card-fraud | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87486 | 0.99944 |
| 3 | credit-card-fraud | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87486 | 0.99944 |
| 3 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87486 | 0.99944 |
| 3 | credit-card-fraud | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87486 | 0.99944 |
| 3 | credit-card-fraud | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87486 | 0.99944 |
| 3 | credit-card-fraud | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87486 | 0.99944 |
| 4 | credit-card-fraud | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88877 | 0.99951 |
| 5 | credit-card-fraud | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 5 | credit-card-fraud | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 5 | credit-card-fraud | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 5 | credit-card-fraud | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 5 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 5 | credit-card-fraud | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 5 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 5 | credit-card-fraud | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 5 | credit-card-fraud | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99956 |
| 5 | credit-card-fraud | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88004 | 0.99949 |
| 5 | credit-card-fraud | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 5 | credit-card-fraud | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 6 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 8 | credit-card-fraud | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87486 | 0.99944 |
| 9 | credit-card-fraud | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 9 | credit-card-fraud | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88877 | 0.99951 |
| 9 | credit-card-fraud | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88877 | 0.99951 |
| 9 | credit-card-fraud | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 9 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 9 | credit-card-fraud | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 9 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 9 | credit-card-fraud | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 9 | credit-card-fraud | knn | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88877 | 0.99951 |
| 9 | credit-card-fraud | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 9 | credit-card-fraud | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 9 | credit-card-fraud | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.07351 | -0.00028 |
| 3 | backward_elimination | 7 | paired | -0.02346 | -0.00011 |
| 3 | best_party | 7 | paired | -0.02346 | -0.00011 |
| 3 | cost_aware | 7 | paired | -0.02346 | -0.00011 |
| 3 | diversity_selection | 7 | paired | -0.02346 | -0.00011 |
| 3 | dynamic_selection | 7 | paired | -0.05065 | -0.00016 |
| 3 | equal_weights | 7 | paired | -0.05065 | -0.00016 |
| 3 | exhaustive_selection | 7 | paired | -0.02346 | -0.00011 |
| 3 | forward_selection | 7 | paired | -0.02346 | -0.00011 |
| 3 | learned_weights | 7 | paired | -0.02346 | -0.00011 |
| 3 | stacking | 7 | paired | -0.02346 | -0.00007 |
| 3 | threshold | 7 | paired | -0.05065 | -0.00016 |
| 3 | top_k | 7 | paired | -0.02346 | -0.00011 |
| 4 | – | 2 | paired | -0.00956 | -0.00004 |
| 5 | backward_elimination | 6 | paired | -0.02051 | -0.00009 |
| 5 | best_party | 6 | paired | -0.02051 | -0.00009 |
| 5 | cost_aware | 6 | paired | -0.02051 | -0.00009 |
| 5 | diversity_selection | 6 | paired | -0.02051 | -0.00009 |
| 5 | dynamic_selection | 6 | paired | -0.02871 | -0.00009 |
| 5 | equal_weights | 6 | paired | -0.02871 | -0.00009 |
| 5 | exhaustive_selection | 6 | paired | -0.02051 | -0.00009 |
| 5 | forward_selection | 6 | paired | -0.02051 | -0.00009 |
| 5 | learned_weights | 6 | paired | +0.00157 | +0.00002 |
| 5 | stacking | 6 | paired | -0.01829 | -0.00005 |
| 5 | threshold | 6 | paired | -0.02871 | -0.00009 |
| 5 | top_k | 6 | paired | -0.02051 | -0.00009 |
| 8 | – | 7 | paired | -0.02346 | -0.00011 |
| 9 | backward_elimination | 2 | paired | -0.00328 | +0.00000 |
| 9 | best_party | 2 | paired | -0.00956 | -0.00004 |
| 9 | cost_aware | 2 | paired | -0.00956 | -0.00004 |
| 9 | diversity_selection | 2 | paired | -0.00328 | +0.00000 |
| 9 | dynamic_selection | 2 | paired | -0.00328 | +0.00000 |
| 9 | equal_weights | 2 | paired | -0.00328 | +0.00000 |
| 9 | exhaustive_selection | 2 | paired | -0.00328 | +0.00000 |
| 9 | forward_selection | 2 | paired | -0.00328 | +0.00000 |
| 9 | learned_weights | 2 | paired | -0.00956 | -0.00004 |
| 9 | stacking | 2 | paired | -0.03406 | -0.00011 |
| 9 | threshold | 2 | paired | -0.00328 | +0.00000 |
| 9 | top_k | 2 | paired | -0.00328 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02755 | -0.00008 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02755 | -0.00008 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01784 | -0.00008 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01575 | -0.00006 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01575 | -0.00006 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01048 | -0.00004 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01575 | -0.00006 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02755 | -0.00008 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01575 | -0.00006 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02527 | -0.00008 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03551 | -0.00014 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01575 | -0.00006 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01784 | -0.00008 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6598 | 255.2098 | – | 8040448 | – |
| 2 | – | – | 0.5978 | 46.8808 | – | – | – |
| 3 | – | – | 5.5411 | – | backward_elimination 115.6920, best_party 117.1947, cost_aware 157.5662, diversity_selection 159.8180, dynamic_selection 417.2315, equal_weights 419.2227, exhaustive_selection 155.9353, forward_selection 153.1253, learned_weights 414.6141, stacking 410.4961, threshold 415.2553, top_k 165.6072 | 9691136 | – |
| 4 | – | – | 0.4613 | 217.5783 | – | 9654272 | – |
| 5 | – | – | 5.2081 | – | backward_elimination 101.0470, best_party 103.5497, cost_aware 104.5718, diversity_selection 104.2846, dynamic_selection 319.4489, equal_weights 421.8740, exhaustive_selection 107.1511, forward_selection 101.9004, learned_weights 417.6865, stacking 389.3125, threshold 403.3019, top_k 98.2241 | 9265152 | – |
| 6 | – | – | 0.7128 | 45.6049 | – | – | – |
| 7 | – | – | 0.5927 | 47.3897 | – | – | – |
| 8 | – | – | 0.5855 | 138.3792 | – | 9437184 | – |
| 9 | – | – | 6.1711 | – | backward_elimination 434.3180, best_party 266.7618, cost_aware 267.6433, diversity_selection 440.5323, dynamic_selection 450.2100, equal_weights 490.4912, exhaustive_selection 523.3647, forward_selection 504.4354, learned_weights 511.8210, stacking 448.1077, threshold 424.0833, top_k 435.9061 | 9953280 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
