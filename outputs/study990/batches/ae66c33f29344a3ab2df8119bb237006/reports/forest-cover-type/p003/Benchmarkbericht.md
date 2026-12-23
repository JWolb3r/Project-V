# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 3 | forest-cover-type | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50587 | 0.72059 |
| 4 | forest-cover-type | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.19616 | 0.54308 |
| 5 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 6 | forest-cover-type | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.22019 | 0.53345 |
| 7 | forest-cover-type | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49944 | 0.70798 |
| 8 | forest-cover-type | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51264 | 0.71396 |
| 9 | forest-cover-type | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20059 | 0.56490 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 5 | paired | -0.02416 | -0.00577 |
| 4 | – | 5 | paired | -0.33386 | -0.18329 |
| 6 | – | 2 | paired | -0.31502 | -0.19110 |
| 7 | – | 2 | paired | -0.03577 | -0.01657 |
| 8 | – | 1 | paired | -0.02399 | -0.01013 |
| 9 | – | 1 | paired | -0.33603 | -0.15919 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.23522 | -0.11968 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.12106 | -0.06900 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 48.6835 | 0.7862 | – | – | – |
| 2 | – | – | 49.5240 | 1.1302 | – | – | – |
| 3 | – | – | 31.1136 | 0.7324 | – | 20570112 | – |
| 4 | – | – | 10.6216 | 1.0164 | – | 19795968 | – |
| 5 | – | – | 43.8371 | 0.9962 | – | – | – |
| 6 | – | – | 20.0443 | 0.7430 | – | 21299200 | – |
| 7 | – | – | 26.3909 | 0.9660 | – | 13127680 | – |
| 8 | – | – | 30.8029 | 0.6685 | – | 25051136 | – |
| 9 | – | – | 10.1917 | 0.7197 | – | 19615744 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
