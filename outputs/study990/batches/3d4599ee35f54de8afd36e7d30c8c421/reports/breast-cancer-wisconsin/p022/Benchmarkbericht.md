# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 3 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 4 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 5 | breast-cancer-wisconsin | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90665 | 0.91228 |
| 6 | breast-cancer-wisconsin | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 8 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 10 | breast-cancer-wisconsin | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91475 | 0.92105 |
| 11 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81599 | 0.83333 |
| 12 | breast-cancer-wisconsin | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91559 | 0.92105 |
| 13 | breast-cancer-wisconsin | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 14 | breast-cancer-wisconsin | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 15 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 16 | breast-cancer-wisconsin | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 17 | breast-cancer-wisconsin | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91284 | 0.92105 |
| 18 | breast-cancer-wisconsin | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92597 | 0.92982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.05733 | -0.05263 |
| 5 | – | 1 | paired | -0.07450 | -0.07018 |
| 6 | – | 3 | paired | -0.01925 | -0.01754 |
| 7 | – | 4 | paired | -0.06712 | -0.06140 |
| 8 | – | 3 | paired | -0.03840 | -0.03509 |
| 9 | – | 3 | paired | -0.01925 | -0.01754 |
| 10 | – | 4 | paired | -0.06621 | -0.06140 |
| 11 | – | 1 | paired | -0.16516 | -0.14912 |
| 12 | – | 4 | paired | -0.06537 | -0.06140 |
| 13 | – | 3 | paired | -0.04766 | -0.04386 |
| 14 | – | 1 | paired | -0.01885 | -0.01754 |
| 15 | – | 4 | paired | -0.05564 | -0.05263 |
| 16 | – | 4 | paired | -0.02883 | -0.02632 |
| 17 | – | 3 | paired | -0.07769 | -0.07018 |
| 18 | – | 1 | paired | -0.05518 | -0.05263 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08640 | -0.07895 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05635 | -0.05263 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04086 | -0.03801 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05397 | -0.04971 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04790 | -0.04386 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0046 | 0.0022 | – | – | – |
| 2 | – | – | 0.0342 | 0.0030 | – | 16384 | – |
| 3 | – | – | 0.0054 | 0.0034 | – | – | – |
| 4 | – | – | 0.0045 | 0.0023 | – | – | – |
| 5 | – | – | 0.0265 | 0.0030 | – | 16384 | – |
| 6 | – | – | 0.0468 | 0.0029 | – | 20480 | – |
| 7 | – | – | 0.0263 | 0.0030 | – | 16384 | – |
| 8 | – | – | 0.0339 | 0.0031 | – | 413696 | – |
| 9 | – | – | 0.0275 | 0.0030 | – | 16384 | – |
| 10 | – | – | 0.0307 | 0.0032 | – | 16384 | – |
| 11 | – | – | 0.0242 | 0.0033 | – | 24576 | – |
| 12 | – | – | 0.0297 | 0.0030 | – | 16384 | – |
| 13 | – | – | 0.0365 | 0.0031 | – | 16384 | – |
| 14 | – | – | 0.0533 | 0.0031 | – | 24576 | – |
| 15 | – | – | 0.0284 | 0.0030 | – | 20480 | – |
| 16 | – | – | 0.0343 | 0.0031 | – | 16384 | – |
| 17 | – | – | 0.0270 | 0.0029 | – | 16384 | – |
| 18 | – | – | 0.0287 | 0.0031 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
