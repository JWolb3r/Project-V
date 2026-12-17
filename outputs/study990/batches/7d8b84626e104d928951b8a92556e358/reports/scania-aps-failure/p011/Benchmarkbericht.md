# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.81862 | 0.98606 |
| 2 | scania-aps-failure | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.81589 | 0.98587 |
| 3 | scania-aps-failure | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.81236 | 0.98587 |
| 4 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 5 | scania-aps-failure | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84439 | 0.98787 |
| 6 | scania-aps-failure | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84575 | 0.98750 |
| 7 | scania-aps-failure | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.82675 | 0.98650 |
| 8 | scania-aps-failure | logistic | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.82729 | 0.98675 |
| 9 | scania-aps-failure | logistic | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83095 | 0.98662 |
| 10 | scania-aps-failure | logistic | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86206 | 0.98894 |
| 11 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 12 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 11 | paired | -0.06618 | -0.00419 |
| 2 | – | 12 | paired | -0.06265 | -0.00388 |
| 3 | – | 12 | paired | -0.06618 | -0.00388 |
| 5 | – | 11 | paired | -0.04040 | -0.00238 |
| 6 | – | 4 | paired | -0.03140 | -0.00225 |
| 7 | – | 4 | paired | -0.05040 | -0.00325 |
| 8 | – | 4 | paired | -0.04985 | -0.00300 |
| 9 | – | 11 | paired | -0.05384 | -0.00362 |
| 10 | – | 12 | paired | -0.01648 | -0.00081 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05115 | -0.00317 |
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05458 | -0.00344 |
| logistic | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04006 | -0.00248 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9360 | 0.1877 | – | 4501504 | – |
| 2 | – | – | 0.6095 | 0.1349 | – | 5967872 | – |
| 3 | – | – | 1.2971 | 0.2632 | – | 5115904 | – |
| 4 | – | – | 6.0081 | 0.2051 | – | – | – |
| 5 | – | – | 0.6342 | 0.1392 | – | 3588096 | – |
| 6 | – | – | 0.9717 | 0.1289 | – | 3858432 | – |
| 7 | – | – | 0.8217 | 0.1837 | – | 4001792 | – |
| 8 | – | – | 1.2574 | 0.1199 | – | 24588288 | – |
| 9 | – | – | 0.8642 | 0.2679 | – | 24793088 | – |
| 10 | – | – | 0.7147 | 0.1290 | – | 23216128 | – |
| 11 | – | – | 4.4947 | 0.2679 | – | – | – |
| 12 | – | – | 4.9496 | 0.2739 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
