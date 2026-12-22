# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 3 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48453 | 0.91926 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48453 | 0.91926 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48453 | 0.91926 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48453 | 0.91926 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48453 | 0.91926 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48453 | 0.91926 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47937 | 0.91926 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51992 | 0.91835 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48453 | 0.91926 |
| 5 | home-credit-default-risk | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48155 | 0.91922 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48235 | 0.91924 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48235 | 0.91924 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48235 | 0.91924 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48235 | 0.91924 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48235 | 0.91924 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48235 | 0.91924 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51958 | 0.91903 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48235 | 0.91924 |
| 7 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 8 | home-credit-default-risk | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47955 | 0.91921 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48155 | 0.91922 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48155 | 0.91922 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48155 | 0.91922 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48155 | 0.91922 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48155 | 0.91922 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48155 | 0.91922 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47938 | 0.91930 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51961 | 0.91906 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48155 | 0.91922 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.01743 | -0.00033 |
| 4 | backward_elimination | 3 | paired | -0.01187 | -0.00034 |
| 4 | best_party | 3 | paired | -0.01187 | -0.00034 |
| 4 | cost_aware | 3 | paired | -0.01187 | -0.00034 |
| 4 | diversity_selection | 3 | paired | -0.01187 | -0.00034 |
| 4 | dynamic_selection | 3 | paired | -0.01743 | -0.00033 |
| 4 | equal_weights | 3 | paired | -0.01743 | -0.00033 |
| 4 | exhaustive_selection | 3 | paired | -0.01187 | -0.00034 |
| 4 | forward_selection | 3 | paired | -0.01187 | -0.00034 |
| 4 | learned_weights | 3 | paired | -0.01703 | -0.00034 |
| 4 | stacking | 3 | paired | +0.02352 | -0.00125 |
| 4 | threshold | 3 | paired | -0.01743 | -0.00033 |
| 4 | top_k | 3 | paired | -0.01187 | -0.00034 |
| 5 | – | 2 | paired | -0.01378 | -0.00052 |
| 6 | backward_elimination | 7 | paired | -0.01469 | -0.00015 |
| 6 | best_party | 7 | paired | -0.01469 | -0.00015 |
| 6 | cost_aware | 7 | paired | -0.01469 | -0.00015 |
| 6 | diversity_selection | 7 | paired | -0.01469 | -0.00015 |
| 6 | dynamic_selection | 7 | paired | -0.01808 | -0.00011 |
| 6 | equal_weights | 7 | paired | -0.01808 | -0.00011 |
| 6 | exhaustive_selection | 7 | paired | -0.01469 | -0.00015 |
| 6 | forward_selection | 7 | paired | -0.01469 | -0.00015 |
| 6 | learned_weights | 7 | paired | -0.01808 | -0.00011 |
| 6 | stacking | 7 | paired | +0.02254 | -0.00036 |
| 6 | threshold | 7 | paired | -0.01808 | -0.00011 |
| 6 | top_k | 7 | paired | -0.01469 | -0.00015 |
| 8 | – | 7 | paired | -0.01749 | -0.00018 |
| 9 | backward_elimination | 2 | paired | -0.01378 | -0.00052 |
| 9 | best_party | 2 | paired | -0.01378 | -0.00052 |
| 9 | cost_aware | 2 | paired | -0.01378 | -0.00052 |
| 9 | diversity_selection | 2 | paired | -0.01378 | -0.00052 |
| 9 | dynamic_selection | 2 | paired | -0.01637 | -0.00047 |
| 9 | equal_weights | 2 | paired | -0.01637 | -0.00047 |
| 9 | exhaustive_selection | 2 | paired | -0.01378 | -0.00052 |
| 9 | forward_selection | 2 | paired | -0.01378 | -0.00052 |
| 9 | learned_weights | 2 | paired | -0.01596 | -0.00044 |
| 9 | stacking | 2 | paired | +0.02427 | -0.00068 |
| 9 | threshold | 2 | paired | -0.01637 | -0.00047 |
| 9 | top_k | 2 | paired | -0.01378 | -0.00052 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02344 | -0.00076 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01345 | -0.00034 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01345 | -0.00034 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01623 | -0.00034 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01345 | -0.00034 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01345 | -0.00034 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01345 | -0.00034 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01345 | -0.00034 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01702 | -0.00030 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01345 | -0.00034 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0229 | 0.2847 | – | – | – |
| 2 | – | – | 8.3797 | 0.3589 | – | – | – |
| 3 | – | – | 8.4162 | 0.3598 | – | – | – |
| 4 | – | – | 6.3460 | – | backward_elimination 0.1575, best_party 0.1541, cost_aware 0.1535, diversity_selection 0.1642, dynamic_selection 0.5163, equal_weights 0.5759, exhaustive_selection 0.1701, forward_selection 0.1705, learned_weights 0.5428, stacking 0.4861, threshold 0.4806, top_k 0.1574 | – | – |
| 5 | – | – | 0.0229 | 0.2443 | – | – | – |
| 6 | – | – | 7.0892 | – | backward_elimination 0.1628, best_party 0.1597, cost_aware 0.1894, diversity_selection 0.1724, dynamic_selection 0.5320, equal_weights 0.4511, exhaustive_selection 0.1427, forward_selection 0.1440, learned_weights 0.4544, stacking 0.5546, threshold 0.5026, top_k 0.1534 | – | – |
| 7 | – | – | 8.6109 | 0.3541 | – | – | – |
| 8 | – | – | 0.0228 | 0.2708 | – | – | – |
| 9 | – | – | 7.0720 | – | backward_elimination 0.1695, best_party 0.1676, cost_aware 0.1829, diversity_selection 0.1738, dynamic_selection 0.5282, equal_weights 0.5527, exhaustive_selection 0.1639, forward_selection 0.1588, learned_weights 0.6096, stacking 0.5424, threshold 0.5205, top_k 0.1890 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
