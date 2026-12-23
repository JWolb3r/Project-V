# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34610 | 0.55874 |
| 3 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42715 | 0.57418 |
| 4 | otto-group | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29091 | 0.50315 |
| 5 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38525 | 0.55486 |
| 6 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35817 | 0.58856 |
| 7 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31454 | 0.52182 |
| 8 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35213 | 0.55034 |
| 9 | otto-group | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38168 | 0.55535 |
| 10 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 11 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38222 | 0.58395 |
| 12 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46754 | 0.58492 |
| 13 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36473 | 0.53951 |
| 14 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38568 | 0.55818 |
| 15 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35504 | 0.54056 |
| 16 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37658 | 0.56852 |
| 17 | otto-group | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39277 | 0.55793 |
| 18 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.35376 | -0.20831 |
| 3 | – | 10 | paired | -0.27256 | -0.19061 |
| 4 | – | 1 | paired | -0.40895 | -0.26390 |
| 5 | – | 18 | paired | -0.31004 | -0.20968 |
| 6 | – | 18 | paired | -0.33712 | -0.17599 |
| 7 | – | 10 | paired | -0.38517 | -0.24297 |
| 8 | – | 18 | paired | -0.34316 | -0.21420 |
| 9 | – | 10 | paired | -0.31803 | -0.20944 |
| 11 | – | 1 | paired | -0.31764 | -0.18310 |
| 12 | – | 1 | paired | -0.23232 | -0.18213 |
| 13 | – | 10 | paired | -0.33499 | -0.22527 |
| 14 | – | 1 | paired | -0.31418 | -0.20887 |
| 15 | – | 18 | paired | -0.34025 | -0.22398 |
| 16 | – | 10 | paired | -0.32313 | -0.19627 |
| 17 | – | 18 | paired | -0.30252 | -0.20661 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.34317 | -0.22665 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.29954 | -0.19753 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.34549 | -0.20928 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.32089 | -0.20602 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.32219 | -0.20763 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.9117 | 0.1467 | – | – | – |
| 2 | – | – | 1.5063 | 0.1108 | – | 2285568 | – |
| 3 | – | – | 1.8284 | 0.0837 | – | 2277376 | – |
| 4 | – | – | 1.2420 | 0.0805 | – | 11288576 | – |
| 5 | – | – | 1.8792 | 0.1226 | – | 1638400 | – |
| 6 | – | – | 1.2431 | 0.1187 | – | 2048000 | – |
| 7 | – | – | 1.5851 | 0.0944 | – | 3493888 | – |
| 8 | – | – | 1.3633 | 0.1844 | – | 516096 | – |
| 9 | – | – | 1.8478 | 0.1152 | – | 13684736 | – |
| 10 | – | – | 6.6632 | 0.1370 | – | – | – |
| 11 | – | – | 1.3156 | 0.0785 | – | 2482176 | – |
| 12 | – | – | 2.3734 | 0.1159 | – | 2658304 | – |
| 13 | – | – | 1.7656 | 0.0914 | – | 3719168 | – |
| 14 | – | – | 1.5484 | 0.0806 | – | 1916928 | – |
| 15 | – | – | 1.8788 | 0.0948 | – | 2154496 | – |
| 16 | – | – | 1.6148 | 0.1432 | – | 3166208 | – |
| 17 | – | – | 1.4582 | 0.1002 | – | 11169792 | – |
| 18 | – | – | 6.4582 | 0.1525 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
