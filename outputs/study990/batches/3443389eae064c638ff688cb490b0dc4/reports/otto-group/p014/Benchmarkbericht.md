# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.39738 | 0.54670 |
| 3 | otto-group | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47123 | 0.57119 |
| 4 | otto-group | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.39947 | 0.60084 |
| 5 | otto-group | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47839 | 0.59688 |
| 6 | otto-group | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41125 | 0.53321 |
| 7 | otto-group | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37302 | 0.58040 |
| 8 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 9 | otto-group | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.42991 | 0.55858 |
| 10 | otto-group | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36564 | 0.57216 |
| 11 | otto-group | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.43660 | 0.56892 |
| 12 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.30234 | -0.21808 |
| 3 | – | 8 | paired | -0.22848 | -0.19360 |
| 4 | – | 8 | paired | -0.30024 | -0.16395 |
| 5 | – | 12 | paired | -0.21690 | -0.16766 |
| 6 | – | 1 | paired | -0.28861 | -0.23384 |
| 7 | – | 1 | paired | -0.32684 | -0.18665 |
| 9 | – | 1 | paired | -0.26995 | -0.20847 |
| 10 | – | 12 | paired | -0.32965 | -0.19239 |
| 11 | – | 12 | paired | -0.25869 | -0.19562 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.31891 | -0.18100 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.23844 | -0.18991 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.28321 | -0.21585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.7733 | 0.1903 | – | – | – |
| 2 | – | – | 2.2142 | 0.2196 | – | 3391488 | – |
| 3 | – | – | 2.2606 | 0.1300 | – | 4083712 | – |
| 4 | – | – | 2.9397 | 0.0979 | – | 13844480 | – |
| 5 | – | – | 2.3950 | 0.2235 | – | 1232896 | – |
| 6 | – | – | 2.0382 | 0.1131 | – | 3440640 | – |
| 7 | – | – | 2.1027 | 0.1426 | – | 12300288 | – |
| 8 | – | – | 7.4331 | 0.1525 | – | – | – |
| 9 | – | – | 2.7975 | 0.1591 | – | 1622016 | – |
| 10 | – | – | 2.0909 | 0.1083 | – | 11333632 | – |
| 11 | – | – | 1.9183 | 0.1092 | – | 1196032 | – |
| 12 | – | – | 6.7996 | 0.3042 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
