# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79662 | 0.81579 |
| 3 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 4 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69551 | 0.73684 |
| 5 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89777 | 0.90351 |
| 7 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74812 | 0.78070 |
| 8 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.85639 | 0.86842 |
| 10 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 11 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82237 | 0.84211 |
| 12 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 13 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87807 | 0.88596 |
| 14 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86669 | 0.87719 |
| 15 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86806 | 0.87719 |
| 16 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.85639 | 0.86842 |
| 17 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87410 | 0.88596 |
| 18 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.19391 | -0.17544 |
| 4 | – | 3 | paired | -0.29501 | -0.25439 |
| 6 | – | 1 | paired | -0.08338 | -0.07895 |
| 7 | – | 1 | paired | -0.23303 | -0.20175 |
| 8 | – | 3 | paired | -0.04899 | -0.04386 |
| 9 | – | 5 | paired | -0.12457 | -0.11404 |
| 10 | – | 5 | paired | -0.06712 | -0.06140 |
| 11 | – | 5 | paired | -0.15859 | -0.14035 |
| 12 | – | 3 | paired | -0.02904 | -0.02632 |
| 13 | – | 1 | paired | -0.10308 | -0.09649 |
| 14 | – | 5 | paired | -0.11427 | -0.10526 |
| 15 | – | 3 | paired | -0.12247 | -0.11404 |
| 16 | – | 1 | paired | -0.12476 | -0.11404 |
| 17 | – | 5 | paired | -0.10686 | -0.09649 |
| 18 | – | 1 | paired | -0.06640 | -0.06140 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06650 | -0.06140 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16832 | -0.14912 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06990 | -0.06433 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19517 | -0.17251 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12393 | -0.11404 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0072 | 0.0037 | – | – | – |
| 2 | – | – | 0.0292 | 0.0042 | – | 16384 | – |
| 3 | – | – | 0.0078 | 0.0034 | – | – | – |
| 4 | – | – | 0.0401 | 0.0047 | – | 20480 | – |
| 5 | – | – | 0.0063 | 0.0024 | – | – | – |
| 6 | – | – | 0.0362 | 0.0044 | – | 20480 | – |
| 7 | – | – | 0.0336 | 0.0044 | – | 16384 | – |
| 8 | – | – | 0.0490 | 0.0054 | – | 20480 | – |
| 9 | – | – | 0.0550 | 0.0031 | – | 20480 | – |
| 10 | – | – | 0.0364 | 0.0049 | – | 16384 | – |
| 11 | – | – | 0.0499 | 0.0044 | – | 20480 | – |
| 12 | – | – | 0.0365 | 0.0050 | – | 16384 | – |
| 13 | – | – | 0.0335 | 0.0042 | – | 16384 | – |
| 14 | – | – | 0.0484 | 0.0073 | – | 20480 | – |
| 15 | – | – | 0.0357 | 0.0039 | – | 303104 | – |
| 16 | – | – | 0.0340 | 0.0055 | – | 24576 | – |
| 17 | – | – | 0.0454 | 0.0050 | – | 16384 | – |
| 18 | – | – | 0.0333 | 0.0048 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
