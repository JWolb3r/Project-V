# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60855 | 0.89097 |
| 2 | bank-marketing | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47051 | 0.88201 |
| 3 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 4 | bank-marketing | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59687 | 0.89174 |
| 5 | bank-marketing | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46984 | 0.88289 |
| 6 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 7 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 8 | bank-marketing | logistic | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47084 | 0.88311 |
| 9 | bank-marketing | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46984 | 0.88289 |
| 10 | bank-marketing | logistic | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51271 | 0.88300 |
| 11 | bank-marketing | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 12 | bank-marketing | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47363 | 0.88311 |
| 13 | bank-marketing | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46968 | 0.88234 |
| 14 | bank-marketing | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 15 | bank-marketing | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50106 | 0.88223 |
| 16 | bank-marketing | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 17 | bank-marketing | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 18 | bank-marketing | logistic | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | +0.00226 | +0.00011 |
| 2 | – | 7 | paired | -0.13418 | -0.00885 |
| 4 | – | 7 | paired | -0.00781 | +0.00088 |
| 5 | – | 6 | paired | -0.12036 | -0.00597 |
| 8 | – | 3 | paired | -0.13545 | -0.00774 |
| 9 | – | 7 | paired | -0.13485 | -0.00796 |
| 10 | – | 7 | paired | -0.09198 | -0.00785 |
| 11 | – | 6 | paired | +0.02164 | +0.00265 |
| 12 | – | 3 | paired | -0.13266 | -0.00774 |
| 13 | – | 3 | paired | -0.13662 | -0.00851 |
| 14 | – | 3 | paired | -0.13736 | -0.00785 |
| 15 | – | 6 | paired | -0.08914 | -0.00663 |
| 16 | – | 7 | paired | -0.13575 | -0.00785 |
| 17 | – | 6 | paired | -0.12127 | -0.00586 |
| 18 | – | 6 | paired | -0.12127 | -0.00586 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08462 | -0.00457 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08725 | -0.00424 |
| logistic | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11623 | -0.00715 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12020 | -0.00770 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08330 | -0.00468 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0785 | 0.0288 | – | 1159168 | – |
| 2 | – | – | 0.0797 | 0.0420 | – | 401408 | – |
| 3 | – | – | 0.4066 | 0.0725 | – | – | – |
| 4 | – | – | 0.1048 | 0.0325 | – | 589824 | – |
| 5 | – | – | 0.1303 | 0.0603 | – | 1654784 | – |
| 6 | – | – | 0.3733 | 0.0835 | – | – | – |
| 7 | – | – | 0.2779 | 0.0804 | – | – | – |
| 8 | – | – | 0.1001 | 0.0503 | – | 6164480 | – |
| 9 | – | – | 0.0824 | 0.0272 | – | 1081344 | – |
| 10 | – | – | 0.1080 | 0.0313 | – | 5718016 | – |
| 11 | – | – | 0.0982 | 0.0404 | – | 1646592 | – |
| 12 | – | – | 0.1804 | 0.0433 | – | 1548288 | – |
| 13 | – | – | 0.0879 | 0.0482 | – | 1355776 | – |
| 14 | – | – | 0.1602 | 0.0428 | – | 593920 | – |
| 15 | – | – | 0.1778 | 0.0467 | – | 626688 | – |
| 16 | – | – | 0.0903 | 0.0269 | – | 1560576 | – |
| 17 | – | – | 0.0762 | 0.0375 | – | 86016 | – |
| 18 | – | – | 0.0998 | 0.0421 | – | 7012352 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
