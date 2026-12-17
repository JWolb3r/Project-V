# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 2 | unsw-nb15-binary | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71922 | 0.72651 |
| 3 | unsw-nb15-binary | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78370 | 0.80260 |
| 4 | unsw-nb15-binary | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59982 | 0.70119 |
| 5 | unsw-nb15-binary | logistic | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80100 | 0.81750 |
| 6 | unsw-nb15-binary | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.67012 | 0.68621 |
| 7 | unsw-nb15-binary | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.74199 | 0.74776 |
| 8 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 9 | unsw-nb15-binary | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82421 | 0.83572 |
| 10 | unsw-nb15-binary | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71276 | 0.72380 |
| 11 | unsw-nb15-binary | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.76202 | 0.76922 |
| 12 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 13 | unsw-nb15-binary | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.75667 | 0.76774 |
| 14 | unsw-nb15-binary | logistic | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79736 | 0.81333 |
| 15 | unsw-nb15-binary | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.74522 | 0.76724 |
| 16 | unsw-nb15-binary | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.75030 | 0.75674 |
| 17 | unsw-nb15-binary | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69334 | 0.70372 |
| 18 | unsw-nb15-binary | logistic | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.76520 | 0.80849 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.14818 | -0.15013 |
| 3 | – | 8 | paired | -0.08408 | -0.07436 |
| 4 | – | 12 | paired | -0.26778 | -0.17558 |
| 5 | – | 8 | paired | -0.06678 | -0.05946 |
| 6 | – | 8 | paired | -0.19766 | -0.19075 |
| 7 | – | 8 | paired | -0.12579 | -0.12920 |
| 9 | – | 1 | paired | -0.04318 | -0.04092 |
| 10 | – | 12 | paired | -0.15484 | -0.15298 |
| 11 | – | 12 | paired | -0.10557 | -0.10756 |
| 13 | – | 8 | paired | -0.11111 | -0.10922 |
| 14 | – | 12 | paired | -0.07023 | -0.06345 |
| 15 | – | 1 | paired | -0.12218 | -0.10940 |
| 16 | – | 1 | paired | -0.11710 | -0.11990 |
| 17 | – | 12 | paired | -0.17425 | -0.17306 |
| 18 | – | 1 | paired | -0.10219 | -0.06815 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17191 | -0.13806 |
| logistic | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07974 | -0.06369 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13836 | -0.13491 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13804 | -0.13744 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10225 | -0.10061 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 11.9671 | 2.2233 | – | – | – |
| 2 | – | – | 0.5056 | 0.5572 | – | 4304896 | – |
| 3 | – | – | 0.9130 | 0.6475 | – | 3788800 | – |
| 4 | – | – | 0.2815 | 0.4783 | – | 3776512 | – |
| 5 | – | – | 0.3656 | 0.5306 | – | 25579520 | – |
| 6 | – | – | 2.4686 | 1.2948 | – | 4317184 | – |
| 7 | – | – | 0.4351 | 0.8528 | – | 3371008 | – |
| 8 | – | – | 8.9134 | 1.5990 | – | – | – |
| 9 | – | – | 3.1169 | 1.4751 | – | 3784704 | – |
| 10 | – | – | 0.2295 | 0.6040 | – | 4005888 | – |
| 11 | – | – | 2.9933 | 2.0202 | – | 3710976 | – |
| 12 | – | – | 13.2704 | 1.5558 | – | – | – |
| 13 | – | – | 0.2177 | 0.5655 | – | 4702208 | – |
| 14 | – | – | 0.3601 | 0.7381 | – | 25239552 | – |
| 15 | – | – | 0.4290 | 0.5880 | – | 4435968 | – |
| 16 | – | – | 0.5495 | 0.7717 | – | 3059712 | – |
| 17 | – | – | 0.5477 | 0.5190 | – | 4542464 | – |
| 18 | – | – | 0.3369 | 0.4851 | – | 26525696 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
