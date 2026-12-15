# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37686 | 0.57849 |
| 2 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31561 | 0.54678 |
| 3 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 4 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.28617 | 0.54402 |
| 5 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.33861 | 0.55476 |
| 6 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38828 | 0.58441 |
| 7 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 8 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37078 | 0.57524 |
| 9 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.02273 | -0.00690 |
| 2 | – | 7 | paired | -0.08398 | -0.03861 |
| 4 | – | 9 | paired | -0.11270 | -0.04158 |
| 5 | – | 3 | paired | -0.06111 | -0.02917 |
| 6 | – | 9 | paired | -0.01059 | -0.00118 |
| 8 | – | 3 | paired | -0.02895 | -0.00869 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02076 | -0.00559 |
| logistic | party_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08593 | -0.03645 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 41.4463 | 1.1584 | – | 102531072 | – |
| 2 | – | – | 34.3067 | 0.5822 | – | 28393472 | – |
| 3 | – | – | 102.9429 | 0.8137 | – | – | – |
| 4 | – | – | 31.1292 | 0.6189 | – | 27537408 | – |
| 5 | – | – | 43.7965 | 0.8046 | – | 28135424 | – |
| 6 | – | – | 28.9925 | 0.8771 | – | 94822400 | – |
| 7 | – | – | 132.5947 | 0.5928 | – | – | – |
| 8 | – | – | 28.8494 | 0.8279 | – | 94523392 | – |
| 9 | – | – | 116.2750 | 0.6549 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
