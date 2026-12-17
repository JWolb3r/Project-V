# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47123 | 0.57119 |
| 3 | otto-group | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.43660 | 0.56892 |
| 4 | otto-group | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42991 | 0.55858 |
| 5 | otto-group | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47839 | 0.59688 |
| 6 | otto-group | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37302 | 0.58040 |
| 7 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 8 | otto-group | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.39738 | 0.54670 |
| 9 | otto-group | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41125 | 0.53321 |
| 10 | otto-group | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.39947 | 0.60084 |
| 11 | otto-group | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36564 | 0.57216 |
| 12 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.22848 | -0.19360 |
| 3 | – | 12 | paired | -0.25869 | -0.19562 |
| 4 | – | 1 | paired | -0.26995 | -0.20847 |
| 5 | – | 12 | paired | -0.21690 | -0.16766 |
| 6 | – | 1 | paired | -0.32684 | -0.18665 |
| 8 | – | 7 | paired | -0.30234 | -0.21808 |
| 9 | – | 1 | paired | -0.28861 | -0.23384 |
| 10 | – | 7 | paired | -0.30024 | -0.16395 |
| 11 | – | 12 | paired | -0.32965 | -0.19239 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.23844 | -0.18991 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.28321 | -0.21585 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.31891 | -0.18100 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.1425 | 0.1970 | – | – | – |
| 2 | – | – | 2.0448 | 0.0934 | – | 3813376 | – |
| 3 | – | – | 1.9660 | 0.0858 | – | 1863680 | – |
| 4 | – | – | 2.4445 | 0.1340 | – | 2699264 | – |
| 5 | – | – | 2.6674 | 0.0767 | – | 3035136 | – |
| 6 | – | – | 1.9833 | 0.0759 | – | 12754944 | – |
| 7 | – | – | 6.7551 | 0.1581 | – | – | – |
| 8 | – | – | 1.7007 | 0.0744 | – | 3649536 | – |
| 9 | – | – | 1.5678 | 0.0737 | – | 2547712 | – |
| 10 | – | – | 2.1881 | 0.1201 | – | 13639680 | – |
| 11 | – | – | 2.1701 | 0.0694 | – | 11018240 | – |
| 12 | – | – | 7.3611 | 0.1594 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
