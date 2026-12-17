# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 2 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 3 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86733 | 0.87659 |
| 4 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 5 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 6 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41953 | 0.67691 |
| 7 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46634 | 0.69373 |
| 8 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 9 | unsw-nb15-binary | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 10 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70716 | 0.77303 |
| 11 | unsw-nb15-binary | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86711 | 0.87634 |
| 12 | unsw-nb15-binary | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86574 | 0.87512 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.46280 | -0.19634 |
| 3 | – | 1 | paired | -0.00007 | -0.00005 |
| 6 | – | 1 | paired | -0.44786 | -0.19973 |
| 7 | – | 4 | paired | -0.40144 | -0.18323 |
| 8 | – | 5 | paired | -0.46261 | -0.19615 |
| 9 | – | 1 | paired | -0.46241 | -0.19602 |
| 10 | – | 5 | paired | -0.16043 | -0.10375 |
| 11 | – | 5 | paired | -0.00048 | -0.00043 |
| 12 | – | 4 | paired | -0.00204 | -0.00184 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.33658 | -0.16224 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15498 | -0.06610 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.30849 | -0.13085 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 17.1024 | 1.6870 | – | – | – |
| 2 | – | – | 0.3873 | 1.5743 | – | 3297280 | – |
| 3 | – | – | 3.9544 | 1.8345 | – | 4083712 | – |
| 4 | – | – | 8.8651 | 1.7062 | – | – | – |
| 5 | – | – | 13.0366 | 1.9531 | – | – | – |
| 6 | – | – | 0.3733 | 1.5717 | – | 3899392 | – |
| 7 | – | – | 0.5715 | 1.0351 | – | 3125248 | – |
| 8 | – | – | 0.4475 | 1.4315 | – | 3690496 | – |
| 9 | – | – | 0.5518 | 2.0078 | – | 25780224 | – |
| 10 | – | – | 1.0717 | 1.2326 | – | 2994176 | – |
| 11 | – | – | 3.3111 | 1.7125 | – | 24166400 | – |
| 12 | – | – | 3.8043 | 1.3422 | – | 24313856 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
