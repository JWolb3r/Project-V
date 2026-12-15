# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 4 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 6 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 7 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90575 | 0.91228 |
| 8 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 9 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.01947 | -0.01754 |
| 3 | – | 1 | paired | -0.00957 | -0.00877 |
| 4 | – | 1 | paired | -0.07637 | -0.07018 |
| 6 | – | 5 | paired | -0.00957 | -0.00877 |
| 7 | – | 5 | paired | -0.08477 | -0.07895 |
| 9 | – | 8 | paired | -0.04726 | -0.04386 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02213 | -0.02047 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06021 | -0.05556 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0037 | 0.0020 | – | – | – |
| 2 | – | – | 0.0394 | 0.0037 | – | 20480 | – |
| 3 | – | – | 0.0321 | 0.0027 | – | 16384 | – |
| 4 | – | – | 0.0297 | 0.0040 | – | 24576 | – |
| 5 | – | – | 0.0045 | 0.0018 | – | – | – |
| 6 | – | – | 0.0227 | 0.0029 | – | 20480 | – |
| 7 | – | – | 0.0282 | 0.0033 | – | 290816 | – |
| 8 | – | – | 0.0042 | 0.0024 | – | – | – |
| 9 | – | – | 0.0234 | 0.0029 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
