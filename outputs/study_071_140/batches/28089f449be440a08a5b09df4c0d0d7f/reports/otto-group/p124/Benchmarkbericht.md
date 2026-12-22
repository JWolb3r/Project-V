# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.62423 | 0.72713 |
| 2 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 3 | otto-group | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69587 | 0.77311 |
| 3 | otto-group | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.59820 | 0.68778 |
| 3 | otto-group | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69587 | 0.77311 |
| 3 | otto-group | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69587 | 0.77311 |
| 3 | otto-group | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68867 | 0.76357 |
| 3 | otto-group | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69587 | 0.77311 |
| 3 | otto-group | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69587 | 0.77311 |
| 3 | otto-group | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69587 | 0.77311 |
| 3 | otto-group | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69554 | 0.77295 |
| 3 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.73821 | 0.78790 |
| 3 | otto-group | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69587 | 0.77311 |
| 3 | otto-group | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69587 | 0.77311 |
| 4 | otto-group | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.59820 | 0.68778 |
| 5 | otto-group | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70290 | 0.77739 |
| 5 | otto-group | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.62423 | 0.72713 |
| 5 | otto-group | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70290 | 0.77739 |
| 5 | otto-group | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70290 | 0.77739 |
| 5 | otto-group | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69721 | 0.77044 |
| 5 | otto-group | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70290 | 0.77739 |
| 5 | otto-group | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70290 | 0.77739 |
| 5 | otto-group | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70290 | 0.77739 |
| 5 | otto-group | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.64489 | 0.74418 |
| 5 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.73755 | 0.78911 |
| 5 | otto-group | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70290 | 0.77739 |
| 5 | otto-group | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70290 | 0.77739 |
| 6 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 7 | otto-group | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69271 | 0.77432 |
| 7 | otto-group | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65887 | 0.73198 |
| 7 | otto-group | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69271 | 0.77432 |
| 7 | otto-group | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69271 | 0.77432 |
| 7 | otto-group | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68687 | 0.77093 |
| 7 | otto-group | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69271 | 0.77432 |
| 7 | otto-group | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69271 | 0.77432 |
| 7 | otto-group | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69271 | 0.77432 |
| 7 | otto-group | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67853 | 0.75533 |
| 7 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.74594 | 0.80074 |
| 7 | otto-group | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65887 | 0.73198 |
| 7 | otto-group | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69271 | 0.77432 |
| 8 | otto-group | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.53198 | 0.65328 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.12176 | -0.07078 |
| 3 | backward_elimination | 6 | paired | -0.05059 | -0.02594 |
| 3 | best_party | 6 | paired | -0.14826 | -0.11126 |
| 3 | cost_aware | 6 | paired | -0.05059 | -0.02594 |
| 3 | diversity_selection | 6 | paired | -0.05059 | -0.02594 |
| 3 | dynamic_selection | 6 | paired | -0.05779 | -0.03547 |
| 3 | equal_weights | 6 | paired | -0.05059 | -0.02594 |
| 3 | exhaustive_selection | 6 | paired | -0.05059 | -0.02594 |
| 3 | forward_selection | 6 | paired | -0.05059 | -0.02594 |
| 3 | learned_weights | 6 | paired | -0.05092 | -0.02610 |
| 3 | stacking | 6 | paired | -0.00825 | -0.01115 |
| 3 | threshold | 6 | paired | -0.05059 | -0.02594 |
| 3 | top_k | 6 | paired | -0.05059 | -0.02594 |
| 4 | – | 6 | paired | -0.14826 | -0.11126 |
| 5 | backward_elimination | 2 | paired | -0.04308 | -0.02052 |
| 5 | best_party | 2 | paired | -0.12176 | -0.07078 |
| 5 | cost_aware | 2 | paired | -0.04308 | -0.02052 |
| 5 | diversity_selection | 2 | paired | -0.04308 | -0.02052 |
| 5 | dynamic_selection | 2 | paired | -0.04877 | -0.02747 |
| 5 | equal_weights | 2 | paired | -0.04308 | -0.02052 |
| 5 | exhaustive_selection | 2 | paired | -0.04308 | -0.02052 |
| 5 | forward_selection | 2 | paired | -0.04308 | -0.02052 |
| 5 | learned_weights | 2 | paired | -0.10110 | -0.05373 |
| 5 | stacking | 2 | paired | -0.00844 | -0.00881 |
| 5 | threshold | 2 | paired | -0.04308 | -0.02052 |
| 5 | top_k | 2 | paired | -0.04308 | -0.02052 |
| 7 | backward_elimination | 9 | paired | -0.05512 | -0.02594 |
| 7 | best_party | 9 | paired | -0.08895 | -0.06828 |
| 7 | cost_aware | 9 | paired | -0.05512 | -0.02594 |
| 7 | diversity_selection | 9 | paired | -0.05512 | -0.02594 |
| 7 | dynamic_selection | 9 | paired | -0.06095 | -0.02933 |
| 7 | equal_weights | 9 | paired | -0.05512 | -0.02594 |
| 7 | exhaustive_selection | 9 | paired | -0.05512 | -0.02594 |
| 7 | forward_selection | 9 | paired | -0.05512 | -0.02594 |
| 7 | learned_weights | 9 | paired | -0.06929 | -0.04493 |
| 7 | stacking | 9 | paired | -0.00189 | +0.00048 |
| 7 | threshold | 9 | paired | -0.08895 | -0.06828 |
| 7 | top_k | 9 | paired | -0.05512 | -0.02594 |
| 8 | – | 9 | paired | -0.21585 | -0.14698 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04960 | -0.02413 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16195 | -0.10967 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00619 | -0.00649 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04960 | -0.02413 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07377 | -0.04159 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11966 | -0.08344 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04960 | -0.02413 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04960 | -0.02413 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04960 | -0.02413 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04960 | -0.02413 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04960 | -0.02413 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05584 | -0.03076 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06088 | -0.03825 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0154 | 0.0972 | – | – | – |
| 2 | – | – | 5.4150 | 0.1299 | – | – | – |
| 3 | – | – | 8.1129 | – | backward_elimination 0.2782, best_party 0.1186, cost_aware 0.2439, diversity_selection 0.2084, dynamic_selection 0.2408, equal_weights 0.2064, exhaustive_selection 0.2126, forward_selection 0.2104, learned_weights 0.2079, stacking 0.1900, threshold 0.2370, top_k 0.2201 | – | – |
| 4 | – | – | 0.0178 | 0.1076 | – | – | – |
| 5 | – | – | 5.4124 | – | backward_elimination 0.2347, best_party 0.1037, cost_aware 0.2324, diversity_selection 0.2067, dynamic_selection 0.2077, equal_weights 0.2164, exhaustive_selection 0.1897, forward_selection 0.2006, learned_weights 0.2296, stacking 0.2217, threshold 0.2169, top_k 0.2274 | – | – |
| 6 | – | – | 4.1166 | 0.1192 | – | – | – |
| 7 | – | – | 5.6782 | – | backward_elimination 0.2220, best_party 0.1061, cost_aware 0.2064, diversity_selection 0.2065, dynamic_selection 0.2085, equal_weights 0.2812, exhaustive_selection 0.2311, forward_selection 0.2063, learned_weights 0.2067, stacking 0.1906, threshold 0.0956, top_k 0.1909 | – | – |
| 8 | – | – | 0.0171 | 0.1055 | – | – | – |
| 9 | – | – | 4.9629 | 0.1487 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
