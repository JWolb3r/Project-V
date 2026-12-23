# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.06936 | 0.33518 |
| 2 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15045 | 0.51943 |
| 3 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.07211 | 0.33475 |
| 4 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.16152 | 0.51453 |
| 5 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35033 | 0.71617 |
| 6 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35321 | 0.71891 |
| 7 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 8 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.06686 | 0.33452 |
| 9 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 10 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.06563 | 0.33437 |
| 11 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 12 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34634 | 0.71271 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 11 | paired | -0.27934 | -0.38476 |
| 2 | – | 11 | paired | -0.19825 | -0.20051 |
| 3 | – | 9 | paired | -0.27733 | -0.38290 |
| 4 | – | 7 | paired | -0.18630 | -0.20281 |
| 5 | – | 9 | paired | +0.00089 | -0.00148 |
| 6 | – | 11 | paired | +0.00451 | -0.00103 |
| 8 | – | 7 | paired | -0.28097 | -0.38283 |
| 10 | – | 9 | paired | -0.28382 | -0.38328 |
| 12 | – | 7 | paired | -0.00149 | -0.00464 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09360 | -0.12965 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15944 | -0.19494 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.24766 | -0.32349 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.4671 | 1.4145 | – | 3260416 | – |
| 2 | – | – | 14.0325 | 1.4352 | – | 25444352 | – |
| 3 | – | – | 3.7436 | 1.3773 | – | 4874240 | – |
| 4 | – | – | 16.1651 | 1.5723 | – | 4456448 | – |
| 5 | – | – | 22.4409 | 1.6782 | – | 26083328 | – |
| 6 | – | – | 19.6526 | 1.7370 | – | 4624384 | – |
| 7 | – | – | 47.0752 | 1.8781 | – | – | – |
| 8 | – | – | 5.7847 | 1.1267 | – | 24453120 | – |
| 9 | – | – | 49.4674 | 1.8731 | – | – | – |
| 10 | – | – | 5.7427 | 1.5785 | – | 4141056 | – |
| 11 | – | – | 41.9748 | 1.8032 | – | – | – |
| 12 | – | – | 16.3553 | 1.9956 | – | 3809280 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
