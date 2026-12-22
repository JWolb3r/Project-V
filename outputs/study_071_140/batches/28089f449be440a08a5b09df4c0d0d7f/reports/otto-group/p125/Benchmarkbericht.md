# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71269 | 0.78192 |
| 1 | otto-group | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68333 | 0.74830 |
| 1 | otto-group | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71269 | 0.78192 |
| 1 | otto-group | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71269 | 0.78192 |
| 1 | otto-group | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69536 | 0.77448 |
| 1 | otto-group | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71269 | 0.78192 |
| 1 | otto-group | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71269 | 0.78192 |
| 1 | otto-group | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71269 | 0.78192 |
| 1 | otto-group | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71457 | 0.78224 |
| 1 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74364 | 0.79040 |
| 1 | otto-group | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71269 | 0.78192 |
| 1 | otto-group | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71269 | 0.78192 |
| 2 | otto-group | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67988 | 0.76050 |
| 3 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 4 | otto-group | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70842 | 0.78006 |
| 4 | otto-group | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67635 | 0.74685 |
| 4 | otto-group | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70842 | 0.78006 |
| 4 | otto-group | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70842 | 0.78006 |
| 4 | otto-group | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69063 | 0.77133 |
| 4 | otto-group | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70842 | 0.78006 |
| 4 | otto-group | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70842 | 0.78006 |
| 4 | otto-group | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70842 | 0.78006 |
| 4 | otto-group | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70630 | 0.77755 |
| 4 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74016 | 0.78935 |
| 4 | otto-group | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70842 | 0.78006 |
| 4 | otto-group | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70842 | 0.78006 |
| 5 | otto-group | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.64623 | 0.73869 |
| 6 | otto-group | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.63622 | 0.73449 |
| 7 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 8 | otto-group | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71307 | 0.78571 |
| 8 | otto-group | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67988 | 0.76050 |
| 8 | otto-group | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71307 | 0.78571 |
| 8 | otto-group | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71307 | 0.78571 |
| 8 | otto-group | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69696 | 0.77901 |
| 8 | otto-group | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71307 | 0.78571 |
| 8 | otto-group | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71307 | 0.78571 |
| 8 | otto-group | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71307 | 0.78571 |
| 8 | otto-group | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70196 | 0.77917 |
| 8 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74614 | 0.79533 |
| 8 | otto-group | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71307 | 0.78571 |
| 8 | otto-group | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71307 | 0.78571 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.03330 | -0.01600 |
| 1 | best_party | 3 | paired | -0.06266 | -0.04961 |
| 1 | cost_aware | 3 | paired | -0.03330 | -0.01600 |
| 1 | diversity_selection | 3 | paired | -0.03330 | -0.01600 |
| 1 | dynamic_selection | 3 | paired | -0.05063 | -0.02343 |
| 1 | equal_weights | 3 | paired | -0.03330 | -0.01600 |
| 1 | exhaustive_selection | 3 | paired | -0.03330 | -0.01600 |
| 1 | forward_selection | 3 | paired | -0.03330 | -0.01600 |
| 1 | learned_weights | 3 | paired | -0.03142 | -0.01568 |
| 1 | stacking | 3 | paired | -0.00235 | -0.00751 |
| 1 | threshold | 3 | paired | -0.03330 | -0.01600 |
| 1 | top_k | 3 | paired | -0.03330 | -0.01600 |
| 2 | – | 9 | paired | -0.06794 | -0.03975 |
| 4 | backward_elimination | 7 | paired | -0.03804 | -0.01899 |
| 4 | best_party | 7 | paired | -0.07011 | -0.05220 |
| 4 | cost_aware | 7 | paired | -0.03804 | -0.01899 |
| 4 | diversity_selection | 7 | paired | -0.03804 | -0.01899 |
| 4 | dynamic_selection | 7 | paired | -0.05583 | -0.02771 |
| 4 | equal_weights | 7 | paired | -0.03804 | -0.01899 |
| 4 | exhaustive_selection | 7 | paired | -0.03804 | -0.01899 |
| 4 | forward_selection | 7 | paired | -0.03804 | -0.01899 |
| 4 | learned_weights | 7 | paired | -0.04016 | -0.02149 |
| 4 | stacking | 7 | paired | -0.00630 | -0.00970 |
| 4 | threshold | 7 | paired | -0.03804 | -0.01899 |
| 4 | top_k | 7 | paired | -0.03804 | -0.01899 |
| 5 | – | 7 | paired | -0.10023 | -0.06036 |
| 6 | – | 3 | paired | -0.10977 | -0.06343 |
| 8 | backward_elimination | 9 | paired | -0.03476 | -0.01454 |
| 8 | best_party | 9 | paired | -0.06794 | -0.03975 |
| 8 | cost_aware | 9 | paired | -0.03476 | -0.01454 |
| 8 | diversity_selection | 9 | paired | -0.03476 | -0.01454 |
| 8 | dynamic_selection | 9 | paired | -0.05086 | -0.02125 |
| 8 | equal_weights | 9 | paired | -0.03476 | -0.01454 |
| 8 | exhaustive_selection | 9 | paired | -0.03476 | -0.01454 |
| 8 | forward_selection | 9 | paired | -0.03476 | -0.01454 |
| 8 | learned_weights | 9 | paired | -0.04587 | -0.02109 |
| 8 | stacking | 9 | paired | -0.00169 | -0.00493 |
| 8 | threshold | 9 | paired | -0.03476 | -0.01454 |
| 8 | top_k | 9 | paired | -0.03476 | -0.01454 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03536 | -0.01651 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03536 | -0.01651 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03536 | -0.01651 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00345 | -0.00738 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05244 | -0.02413 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03915 | -0.01942 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03536 | -0.01651 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03536 | -0.01651 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03536 | -0.01651 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03536 | -0.01651 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03536 | -0.01651 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06690 | -0.04719 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09265 | -0.05451 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.7214 | – | backward_elimination 0.1802, best_party 0.0913, cost_aware 0.1886, diversity_selection 0.2017, dynamic_selection 0.1910, equal_weights 0.1894, exhaustive_selection 0.1884, forward_selection 0.1881, learned_weights 0.1847, stacking 0.1849, threshold 0.1836, top_k 0.1823 | – | – |
| 2 | – | – | 0.0160 | 0.1011 | – | – | – |
| 3 | – | – | 4.4897 | 0.1181 | – | – | – |
| 4 | – | – | 5.0628 | – | backward_elimination 0.1863, best_party 0.0923, cost_aware 0.1826, diversity_selection 0.1838, dynamic_selection 0.1839, equal_weights 0.1831, exhaustive_selection 0.1828, forward_selection 0.1823, learned_weights 0.1886, stacking 0.1837, threshold 0.1826, top_k 0.1834 | – | – |
| 5 | – | – | 0.0171 | 0.1058 | – | – | – |
| 6 | – | – | 0.0163 | 0.1013 | – | – | – |
| 7 | – | – | 4.3591 | 0.1245 | – | – | – |
| 8 | – | – | 5.3171 | – | backward_elimination 0.1918, best_party 0.0968, cost_aware 0.2074, diversity_selection 0.2418, dynamic_selection 0.2954, equal_weights 0.2451, exhaustive_selection 0.2379, forward_selection 0.3327, learned_weights 0.2309, stacking 0.1979, threshold 0.1949, top_k 0.1887 | – | – |
| 9 | – | – | 4.5532 | 0.1265 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
