# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.53198 | 0.65328 |
| 2 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 3 | otto-group | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62423 | 0.72713 |
| 4 | otto-group | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69587 | 0.77311 |
| 4 | otto-group | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.59820 | 0.68778 |
| 4 | otto-group | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69587 | 0.77311 |
| 4 | otto-group | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69587 | 0.77311 |
| 4 | otto-group | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68867 | 0.76357 |
| 4 | otto-group | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69587 | 0.77311 |
| 4 | otto-group | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69587 | 0.77311 |
| 4 | otto-group | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69587 | 0.77311 |
| 4 | otto-group | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69554 | 0.77295 |
| 4 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.73821 | 0.78790 |
| 4 | otto-group | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69587 | 0.77311 |
| 4 | otto-group | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69587 | 0.77311 |
| 5 | otto-group | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70290 | 0.77739 |
| 5 | otto-group | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62423 | 0.72713 |
| 5 | otto-group | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70290 | 0.77739 |
| 5 | otto-group | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70290 | 0.77739 |
| 5 | otto-group | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69721 | 0.77044 |
| 5 | otto-group | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70290 | 0.77739 |
| 5 | otto-group | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70290 | 0.77739 |
| 5 | otto-group | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70290 | 0.77739 |
| 5 | otto-group | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64489 | 0.74418 |
| 5 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.73755 | 0.78911 |
| 5 | otto-group | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70290 | 0.77739 |
| 5 | otto-group | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70290 | 0.77739 |
| 6 | otto-group | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69271 | 0.77432 |
| 6 | otto-group | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65887 | 0.73198 |
| 6 | otto-group | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69271 | 0.77432 |
| 6 | otto-group | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69271 | 0.77432 |
| 6 | otto-group | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68687 | 0.77093 |
| 6 | otto-group | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69271 | 0.77432 |
| 6 | otto-group | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69271 | 0.77432 |
| 6 | otto-group | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69271 | 0.77432 |
| 6 | otto-group | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67853 | 0.75533 |
| 6 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.74594 | 0.80074 |
| 6 | otto-group | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65887 | 0.73198 |
| 6 | otto-group | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69271 | 0.77432 |
| 7 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 8 | otto-group | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.59820 | 0.68778 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.21585 | -0.14698 |
| 3 | – | 2 | paired | -0.12176 | -0.07078 |
| 4 | backward_elimination | 7 | paired | -0.05059 | -0.02594 |
| 4 | best_party | 7 | paired | -0.14826 | -0.11126 |
| 4 | cost_aware | 7 | paired | -0.05059 | -0.02594 |
| 4 | diversity_selection | 7 | paired | -0.05059 | -0.02594 |
| 4 | dynamic_selection | 7 | paired | -0.05779 | -0.03547 |
| 4 | equal_weights | 7 | paired | -0.05059 | -0.02594 |
| 4 | exhaustive_selection | 7 | paired | -0.05059 | -0.02594 |
| 4 | forward_selection | 7 | paired | -0.05059 | -0.02594 |
| 4 | learned_weights | 7 | paired | -0.05092 | -0.02610 |
| 4 | stacking | 7 | paired | -0.00825 | -0.01115 |
| 4 | threshold | 7 | paired | -0.05059 | -0.02594 |
| 4 | top_k | 7 | paired | -0.05059 | -0.02594 |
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
| 6 | backward_elimination | 9 | paired | -0.05512 | -0.02594 |
| 6 | best_party | 9 | paired | -0.08895 | -0.06828 |
| 6 | cost_aware | 9 | paired | -0.05512 | -0.02594 |
| 6 | diversity_selection | 9 | paired | -0.05512 | -0.02594 |
| 6 | dynamic_selection | 9 | paired | -0.06095 | -0.02933 |
| 6 | equal_weights | 9 | paired | -0.05512 | -0.02594 |
| 6 | exhaustive_selection | 9 | paired | -0.05512 | -0.02594 |
| 6 | forward_selection | 9 | paired | -0.05512 | -0.02594 |
| 6 | learned_weights | 9 | paired | -0.06929 | -0.04493 |
| 6 | stacking | 9 | paired | -0.00189 | +0.00048 |
| 6 | threshold | 9 | paired | -0.08895 | -0.06828 |
| 6 | top_k | 9 | paired | -0.05512 | -0.02594 |
| 8 | – | 7 | paired | -0.14826 | -0.11126 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.16195 | -0.10967 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04960 | -0.02413 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04960 | -0.02413 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04960 | -0.02413 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00619 | -0.00649 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04960 | -0.02413 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06088 | -0.03825 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04960 | -0.02413 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07377 | -0.04159 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04960 | -0.02413 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05584 | -0.03076 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04960 | -0.02413 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11966 | -0.08344 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0215 | 0.1380 | – | – | – |
| 2 | – | – | 5.3801 | 0.1274 | – | – | – |
| 3 | – | – | 0.0167 | 0.1043 | – | – | – |
| 4 | – | – | 7.8852 | – | backward_elimination 0.2490, best_party 0.1247, cost_aware 0.2288, diversity_selection 0.2283, dynamic_selection 0.2525, equal_weights 0.2146, exhaustive_selection 0.2287, forward_selection 0.2144, learned_weights 0.2103, stacking 0.1986, threshold 0.2381, top_k 0.2153 | – | – |
| 5 | – | – | 5.5303 | – | backward_elimination 0.3294, best_party 0.1175, cost_aware 0.2142, diversity_selection 0.2376, dynamic_selection 0.2073, equal_weights 0.2090, exhaustive_selection 0.1969, forward_selection 0.1889, learned_weights 0.2027, stacking 0.2352, threshold 0.2199, top_k 0.2181 | – | – |
| 6 | – | – | 5.5368 | – | backward_elimination 0.2363, best_party 0.1125, cost_aware 0.2214, diversity_selection 0.2058, dynamic_selection 0.2080, equal_weights 0.2075, exhaustive_selection 0.2998, forward_selection 0.2402, learned_weights 0.2069, stacking 0.1981, threshold 0.1099, top_k 0.1902 | – | – |
| 7 | – | – | 4.0755 | 0.1146 | – | – | – |
| 8 | – | – | 0.0171 | 0.1074 | – | – | – |
| 9 | – | – | 4.7818 | 0.1593 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
