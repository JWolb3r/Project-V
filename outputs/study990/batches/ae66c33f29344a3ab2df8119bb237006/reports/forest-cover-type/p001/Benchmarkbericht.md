# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.46319 | 0.70573 |
| 3 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 4 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 5 | forest-cover-type | logistic | 456 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.44586 | 0.68983 |
| 6 | forest-cover-type | logistic | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.41930 | 0.62535 |
| 7 | forest-cover-type | logistic | 42 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.34392 | 0.58737 |
| 8 | forest-cover-type | logistic | 123 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32050 | 0.59969 |
| 9 | forest-cover-type | logistic | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.46323 | 0.70208 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.06683 | -0.02064 |
| 5 | – | 3 | paired | -0.08935 | -0.03472 |
| 6 | – | 3 | paired | -0.11591 | -0.09920 |
| 7 | – | 1 | paired | -0.19270 | -0.13672 |
| 8 | – | 4 | paired | -0.20953 | -0.12667 |
| 9 | – | 1 | paired | -0.07340 | -0.02200 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.16386 | -0.09937 |
| logistic | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08538 | -0.04728 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 48.0424 | 0.9427 | – | – | – |
| 2 | – | – | 24.0412 | 0.7806 | – | 26296320 | – |
| 3 | – | – | 50.9689 | 1.0375 | – | – | – |
| 4 | – | – | 45.5702 | 0.8208 | – | – | – |
| 5 | – | – | 16.4296 | 0.7937 | – | 13484032 | – |
| 6 | – | – | 24.5633 | 1.2185 | – | 19099648 | – |
| 7 | – | – | 21.0047 | 0.6634 | – | 18665472 | – |
| 8 | – | – | 28.3011 | 0.8376 | – | 14299136 | – |
| 9 | – | – | 20.5186 | 0.7916 | – | 25694208 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
