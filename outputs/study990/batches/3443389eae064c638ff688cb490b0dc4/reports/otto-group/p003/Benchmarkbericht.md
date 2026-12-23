# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50843 | 0.63348 |
| 3 | otto-group | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41442 | 0.60488 |
| 4 | otto-group | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46594 | 0.56981 |
| 5 | otto-group | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50432 | 0.64730 |
| 6 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 7 | otto-group | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.54209 | 0.68132 |
| 8 | otto-group | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.54828 | 0.66532 |
| 9 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.19128 | -0.13130 |
| 3 | – | 1 | paired | -0.28544 | -0.16217 |
| 4 | – | 9 | paired | -0.22935 | -0.19473 |
| 5 | – | 6 | paired | -0.19539 | -0.11749 |
| 7 | – | 9 | paired | -0.15321 | -0.08323 |
| 8 | – | 1 | paired | -0.15158 | -0.10173 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.20998 | -0.12557 |
| logistic | party_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.19211 | -0.13798 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.2913 | 0.1638 | – | – | – |
| 2 | – | – | 2.7376 | 0.0876 | – | 13418496 | – |
| 3 | – | – | 2.6663 | 0.0858 | – | 12197888 | – |
| 4 | – | – | 2.5567 | 0.0919 | – | 2056192 | – |
| 5 | – | – | 3.5742 | 0.1925 | – | 3788800 | – |
| 6 | – | – | 5.6007 | 0.2150 | – | – | – |
| 7 | – | – | 3.6208 | 0.0922 | – | 10928128 | – |
| 8 | – | – | 3.6026 | 0.0897 | – | 3379200 | – |
| 9 | – | – | 6.4493 | 0.1383 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
