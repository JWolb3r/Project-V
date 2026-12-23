# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.18583 | 0.56248 |
| 2 | unsw-nb15-multiclass | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28142 | 0.63643 |
| 3 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26626 | 0.62156 |
| 4 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26248 | 0.65339 |
| 5 | unsw-nb15-multiclass | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29314 | 0.65654 |
| 6 | unsw-nb15-multiclass | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.27394 | 0.64553 |
| 7 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 8 | unsw-nb15-multiclass | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28495 | 0.66697 |
| 9 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26873 | 0.65921 |
| 10 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 11 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 12 | unsw-nb15-multiclass | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29559 | 0.67708 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 10 | paired | -0.16361 | -0.15517 |
| 2 | – | 7 | paired | -0.06640 | -0.08092 |
| 3 | – | 11 | paired | -0.08245 | -0.09838 |
| 4 | – | 7 | paired | -0.08534 | -0.06396 |
| 5 | – | 10 | paired | -0.05630 | -0.06110 |
| 6 | – | 11 | paired | -0.07476 | -0.07441 |
| 8 | – | 11 | paired | -0.06375 | -0.05297 |
| 9 | – | 10 | paired | -0.08071 | -0.05843 |
| 12 | – | 7 | paired | -0.05224 | -0.04026 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09687 | -0.08995 |
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06215 | -0.06500 |
| logistic | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08283 | -0.07359 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.8580 | 1.4932 | – | 4456448 | – |
| 2 | – | – | 13.8878 | 1.4519 | – | 3411968 | – |
| 3 | – | – | 10.9726 | 1.3247 | – | 25497600 | – |
| 4 | – | – | 16.8342 | 1.7250 | – | 23650304 | – |
| 5 | – | – | 13.0703 | 1.4026 | – | 3428352 | – |
| 6 | – | – | 11.9368 | 1.6432 | – | 5054464 | – |
| 7 | – | – | 47.3891 | 1.7695 | – | – | – |
| 8 | – | – | 17.4180 | 1.9688 | – | 4407296 | – |
| 9 | – | – | 16.7040 | 1.6171 | – | 25788416 | – |
| 10 | – | – | 50.1023 | 2.1182 | – | – | – |
| 11 | – | – | 42.7916 | 1.7993 | – | – | – |
| 12 | – | – | 13.5565 | 1.6156 | – | 3973120 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
