# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46826 | 0.62847 |
| 3 | otto-group | logistic | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.45721 | 0.62355 |
| 4 | otto-group | logistic | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.44439 | 0.60625 |
| 5 | otto-group | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50334 | 0.61304 |
| 6 | otto-group | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.40487 | 0.59583 |
| 7 | otto-group | logistic | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47028 | 0.62023 |
| 8 | otto-group | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.41362 | 0.57167 |
| 9 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 10 | otto-group | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53615 | 0.67065 |
| 11 | otto-group | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48144 | 0.63712 |
| 12 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.23160 | -0.13857 |
| 3 | – | 12 | paired | -0.23808 | -0.14100 |
| 4 | – | 9 | paired | -0.25532 | -0.15853 |
| 5 | – | 9 | paired | -0.19638 | -0.15175 |
| 6 | – | 1 | paired | -0.29499 | -0.17122 |
| 7 | – | 1 | paired | -0.22958 | -0.14682 |
| 8 | – | 12 | paired | -0.28168 | -0.19287 |
| 10 | – | 12 | paired | -0.15914 | -0.09389 |
| 11 | – | 9 | paired | -0.21827 | -0.12767 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19571 | -0.12807 |
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26498 | -0.16392 |
| logistic | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.24099 | -0.14878 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.8334 | 0.1794 | – | – | – |
| 2 | – | – | 2.2283 | 0.1570 | – | 2359296 | – |
| 3 | – | – | 2.1646 | 0.1076 | – | 11976704 | – |
| 4 | – | – | 2.0325 | 0.0957 | – | 13312000 | – |
| 5 | – | – | 2.3966 | 0.0763 | – | 4091904 | – |
| 6 | – | – | 2.1878 | 0.1080 | – | 3178496 | – |
| 7 | – | – | 1.7151 | 0.1323 | – | 13803520 | – |
| 8 | – | – | 1.5312 | 0.1981 | – | 2084864 | – |
| 9 | – | – | 6.6384 | 0.1778 | – | – | – |
| 10 | – | – | 2.5460 | 0.1361 | – | 2260992 | – |
| 11 | – | – | 2.0098 | 0.0835 | – | 3215360 | – |
| 12 | – | – | 6.6255 | 0.1323 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
