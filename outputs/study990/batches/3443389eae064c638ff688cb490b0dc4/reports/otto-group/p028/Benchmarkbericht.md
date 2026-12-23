# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36473 | 0.53951 |
| 3 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42715 | 0.57418 |
| 4 | otto-group | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38168 | 0.55535 |
| 5 | otto-group | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.29091 | 0.50315 |
| 6 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38222 | 0.58395 |
| 7 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.31454 | 0.52182 |
| 8 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35504 | 0.54056 |
| 9 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35213 | 0.55034 |
| 10 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35817 | 0.58856 |
| 11 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.37658 | 0.56852 |
| 12 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46754 | 0.58492 |
| 13 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38568 | 0.55818 |
| 14 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 15 | otto-group | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39277 | 0.55793 |
| 16 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34610 | 0.55874 |
| 17 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38525 | 0.55486 |
| 18 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 14 | paired | -0.33499 | -0.22527 |
| 3 | – | 14 | paired | -0.27256 | -0.19061 |
| 4 | – | 14 | paired | -0.31803 | -0.20944 |
| 5 | – | 1 | paired | -0.40895 | -0.26390 |
| 6 | – | 1 | paired | -0.31764 | -0.18310 |
| 7 | – | 14 | paired | -0.38517 | -0.24297 |
| 8 | – | 18 | paired | -0.34025 | -0.22398 |
| 9 | – | 18 | paired | -0.34316 | -0.21420 |
| 10 | – | 18 | paired | -0.33712 | -0.17599 |
| 11 | – | 14 | paired | -0.32313 | -0.19627 |
| 12 | – | 1 | paired | -0.23232 | -0.18213 |
| 13 | – | 1 | paired | -0.31418 | -0.20887 |
| 15 | – | 18 | paired | -0.30252 | -0.20661 |
| 16 | – | 1 | paired | -0.35376 | -0.20831 |
| 17 | – | 18 | paired | -0.31004 | -0.20968 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.32089 | -0.20602 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.29954 | -0.19753 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.34317 | -0.22665 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.34549 | -0.20928 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.32219 | -0.20763 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.8257 | 0.2701 | – | – | – |
| 2 | – | – | 1.7003 | 0.1299 | – | 3706880 | – |
| 3 | – | – | 1.8807 | 0.1398 | – | 3018752 | – |
| 4 | – | – | 1.6440 | 0.1014 | – | 13553664 | – |
| 5 | – | – | 1.2556 | 0.2334 | – | 11218944 | – |
| 6 | – | – | 1.4188 | 0.1414 | – | 2990080 | – |
| 7 | – | – | 1.2960 | 0.1718 | – | 3149824 | – |
| 8 | – | – | 2.0921 | 0.0861 | – | 1495040 | – |
| 9 | – | – | 1.3843 | 0.1101 | – | 1957888 | – |
| 10 | – | – | 1.1078 | 0.0901 | – | 1789952 | – |
| 11 | – | – | 1.8363 | 0.1262 | – | 4333568 | – |
| 12 | – | – | 2.1906 | 0.1279 | – | 1544192 | – |
| 13 | – | – | 1.8685 | 0.1547 | – | 3559424 | – |
| 14 | – | – | 6.3383 | 0.1687 | – | – | – |
| 15 | – | – | 1.3645 | 0.1165 | – | 11497472 | – |
| 16 | – | – | 1.3751 | 0.1624 | – | 2871296 | – |
| 17 | – | – | 1.7970 | 0.0977 | – | 1691648 | – |
| 18 | – | – | 6.4005 | 0.2446 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
