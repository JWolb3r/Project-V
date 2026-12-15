# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37452 | 0.58035 |
| 2 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 3 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38232 | 0.58373 |
| 4 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26141 | 0.54022 |
| 5 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 6 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.28401 | 0.54528 |
| 7 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37043 | 0.57796 |
| 8 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32851 | 0.55609 |
| 9 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.28281 | 0.54520 |
| 10 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.31834 | 0.55599 |
| 11 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.29911 | 0.54345 |
| 12 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.02507 | -0.00504 |
| 3 | – | 2 | paired | -0.01740 | -0.00020 |
| 4 | – | 5 | paired | -0.13818 | -0.04517 |
| 6 | – | 2 | paired | -0.11571 | -0.03865 |
| 7 | – | 12 | paired | -0.02844 | -0.00764 |
| 8 | – | 12 | paired | -0.07036 | -0.02951 |
| 9 | – | 12 | paired | -0.11606 | -0.04040 |
| 10 | – | 2 | paired | -0.08138 | -0.02794 |
| 11 | – | 5 | paired | -0.10048 | -0.04194 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06275 | -0.02388 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12332 | -0.04140 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04496 | -0.01354 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 21.0353 | 0.8845 | – | 28585984 | – |
| 2 | – | – | 103.6905 | 0.7977 | – | – | – |
| 3 | – | – | 17.2040 | 0.5335 | – | 28798976 | – |
| 4 | – | – | 13.3651 | 0.7218 | – | 104071168 | – |
| 5 | – | – | 134.5884 | 0.6563 | – | – | – |
| 6 | – | – | 17.9410 | 0.7058 | – | 93863936 | – |
| 7 | – | – | 15.4761 | 0.4748 | – | 30556160 | – |
| 8 | – | – | 16.9793 | 0.6937 | – | 29585408 | – |
| 9 | – | – | 24.3852 | 0.7453 | – | 95182848 | – |
| 10 | – | – | 22.4994 | 0.7571 | – | 29462528 | – |
| 11 | – | – | 20.0404 | 0.5908 | – | 28823552 | – |
| 12 | – | – | 119.4010 | 1.0143 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
