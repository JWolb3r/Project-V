# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29314 | 0.61497 |
| 2 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 3 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 4 | forest-cover-type | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.45004 | 0.69638 |
| 5 | forest-cover-type | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.14494 | 0.51185 |
| 6 | forest-cover-type | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27979 | 0.60791 |
| 7 | forest-cover-type | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.45741 | 0.70391 |
| 8 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 9 | forest-cover-type | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.12791 | 0.49912 |
| 10 | forest-cover-type | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.45981 | 0.69509 |
| 11 | forest-cover-type | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.13440 | 0.49957 |
| 12 | forest-cover-type | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27666 | 0.59786 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.24349 | -0.10912 |
| 4 | – | 3 | paired | -0.08517 | -0.02816 |
| 5 | – | 8 | paired | -0.38509 | -0.21452 |
| 6 | – | 3 | paired | -0.25542 | -0.11663 |
| 7 | – | 8 | paired | -0.07261 | -0.02245 |
| 9 | – | 2 | paired | -0.40872 | -0.22497 |
| 10 | – | 2 | paired | -0.07682 | -0.02900 |
| 11 | – | 3 | paired | -0.40081 | -0.22497 |
| 12 | – | 8 | paired | -0.25336 | -0.12851 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13376 | -0.05324 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19520 | -0.09138 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.39821 | -0.22149 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 18.4341 | 0.9024 | – | 19644416 | – |
| 2 | – | – | 49.4999 | 0.8356 | – | – | – |
| 3 | – | – | 46.7742 | 1.1541 | – | – | – |
| 4 | – | – | 23.4442 | 0.6522 | – | 11800576 | – |
| 5 | – | – | 8.5242 | 0.7175 | – | 20733952 | – |
| 6 | – | – | 15.3906 | 0.8346 | – | 11796480 | – |
| 7 | – | – | 27.1440 | 0.8509 | – | 14680064 | – |
| 8 | – | – | 44.8154 | 1.0058 | – | – | – |
| 9 | – | – | 10.3149 | 0.8012 | – | 26116096 | – |
| 10 | – | – | 28.2407 | 0.8595 | – | 19709952 | – |
| 11 | – | – | 8.7749 | 1.0841 | – | 17952768 | – |
| 12 | – | – | 17.6206 | 0.7677 | – | 12328960 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
