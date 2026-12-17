# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.07393 | 0.34207 |
| 2 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35122 | 0.71654 |
| 3 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 4 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.07620 | 0.34196 |
| 5 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.07491 | 0.34220 |
| 6 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 7 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 8 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34882 | 0.71939 |
| 9 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34791 | 0.71695 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.27389 | -0.37527 |
| 2 | – | 6 | paired | +0.00178 | -0.00111 |
| 4 | – | 6 | paired | -0.27324 | -0.37569 |
| 5 | – | 7 | paired | -0.27380 | -0.37774 |
| 8 | – | 7 | paired | +0.00012 | -0.00055 |
| 9 | – | 3 | paired | +0.00009 | -0.00039 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09066 | -0.12565 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.18232 | -0.25127 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.1005 | 1.6326 | – | 5328896 | – |
| 2 | – | – | 23.6060 | 1.7191 | – | 5812224 | – |
| 3 | – | – | 46.1145 | 2.0372 | – | – | – |
| 4 | – | – | 9.4565 | 1.6131 | – | 23900160 | – |
| 5 | – | – | 7.4245 | 1.3761 | – | 25718784 | – |
| 6 | – | – | 44.8213 | 1.8192 | – | – | – |
| 7 | – | – | 47.7311 | 1.7807 | – | – | – |
| 8 | – | – | 24.9285 | 1.4609 | – | 4276224 | – |
| 9 | – | – | 27.6292 | 1.9581 | – | 24354816 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
