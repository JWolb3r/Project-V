# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31433 | 0.51576 |
| 3 | otto-group | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.28955 | 0.45386 |
| 4 | otto-group | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24758 | 0.41023 |
| 5 | otto-group | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.28482 | 0.51188 |
| 6 | otto-group | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34407 | 0.53668 |
| 7 | otto-group | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.27043 | 0.45588 |
| 8 | otto-group | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.29779 | 0.44061 |
| 9 | otto-group | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23258 | 0.41710 |
| 10 | otto-group | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19939 | 0.46251 |
| 11 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 12 | otto-group | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25425 | 0.41451 |
| 13 | otto-group | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.17430 | 0.42090 |
| 14 | otto-group | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35878 | 0.53272 |
| 15 | otto-group | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.29246 | 0.46057 |
| 16 | otto-group | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.41589 | 0.56949 |
| 17 | otto-group | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35164 | 0.49240 |
| 18 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 11 | paired | -0.38539 | -0.24903 |
| 3 | – | 1 | paired | -0.41031 | -0.31319 |
| 4 | – | 18 | paired | -0.44771 | -0.35431 |
| 5 | – | 18 | paired | -0.41047 | -0.25267 |
| 6 | – | 1 | paired | -0.35579 | -0.23037 |
| 7 | – | 18 | paired | -0.42487 | -0.30866 |
| 8 | – | 18 | paired | -0.39750 | -0.32393 |
| 9 | – | 11 | paired | -0.46713 | -0.34769 |
| 10 | – | 1 | paired | -0.50047 | -0.30454 |
| 12 | – | 1 | paired | -0.44561 | -0.35254 |
| 13 | – | 11 | paired | -0.52542 | -0.34389 |
| 14 | – | 18 | paired | -0.33651 | -0.23182 |
| 15 | – | 11 | paired | -0.40726 | -0.30422 |
| 16 | – | 11 | paired | -0.28382 | -0.19530 |
| 17 | – | 1 | paired | -0.34822 | -0.27464 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.44107 | -0.31763 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.46114 | -0.33713 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.35230 | -0.25953 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.43507 | -0.31090 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.35923 | -0.23707 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.4777 | 0.1575 | – | – | – |
| 2 | – | – | 1.5243 | 0.0856 | – | 4096000 | – |
| 3 | – | – | 1.7453 | 0.1047 | – | 1961984 | – |
| 4 | – | – | 1.5387 | 0.0691 | – | 1896448 | – |
| 5 | – | – | 1.1215 | 0.1140 | – | 1253376 | – |
| 6 | – | – | 1.5278 | 0.0879 | – | 1769472 | – |
| 7 | – | – | 1.3674 | 0.1005 | – | 1556480 | – |
| 8 | – | – | 1.6756 | 0.1021 | – | 11313152 | – |
| 9 | – | – | 1.2808 | 0.1102 | – | 3538944 | – |
| 10 | – | – | 1.4368 | 0.1144 | – | 10711040 | – |
| 11 | – | – | 6.3670 | 0.2151 | – | – | – |
| 12 | – | – | 1.4117 | 0.1058 | – | 2473984 | – |
| 13 | – | – | 1.5265 | 0.1250 | – | 2297856 | – |
| 14 | – | – | 2.2352 | 0.0843 | – | 1667072 | – |
| 15 | – | – | 1.5085 | 0.0805 | – | 13778944 | – |
| 16 | – | – | 2.2237 | 0.0861 | – | 3506176 | – |
| 17 | – | – | 1.9285 | 0.0796 | – | 2060288 | – |
| 18 | – | – | 6.8945 | 0.1408 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
