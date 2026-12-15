# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.26113 | 0.52155 |
| 2 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 3 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 4 | forest-cover-type | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.19382 | 0.50983 |
| 5 | forest-cover-type | logistic | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.41231 | 0.68941 |
| 6 | forest-cover-type | logistic | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.28126 | 0.54964 |
| 7 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 8 | forest-cover-type | logistic | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.36477 | 0.61220 |
| 9 | forest-cover-type | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.28633 | 0.57645 |
| 10 | forest-cover-type | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.40935 | 0.69380 |
| 11 | forest-cover-type | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.23619 | 0.56481 |
| 12 | forest-cover-type | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.42351 | 0.69888 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.27408 | -0.20299 |
| 4 | – | 7 | paired | -0.33620 | -0.21653 |
| 5 | – | 3 | paired | -0.12290 | -0.03514 |
| 6 | – | 2 | paired | -0.25537 | -0.17444 |
| 8 | – | 7 | paired | -0.16526 | -0.11417 |
| 9 | – | 3 | paired | -0.24888 | -0.14809 |
| 10 | – | 2 | paired | -0.12728 | -0.03028 |
| 11 | – | 2 | paired | -0.30044 | -0.15927 |
| 12 | – | 7 | paired | -0.10652 | -0.02749 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.29517 | -0.17463 |
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16929 | -0.08692 |
| logistic | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18118 | -0.10792 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 12.6063 | 1.2606 | – | 13176832 | – |
| 2 | – | – | 50.3341 | 0.9601 | – | – | – |
| 3 | – | – | 50.1592 | 0.9519 | – | – | – |
| 4 | – | – | 10.4160 | 1.1294 | – | 12824576 | – |
| 5 | – | – | 16.2255 | 0.7685 | – | 18386944 | – |
| 6 | – | – | 15.6802 | 0.8539 | – | 25034752 | – |
| 7 | – | – | 43.3760 | 1.0116 | – | – | – |
| 8 | – | – | 14.8802 | 0.7901 | – | 26161152 | – |
| 9 | – | – | 13.6116 | 0.6911 | – | 12763136 | – |
| 10 | – | – | 18.6729 | 0.7094 | – | 14147584 | – |
| 11 | – | – | 14.7734 | 1.0571 | – | 19517440 | – |
| 12 | – | – | 12.9218 | 0.8765 | – | 15015936 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
