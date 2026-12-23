# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 2 | bank-marketing | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 3 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 4 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 5 | bank-marketing | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.50870 | 0.88289 |
| 6 | bank-marketing | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49900 | 0.88300 |
| 7 | bank-marketing | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48842 | 0.88212 |
| 8 | bank-marketing | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59770 | 0.89196 |
| 9 | bank-marketing | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 10 | bank-marketing | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60975 | 0.89152 |
| 11 | bank-marketing | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 12 | bank-marketing | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61368 | 0.89174 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.12127 | -0.00586 |
| 5 | – | 4 | paired | -0.09599 | -0.00796 |
| 6 | – | 3 | paired | -0.09120 | -0.00586 |
| 7 | – | 1 | paired | -0.11787 | -0.00874 |
| 8 | – | 4 | paired | -0.00699 | +0.00111 |
| 9 | – | 1 | paired | -0.13736 | -0.00785 |
| 10 | – | 3 | paired | +0.01954 | +0.00265 |
| 11 | – | 4 | paired | -0.13575 | -0.00785 |
| 12 | – | 1 | paired | +0.00738 | +0.00088 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13146 | -0.00719 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07202 | -0.00450 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02302 | -0.00147 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3595 | 0.0675 | – | – | – |
| 2 | – | – | 0.1056 | 0.0339 | – | 6057984 | – |
| 3 | – | – | 0.3388 | 0.0713 | – | – | – |
| 4 | – | – | 0.3304 | 0.0649 | – | – | – |
| 5 | – | – | 0.0868 | 0.0341 | – | 1007616 | – |
| 6 | – | – | 0.0900 | 0.0344 | – | 1552384 | – |
| 7 | – | – | 0.0882 | 0.0340 | – | 233472 | – |
| 8 | – | – | 0.0983 | 0.0318 | – | 225280 | – |
| 9 | – | – | 0.0820 | 0.0306 | – | 6426624 | – |
| 10 | – | – | 0.0890 | 0.0353 | – | 684032 | – |
| 11 | – | – | 0.1413 | 0.0302 | – | 6221824 | – |
| 12 | – | – | 0.1169 | 0.0350 | – | 114688 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
