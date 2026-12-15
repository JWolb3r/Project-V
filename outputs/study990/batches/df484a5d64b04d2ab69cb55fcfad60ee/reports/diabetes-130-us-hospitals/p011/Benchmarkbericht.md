# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35682 | 0.57021 |
| 2 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 3 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34520 | 0.56128 |
| 4 | diabetes-130-us-hospitals | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32536 | 0.54835 |
| 5 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36179 | 0.57377 |
| 6 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 7 | diabetes-130-us-hospitals | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35755 | 0.57095 |
| 8 | diabetes-130-us-hospitals | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30742 | 0.54435 |
| 9 | diabetes-130-us-hospitals | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32980 | 0.55254 |
| 10 | diabetes-130-us-hospitals | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32742 | 0.55623 |
| 11 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32059 | 0.55358 |
| 12 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.04290 | -0.01372 |
| 3 | – | 2 | paired | -0.05453 | -0.02265 |
| 4 | – | 6 | paired | -0.07423 | -0.03704 |
| 5 | – | 12 | paired | -0.03708 | -0.01182 |
| 7 | – | 6 | paired | -0.04203 | -0.01444 |
| 8 | – | 2 | paired | -0.09231 | -0.03958 |
| 9 | – | 12 | paired | -0.06907 | -0.03306 |
| 10 | – | 12 | paired | -0.07145 | -0.02936 |
| 11 | – | 6 | paired | -0.07900 | -0.03181 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06207 | -0.02794 |
| logistic | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05687 | -0.02209 |
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06860 | -0.02779 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 23.1644 | 0.8194 | – | 14520320 | – |
| 2 | – | – | 106.2544 | 0.7732 | – | – | – |
| 3 | – | – | 19.2333 | 0.5573 | – | 90746880 | – |
| 4 | – | – | 22.0776 | 0.8942 | – | 12992512 | – |
| 5 | – | – | 18.1548 | 0.6394 | – | 93691904 | – |
| 6 | – | – | 136.7251 | 0.6631 | – | – | – |
| 7 | – | – | 13.4083 | 0.6455 | – | 11968512 | – |
| 8 | – | – | 16.6087 | 0.7566 | – | 12816384 | – |
| 9 | – | – | 15.5843 | 0.5663 | – | 14880768 | – |
| 10 | – | – | 23.0885 | 0.5509 | – | 14028800 | – |
| 11 | – | – | 18.4633 | 0.5753 | – | 100765696 | – |
| 12 | – | – | 116.3396 | 0.9478 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
