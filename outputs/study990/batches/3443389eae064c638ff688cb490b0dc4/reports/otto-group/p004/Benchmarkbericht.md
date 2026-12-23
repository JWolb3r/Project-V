# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.54209 | 0.68132 |
| 3 | otto-group | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.54828 | 0.66532 |
| 4 | otto-group | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50843 | 0.63348 |
| 5 | otto-group | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46594 | 0.56981 |
| 6 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 7 | otto-group | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41442 | 0.60488 |
| 8 | otto-group | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50432 | 0.64730 |
| 9 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.15321 | -0.08323 |
| 3 | – | 1 | paired | -0.15158 | -0.10173 |
| 4 | – | 6 | paired | -0.19128 | -0.13130 |
| 5 | – | 9 | paired | -0.22935 | -0.19473 |
| 7 | – | 1 | paired | -0.28544 | -0.16217 |
| 8 | – | 6 | paired | -0.19539 | -0.11749 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19211 | -0.13798 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20998 | -0.12557 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.5312 | 0.1446 | – | – | – |
| 2 | – | – | 3.7049 | 0.1466 | – | 11857920 | – |
| 3 | – | – | 3.9530 | 0.1497 | – | 2723840 | – |
| 4 | – | – | 3.1092 | 0.1310 | – | 13279232 | – |
| 5 | – | – | 2.5530 | 0.1138 | – | 3264512 | – |
| 6 | – | – | 6.7961 | 0.1486 | – | – | – |
| 7 | – | – | 2.4483 | 0.1025 | – | 12734464 | – |
| 8 | – | – | 3.6692 | 0.1993 | – | 3629056 | – |
| 9 | – | – | 7.6932 | 0.1583 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
