# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 2 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35340 | 0.55973 |
| 3 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 4 | diabetes-130-us-hospitals | logistic | 42 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38498 | 0.58103 |
| 5 | diabetes-130-us-hospitals | logistic | 456 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37204 | 0.57707 |
| 6 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.33804 | 0.55510 |
| 7 | diabetes-130-us-hospitals | logistic | 123 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38362 | 0.58235 |
| 8 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |
| 9 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.34051 | 0.55644 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.04547 | -0.02586 |
| 4 | – | 3 | paired | -0.01460 | -0.00436 |
| 5 | – | 8 | paired | -0.02683 | -0.00852 |
| 6 | – | 3 | paired | -0.06154 | -0.03029 |
| 7 | – | 1 | paired | -0.01610 | -0.00158 |
| 9 | – | 1 | paired | -0.05921 | -0.02749 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05541 | -0.02788 |
| logistic | party_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01918 | -0.00482 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 105.7946 | 0.8447 | – | – | – |
| 2 | – | – | 36.3594 | 0.7537 | – | 93995008 | – |
| 3 | – | – | 132.7773 | 0.8400 | – | – | – |
| 4 | – | – | 36.4512 | 0.5972 | – | 11501568 | – |
| 5 | – | – | 36.0381 | 0.5595 | – | 15286272 | – |
| 6 | – | – | 32.9757 | 0.7250 | – | 101298176 | – |
| 7 | – | – | 39.5172 | 0.7442 | – | 13815808 | – |
| 8 | – | – | 115.6667 | 0.6180 | – | – | – |
| 9 | – | – | 32.9467 | 0.7411 | – | 96174080 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
