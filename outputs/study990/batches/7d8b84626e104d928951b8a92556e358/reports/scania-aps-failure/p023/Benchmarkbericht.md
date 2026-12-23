# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.77799 | 0.98406 |
| 2 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62069 | 0.97781 |
| 3 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.81161 | 0.98600 |
| 4 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82566 | 0.98662 |
| 5 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67396 | 0.97962 |
| 6 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.77826 | 0.98456 |
| 7 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74509 | 0.98244 |
| 8 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 9 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.75531 | 0.98344 |
| 10 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61712 | 0.97881 |
| 11 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.80149 | 0.98494 |
| 12 | scania-aps-failure | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60541 | 0.97850 |
| 13 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 14 | scania-aps-failure | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70583 | 0.98194 |
| 15 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 16 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66317 | 0.97956 |
| 17 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82296 | 0.98638 |
| 18 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83511 | 0.98687 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 13 | paired | -0.10680 | -0.00619 |
| 2 | – | 15 | paired | -0.25786 | -0.01194 |
| 3 | – | 8 | paired | -0.06553 | -0.00375 |
| 4 | – | 13 | paired | -0.05913 | -0.00362 |
| 5 | – | 8 | paired | -0.20319 | -0.01013 |
| 6 | – | 15 | paired | -0.10028 | -0.00519 |
| 7 | – | 13 | paired | -0.13971 | -0.00781 |
| 9 | – | 8 | paired | -0.12183 | -0.00631 |
| 10 | – | 13 | paired | -0.26767 | -0.01144 |
| 11 | – | 15 | paired | -0.07705 | -0.00481 |
| 12 | – | 8 | paired | -0.27174 | -0.01125 |
| 14 | – | 15 | paired | -0.17271 | -0.00781 |
| 16 | – | 13 | paired | -0.22162 | -0.01069 |
| 17 | – | 8 | paired | -0.05419 | -0.00338 |
| 18 | – | 15 | paired | -0.04343 | -0.00288 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06346 | -0.00394 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18375 | -0.00842 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12554 | -0.00602 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.17503 | -0.00867 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.17313 | -0.00869 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5786 | 0.0669 | – | 22315008 | – |
| 2 | – | – | 0.3270 | 0.0796 | – | 5607424 | – |
| 3 | – | – | 0.5582 | 0.0736 | – | 4349952 | – |
| 4 | – | – | 0.3654 | 0.0924 | – | 4034560 | – |
| 5 | – | – | 0.2352 | 0.0965 | – | 4452352 | – |
| 6 | – | – | 0.2347 | 0.0933 | – | 5369856 | – |
| 7 | – | – | 0.3129 | 0.1261 | – | 4063232 | – |
| 8 | – | – | 5.0385 | 0.3683 | – | – | – |
| 9 | – | – | 0.2749 | 0.0899 | – | 4284416 | – |
| 10 | – | – | 0.5034 | 0.0721 | – | 4304896 | – |
| 11 | – | – | 0.5085 | 0.0958 | – | 4354048 | – |
| 12 | – | – | 0.4361 | 0.0902 | – | 24547328 | – |
| 13 | – | – | 3.9967 | 0.2342 | – | – | – |
| 14 | – | – | 0.3908 | 0.1076 | – | 23166976 | – |
| 15 | – | – | 3.6188 | 0.2773 | – | – | – |
| 16 | – | – | 0.3067 | 0.0902 | – | 3747840 | – |
| 17 | – | – | 0.5747 | 0.0832 | – | 3788800 | – |
| 18 | – | – | 0.5224 | 0.0813 | – | 5263360 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
