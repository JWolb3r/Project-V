# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 3 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 4 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.95311 | 0.95614 |
| 5 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 7 | breast-cancer-wisconsin | logistic | 123 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | logistic | 42 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 9 | breast-cancer-wisconsin | logistic | 456 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.97186 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | – | 3 | paired | -0.02785 | -0.02632 |
| 5 | – | 2 | paired | -0.00957 | -0.00877 |
| 6 | – | 1 | paired | -0.00957 | -0.00877 |
| 7 | – | 3 | paired | -0.02883 | -0.02632 |
| 8 | – | 2 | paired | -0.00957 | -0.00877 |
| 9 | – | 1 | paired | -0.00929 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01590 | -0.01462 |
| logistic | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01566 | -0.01462 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0037 | 0.0018 | – | – | – |
| 2 | – | – | 0.0052 | 0.0024 | – | – | – |
| 3 | – | – | 0.0042 | 0.0021 | – | – | – |
| 4 | – | – | 0.0385 | 0.0031 | – | 20480 | – |
| 5 | – | – | 0.0250 | 0.0032 | – | 286720 | – |
| 6 | – | – | 0.0277 | 0.0036 | – | 24576 | – |
| 7 | – | – | 0.0265 | 0.0038 | – | 16384 | – |
| 8 | – | – | 0.0206 | 0.0034 | – | 20480 | – |
| 9 | – | – | 0.0309 | 0.0028 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
