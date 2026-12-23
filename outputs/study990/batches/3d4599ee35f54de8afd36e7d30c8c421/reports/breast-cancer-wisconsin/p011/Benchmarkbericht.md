# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 3 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 4 | breast-cancer-wisconsin | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 6 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 7 | breast-cancer-wisconsin | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 8 | breast-cancer-wisconsin | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 9 | breast-cancer-wisconsin | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 10 | breast-cancer-wisconsin | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 11 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 12 | breast-cancer-wisconsin | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97186 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | – | 3 | paired | -0.04726 | -0.04386 |
| 5 | – | 3 | paired | -0.04875 | -0.04386 |
| 6 | – | 2 | paired | -0.00957 | -0.00877 |
| 7 | – | 2 | paired | -0.03895 | -0.03509 |
| 8 | – | 1 | paired | -0.03828 | -0.03509 |
| 9 | – | 3 | paired | -0.03697 | -0.03509 |
| 10 | – | 2 | paired | -0.01925 | -0.01754 |
| 11 | – | 1 | paired | -0.00957 | -0.00877 |
| 12 | – | 1 | paired | -0.00929 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03493 | -0.03216 |
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02840 | -0.02632 |
| logistic | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02263 | -0.02047 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0046 | 0.0023 | – | – | – |
| 2 | – | – | 0.0058 | 0.0023 | – | – | – |
| 3 | – | – | 0.0048 | 0.0023 | – | – | – |
| 4 | – | – | 0.0443 | 0.0031 | – | 16384 | – |
| 5 | – | – | 0.0383 | 0.0029 | – | 20480 | – |
| 6 | – | – | 0.0338 | 0.0034 | – | 290816 | – |
| 7 | – | – | 0.0395 | 0.0030 | – | 16384 | – |
| 8 | – | – | 0.0297 | 0.0032 | – | 16384 | – |
| 9 | – | – | 0.0327 | 0.0032 | – | 16384 | – |
| 10 | – | – | 0.0342 | 0.0032 | – | 20480 | – |
| 11 | – | – | 0.0434 | 0.0032 | – | 28672 | – |
| 12 | – | – | 0.0303 | 0.0031 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
