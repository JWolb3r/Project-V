# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 3 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81599 | 0.83333 |
| 4 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 5 | breast-cancer-wisconsin | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91559 | 0.92105 |
| 6 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 7 | breast-cancer-wisconsin | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 9 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 10 | breast-cancer-wisconsin | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 11 | breast-cancer-wisconsin | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92597 | 0.92982 |
| 12 | breast-cancer-wisconsin | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 13 | breast-cancer-wisconsin | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 14 | breast-cancer-wisconsin | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91284 | 0.92105 |
| 15 | breast-cancer-wisconsin | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 16 | breast-cancer-wisconsin | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90665 | 0.91228 |
| 17 | breast-cancer-wisconsin | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 18 | breast-cancer-wisconsin | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.05564 | -0.05263 |
| 3 | – | 1 | paired | -0.16516 | -0.14912 |
| 5 | – | 6 | paired | -0.06537 | -0.06140 |
| 7 | – | 4 | paired | -0.01925 | -0.01754 |
| 8 | – | 1 | paired | -0.05733 | -0.05263 |
| 9 | – | 4 | paired | -0.03840 | -0.03509 |
| 10 | – | 6 | paired | -0.06712 | -0.06140 |
| 11 | – | 1 | paired | -0.05518 | -0.05263 |
| 12 | – | 4 | paired | -0.04766 | -0.04386 |
| 13 | – | 4 | paired | -0.01925 | -0.01754 |
| 14 | – | 4 | paired | -0.07769 | -0.07018 |
| 15 | – | 6 | paired | -0.06621 | -0.06140 |
| 16 | – | 1 | paired | -0.07450 | -0.07018 |
| 17 | – | 1 | paired | -0.01885 | -0.01754 |
| 18 | – | 6 | paired | -0.02883 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05397 | -0.04971 |
| logistic | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08640 | -0.07895 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04086 | -0.03801 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04790 | -0.04386 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05635 | -0.05263 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0046 | 0.0024 | – | – | – |
| 2 | – | – | 0.0353 | 0.0032 | – | 20480 | – |
| 3 | – | – | 0.0281 | 0.0030 | – | 20480 | – |
| 4 | – | – | 0.0057 | 0.0024 | – | – | – |
| 5 | – | – | 0.0248 | 0.0030 | – | 16384 | – |
| 6 | – | – | 0.0045 | 0.0021 | – | – | – |
| 7 | – | – | 0.0242 | 0.0032 | – | 16384 | – |
| 8 | – | – | 0.0313 | 0.0031 | – | 16384 | – |
| 9 | – | – | 0.0318 | 0.0031 | – | 266240 | – |
| 10 | – | – | 0.0403 | 0.0032 | – | 16384 | – |
| 11 | – | – | 0.0354 | 0.0030 | – | 16384 | – |
| 12 | – | – | 0.0342 | 0.0032 | – | 24576 | – |
| 13 | – | – | 0.0311 | 0.0029 | – | 20480 | – |
| 14 | – | – | 0.0281 | 0.0030 | – | 16384 | – |
| 15 | – | – | 0.0370 | 0.0032 | – | 16384 | – |
| 16 | – | – | 0.0339 | 0.0030 | – | 16384 | – |
| 17 | – | – | 0.0246 | 0.0031 | – | 57344 | – |
| 18 | – | – | 0.0336 | 0.0030 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
