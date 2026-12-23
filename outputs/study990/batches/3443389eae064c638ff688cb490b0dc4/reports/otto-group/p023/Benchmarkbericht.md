# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.19939 | 0.46251 |
| 3 | otto-group | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.27043 | 0.45588 |
| 4 | otto-group | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.29246 | 0.46057 |
| 5 | otto-group | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.29779 | 0.44061 |
| 6 | otto-group | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35878 | 0.53272 |
| 7 | otto-group | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.28955 | 0.45386 |
| 8 | otto-group | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.25425 | 0.41451 |
| 9 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 10 | otto-group | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23258 | 0.41710 |
| 11 | otto-group | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.17430 | 0.42090 |
| 12 | otto-group | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34407 | 0.53668 |
| 13 | otto-group | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35164 | 0.49240 |
| 14 | otto-group | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.28482 | 0.51188 |
| 15 | otto-group | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24758 | 0.41023 |
| 16 | otto-group | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31433 | 0.51576 |
| 17 | otto-group | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.41589 | 0.56949 |
| 18 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.50047 | -0.30454 |
| 3 | – | 18 | paired | -0.42487 | -0.30866 |
| 4 | – | 9 | paired | -0.40726 | -0.30422 |
| 5 | – | 18 | paired | -0.39750 | -0.32393 |
| 6 | – | 18 | paired | -0.33651 | -0.23182 |
| 7 | – | 1 | paired | -0.41031 | -0.31319 |
| 8 | – | 1 | paired | -0.44561 | -0.35254 |
| 10 | – | 9 | paired | -0.46713 | -0.34769 |
| 11 | – | 9 | paired | -0.52542 | -0.34389 |
| 12 | – | 1 | paired | -0.35579 | -0.23037 |
| 13 | – | 1 | paired | -0.34822 | -0.27464 |
| 14 | – | 18 | paired | -0.41047 | -0.25267 |
| 15 | – | 18 | paired | -0.44771 | -0.35431 |
| 16 | – | 9 | paired | -0.38539 | -0.24903 |
| 17 | – | 9 | paired | -0.28382 | -0.19530 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.43507 | -0.31090 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.35230 | -0.25953 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.35923 | -0.23707 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.46114 | -0.33713 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.44107 | -0.31763 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.5533 | 0.2110 | – | – | – |
| 2 | – | – | 1.3878 | 0.0826 | – | 11329536 | – |
| 3 | – | – | 1.3674 | 0.0856 | – | 2052096 | – |
| 4 | – | – | 1.7558 | 0.0896 | – | 13869056 | – |
| 5 | – | – | 1.4987 | 0.1040 | – | 11571200 | – |
| 6 | – | – | 2.2556 | 0.0926 | – | 1273856 | – |
| 7 | – | – | 1.4752 | 0.0958 | – | 3080192 | – |
| 8 | – | – | 1.5747 | 0.1012 | – | 1531904 | – |
| 9 | – | – | 6.6155 | 0.2228 | – | – | – |
| 10 | – | – | 1.2537 | 0.1050 | – | 3629056 | – |
| 11 | – | – | 1.8263 | 0.0712 | – | 2625536 | – |
| 12 | – | – | 1.7713 | 0.1095 | – | 1519616 | – |
| 13 | – | – | 1.7405 | 0.0815 | – | 2334720 | – |
| 14 | – | – | 1.3012 | 0.1233 | – | 1167360 | – |
| 15 | – | – | 1.5868 | 0.0956 | – | 1929216 | – |
| 16 | – | – | 1.4070 | 0.1937 | – | 4124672 | – |
| 17 | – | – | 2.2648 | 0.0864 | – | 4202496 | – |
| 18 | – | – | 6.8702 | 0.2157 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
