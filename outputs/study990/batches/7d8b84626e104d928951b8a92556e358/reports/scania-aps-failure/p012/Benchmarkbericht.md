# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84439 | 0.98787 |
| 2 | scania-aps-failure | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81862 | 0.98606 |
| 3 | scania-aps-failure | logistic | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82729 | 0.98675 |
| 4 | scania-aps-failure | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81589 | 0.98587 |
| 5 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 6 | scania-aps-failure | logistic | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83095 | 0.98662 |
| 7 | scania-aps-failure | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84575 | 0.98750 |
| 8 | scania-aps-failure | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81236 | 0.98587 |
| 9 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 10 | scania-aps-failure | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82675 | 0.98650 |
| 11 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 12 | scania-aps-failure | logistic | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86206 | 0.98894 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.04040 | -0.00238 |
| 2 | – | 9 | paired | -0.06618 | -0.00419 |
| 3 | – | 5 | paired | -0.04985 | -0.00300 |
| 4 | – | 11 | paired | -0.06265 | -0.00388 |
| 6 | – | 9 | paired | -0.05384 | -0.00362 |
| 7 | – | 5 | paired | -0.03140 | -0.00225 |
| 8 | – | 11 | paired | -0.06618 | -0.00388 |
| 10 | – | 5 | paired | -0.05040 | -0.00325 |
| 12 | – | 11 | paired | -0.01648 | -0.00081 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04006 | -0.00248 |
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05458 | -0.00344 |
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05115 | -0.00317 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5727 | 0.1054 | – | 4976640 | – |
| 2 | – | – | 0.5712 | 0.1339 | – | 5898240 | – |
| 3 | – | – | 0.6817 | 0.0851 | – | 24354816 | – |
| 4 | – | – | 0.6532 | 0.0996 | – | 4919296 | – |
| 5 | – | – | 4.4124 | 0.2700 | – | – | – |
| 6 | – | – | 0.5025 | 0.0968 | – | 23842816 | – |
| 7 | – | – | 0.5092 | 0.0924 | – | 3805184 | – |
| 8 | – | – | 1.1091 | 0.1067 | – | 4562944 | – |
| 9 | – | – | 3.8735 | 0.2565 | – | – | – |
| 10 | – | – | 0.4174 | 0.0942 | – | 4194304 | – |
| 11 | – | – | 3.5720 | 0.2527 | – | – | – |
| 12 | – | – | 0.5196 | 0.1129 | – | 23810048 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
