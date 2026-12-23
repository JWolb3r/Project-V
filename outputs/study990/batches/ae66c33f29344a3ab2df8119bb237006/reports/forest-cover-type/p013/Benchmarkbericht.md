# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 3 | forest-cover-type | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27979 | 0.60791 |
| 4 | forest-cover-type | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.14494 | 0.51185 |
| 5 | forest-cover-type | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.45981 | 0.69509 |
| 6 | forest-cover-type | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.13440 | 0.49957 |
| 7 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 8 | forest-cover-type | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.12791 | 0.49912 |
| 9 | forest-cover-type | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.29314 | 0.61497 |
| 10 | forest-cover-type | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27666 | 0.59786 |
| 11 | forest-cover-type | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.45741 | 0.70391 |
| 12 | forest-cover-type | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.45004 | 0.69638 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.25542 | -0.11663 |
| 4 | – | 7 | paired | -0.38509 | -0.21452 |
| 5 | – | 1 | paired | -0.07682 | -0.02900 |
| 6 | – | 2 | paired | -0.40081 | -0.22497 |
| 8 | – | 1 | paired | -0.40872 | -0.22497 |
| 9 | – | 1 | paired | -0.24349 | -0.10912 |
| 10 | – | 7 | paired | -0.25336 | -0.12851 |
| 11 | – | 7 | paired | -0.07261 | -0.02245 |
| 12 | – | 2 | paired | -0.08517 | -0.02816 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.39821 | -0.22149 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13376 | -0.05324 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.19520 | -0.09138 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 48.9111 | 0.9881 | – | – | – |
| 2 | – | – | 47.7409 | 0.9423 | – | – | – |
| 3 | – | – | 14.8045 | 0.7672 | – | 13832192 | – |
| 4 | – | – | 8.6349 | 0.7375 | – | 18132992 | – |
| 5 | – | – | 27.9676 | 0.9649 | – | 19382272 | – |
| 6 | – | – | 8.4473 | 0.9223 | – | 18235392 | – |
| 7 | – | – | 44.9761 | 1.2087 | – | – | – |
| 8 | – | – | 10.7936 | 0.7724 | – | 26128384 | – |
| 9 | – | – | 17.5375 | 0.9919 | – | 19304448 | – |
| 10 | – | – | 16.7012 | 0.8785 | – | 13070336 | – |
| 11 | – | – | 25.8677 | 0.8251 | – | 13524992 | – |
| 12 | – | – | 24.4913 | 0.7420 | – | 13164544 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
