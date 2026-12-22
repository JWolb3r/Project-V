# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48098 | 0.91929 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48098 | 0.91929 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48098 | 0.91929 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48098 | 0.91929 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48098 | 0.91929 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48098 | 0.91929 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51718 | 0.91900 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48098 | 0.91929 |
| 2 | home-credit-default-risk | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47974 | 0.91917 |
| 4 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 5 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48155 | 0.91921 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48155 | 0.91921 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48155 | 0.91921 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48155 | 0.91921 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48155 | 0.91921 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48155 | 0.91921 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52058 | 0.91924 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 6 | home-credit-default-risk | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48155 | 0.91921 |
| 7 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 8 | home-credit-default-risk | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48058 | 0.91929 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48493 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48493 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48493 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48493 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48493 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48493 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47999 | 0.91932 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52255 | 0.91852 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48493 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.01607 | -0.00010 |
| 1 | best_party | 7 | paired | -0.01607 | -0.00010 |
| 1 | cost_aware | 7 | paired | -0.01607 | -0.00010 |
| 1 | diversity_selection | 7 | paired | -0.01607 | -0.00010 |
| 1 | dynamic_selection | 7 | paired | -0.01808 | -0.00011 |
| 1 | equal_weights | 7 | paired | -0.01808 | -0.00011 |
| 1 | exhaustive_selection | 7 | paired | -0.01607 | -0.00010 |
| 1 | forward_selection | 7 | paired | -0.01607 | -0.00010 |
| 1 | learned_weights | 7 | paired | -0.01808 | -0.00011 |
| 1 | stacking | 7 | paired | +0.02014 | -0.00039 |
| 1 | threshold | 7 | paired | -0.01808 | -0.00011 |
| 1 | top_k | 7 | paired | -0.01607 | -0.00010 |
| 2 | – | 5 | paired | -0.01743 | -0.00033 |
| 3 | – | 7 | paired | -0.01730 | -0.00021 |
| 6 | backward_elimination | 4 | paired | -0.01379 | -0.00054 |
| 6 | best_party | 4 | paired | -0.01379 | -0.00054 |
| 6 | cost_aware | 4 | paired | -0.01379 | -0.00054 |
| 6 | diversity_selection | 4 | paired | -0.01379 | -0.00054 |
| 6 | dynamic_selection | 4 | paired | -0.01637 | -0.00047 |
| 6 | equal_weights | 4 | paired | -0.01616 | -0.00046 |
| 6 | exhaustive_selection | 4 | paired | -0.01379 | -0.00054 |
| 6 | forward_selection | 4 | paired | -0.01379 | -0.00054 |
| 6 | learned_weights | 4 | paired | -0.01616 | -0.00046 |
| 6 | stacking | 4 | paired | +0.02525 | -0.00050 |
| 6 | threshold | 4 | paired | -0.01616 | -0.00046 |
| 6 | top_k | 4 | paired | -0.01379 | -0.00054 |
| 8 | – | 4 | paired | -0.01476 | -0.00046 |
| 9 | backward_elimination | 5 | paired | -0.01147 | -0.00033 |
| 9 | best_party | 5 | paired | -0.01147 | -0.00033 |
| 9 | cost_aware | 5 | paired | -0.01147 | -0.00033 |
| 9 | diversity_selection | 5 | paired | -0.01147 | -0.00033 |
| 9 | dynamic_selection | 5 | paired | -0.01743 | -0.00033 |
| 9 | equal_weights | 5 | paired | -0.01743 | -0.00033 |
| 9 | exhaustive_selection | 5 | paired | -0.01147 | -0.00033 |
| 9 | forward_selection | 5 | paired | -0.01147 | -0.00033 |
| 9 | learned_weights | 5 | paired | -0.01641 | -0.00028 |
| 9 | stacking | 5 | paired | +0.02615 | -0.00107 |
| 9 | threshold | 5 | paired | -0.01743 | -0.00033 |
| 9 | top_k | 5 | paired | -0.01147 | -0.00033 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01378 | -0.00032 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01378 | -0.00032 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01722 | -0.00030 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01378 | -0.00032 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01378 | -0.00032 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01378 | -0.00032 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01378 | -0.00032 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01378 | -0.00032 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01722 | -0.00030 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02385 | -0.00066 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01650 | -0.00033 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01688 | -0.00028 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.8783 | – | backward_elimination 0.2106, best_party 0.1887, cost_aware 0.2456, diversity_selection 0.2044, dynamic_selection 0.4226, equal_weights 0.3813, exhaustive_selection 0.1813, forward_selection 0.1825, learned_weights 0.3747, stacking 0.3747, threshold 0.4008, top_k 0.1730 | – | – |
| 2 | – | – | 0.0209 | 0.2862 | – | – | – |
| 3 | – | – | 0.0285 | 0.4681 | – | – | – |
| 4 | – | – | 8.9823 | 0.3868 | – | – | – |
| 5 | – | – | 9.1074 | 0.5012 | – | – | – |
| 6 | – | – | 8.6735 | – | backward_elimination 0.1883, best_party 0.1765, cost_aware 0.1759, diversity_selection 0.1724, dynamic_selection 0.3886, equal_weights 0.3919, exhaustive_selection 0.1902, forward_selection 0.1783, learned_weights 0.4221, stacking 0.3854, threshold 0.4077, top_k 0.1736 | – | – |
| 7 | – | – | 9.7462 | 0.3601 | – | – | – |
| 8 | – | – | 0.0243 | 0.3461 | – | – | – |
| 9 | – | – | 7.4108 | – | backward_elimination 0.1770, best_party 0.1719, cost_aware 0.1695, diversity_selection 0.1706, dynamic_selection 0.4022, equal_weights 0.3855, exhaustive_selection 0.2123, forward_selection 0.1851, learned_weights 0.3751, stacking 0.3936, threshold 0.3795, top_k 0.1699 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
