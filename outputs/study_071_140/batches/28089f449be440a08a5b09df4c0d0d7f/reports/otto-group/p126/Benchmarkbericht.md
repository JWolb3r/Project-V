# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 2 | otto-group | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.63622 | 0.73449 |
| 3 | otto-group | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.67988 | 0.76050 |
| 4 | otto-group | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71269 | 0.78192 |
| 4 | otto-group | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68333 | 0.74830 |
| 4 | otto-group | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71269 | 0.78192 |
| 4 | otto-group | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71269 | 0.78192 |
| 4 | otto-group | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69536 | 0.77448 |
| 4 | otto-group | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71269 | 0.78192 |
| 4 | otto-group | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71269 | 0.78192 |
| 4 | otto-group | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71269 | 0.78192 |
| 4 | otto-group | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71457 | 0.78224 |
| 4 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.74364 | 0.79040 |
| 4 | otto-group | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71269 | 0.78192 |
| 4 | otto-group | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71269 | 0.78192 |
| 5 | otto-group | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70842 | 0.78006 |
| 5 | otto-group | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.67635 | 0.74685 |
| 5 | otto-group | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70842 | 0.78006 |
| 5 | otto-group | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70842 | 0.78006 |
| 5 | otto-group | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69063 | 0.77133 |
| 5 | otto-group | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70842 | 0.78006 |
| 5 | otto-group | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70842 | 0.78006 |
| 5 | otto-group | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70842 | 0.78006 |
| 5 | otto-group | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70630 | 0.77755 |
| 5 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.74016 | 0.78935 |
| 5 | otto-group | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70842 | 0.78006 |
| 5 | otto-group | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70842 | 0.78006 |
| 6 | otto-group | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71307 | 0.78571 |
| 6 | otto-group | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.67988 | 0.76050 |
| 6 | otto-group | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71307 | 0.78571 |
| 6 | otto-group | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71307 | 0.78571 |
| 6 | otto-group | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69696 | 0.77901 |
| 6 | otto-group | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71307 | 0.78571 |
| 6 | otto-group | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71307 | 0.78571 |
| 6 | otto-group | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71307 | 0.78571 |
| 6 | otto-group | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70196 | 0.77917 |
| 6 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.74614 | 0.79533 |
| 6 | otto-group | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71307 | 0.78571 |
| 6 | otto-group | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71307 | 0.78571 |
| 7 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 8 | otto-group | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.64623 | 0.73869 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.10977 | -0.06343 |
| 3 | – | 9 | paired | -0.06794 | -0.03975 |
| 4 | backward_elimination | 1 | paired | -0.03330 | -0.01600 |
| 4 | best_party | 1 | paired | -0.06266 | -0.04961 |
| 4 | cost_aware | 1 | paired | -0.03330 | -0.01600 |
| 4 | diversity_selection | 1 | paired | -0.03330 | -0.01600 |
| 4 | dynamic_selection | 1 | paired | -0.05063 | -0.02343 |
| 4 | equal_weights | 1 | paired | -0.03330 | -0.01600 |
| 4 | exhaustive_selection | 1 | paired | -0.03330 | -0.01600 |
| 4 | forward_selection | 1 | paired | -0.03330 | -0.01600 |
| 4 | learned_weights | 1 | paired | -0.03142 | -0.01568 |
| 4 | stacking | 1 | paired | -0.00235 | -0.00751 |
| 4 | threshold | 1 | paired | -0.03330 | -0.01600 |
| 4 | top_k | 1 | paired | -0.03330 | -0.01600 |
| 5 | backward_elimination | 7 | paired | -0.03804 | -0.01899 |
| 5 | best_party | 7 | paired | -0.07011 | -0.05220 |
| 5 | cost_aware | 7 | paired | -0.03804 | -0.01899 |
| 5 | diversity_selection | 7 | paired | -0.03804 | -0.01899 |
| 5 | dynamic_selection | 7 | paired | -0.05583 | -0.02771 |
| 5 | equal_weights | 7 | paired | -0.03804 | -0.01899 |
| 5 | exhaustive_selection | 7 | paired | -0.03804 | -0.01899 |
| 5 | forward_selection | 7 | paired | -0.03804 | -0.01899 |
| 5 | learned_weights | 7 | paired | -0.04016 | -0.02149 |
| 5 | stacking | 7 | paired | -0.00630 | -0.00970 |
| 5 | threshold | 7 | paired | -0.03804 | -0.01899 |
| 5 | top_k | 7 | paired | -0.03804 | -0.01899 |
| 6 | backward_elimination | 9 | paired | -0.03476 | -0.01454 |
| 6 | best_party | 9 | paired | -0.06794 | -0.03975 |
| 6 | cost_aware | 9 | paired | -0.03476 | -0.01454 |
| 6 | diversity_selection | 9 | paired | -0.03476 | -0.01454 |
| 6 | dynamic_selection | 9 | paired | -0.05086 | -0.02125 |
| 6 | equal_weights | 9 | paired | -0.03476 | -0.01454 |
| 6 | exhaustive_selection | 9 | paired | -0.03476 | -0.01454 |
| 6 | forward_selection | 9 | paired | -0.03476 | -0.01454 |
| 6 | learned_weights | 9 | paired | -0.04587 | -0.02109 |
| 6 | stacking | 9 | paired | -0.00169 | -0.00493 |
| 6 | threshold | 9 | paired | -0.03476 | -0.01454 |
| 6 | top_k | 9 | paired | -0.03476 | -0.01454 |
| 8 | – | 7 | paired | -0.10023 | -0.06036 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03536 | -0.01651 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03536 | -0.01651 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03536 | -0.01651 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03536 | -0.01651 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03536 | -0.01651 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00345 | -0.00738 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03536 | -0.01651 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05244 | -0.02413 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06690 | -0.04719 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03536 | -0.01651 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03536 | -0.01651 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03915 | -0.01942 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09265 | -0.05451 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.4891 | 0.1152 | – | – | – |
| 2 | – | – | 0.0155 | 0.1003 | – | – | – |
| 3 | – | – | 0.0152 | 0.1021 | – | – | – |
| 4 | – | – | 4.7335 | – | backward_elimination 0.1887, best_party 0.0947, cost_aware 0.1887, diversity_selection 0.1916, dynamic_selection 0.1900, equal_weights 0.1890, exhaustive_selection 0.1883, forward_selection 0.1853, learned_weights 0.1856, stacking 0.1848, threshold 0.1850, top_k 0.1889 | – | – |
| 5 | – | – | 5.1114 | – | backward_elimination 0.1840, best_party 0.0900, cost_aware 0.1827, diversity_selection 0.1831, dynamic_selection 0.1841, equal_weights 0.1818, exhaustive_selection 0.1827, forward_selection 0.1863, learned_weights 0.1836, stacking 0.1825, threshold 0.1830, top_k 0.1821 | – | – |
| 6 | – | – | 5.2948 | – | backward_elimination 0.1949, best_party 0.0965, cost_aware 0.1937, diversity_selection 0.2130, dynamic_selection 0.2644, equal_weights 0.2568, exhaustive_selection 0.2458, forward_selection 0.2486, learned_weights 0.3183, stacking 0.2214, threshold 0.1932, top_k 0.2029 | – | – |
| 7 | – | – | 4.3770 | 0.1209 | – | – | – |
| 8 | – | – | 0.0170 | 0.1081 | – | – | – |
| 9 | – | – | 4.5620 | 0.1208 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
