# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19465 | 0.55312 |
| 2 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.16404 | 0.54137 |
| 3 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25991 | 0.69533 |
| 4 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25931 | 0.69545 |
| 5 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.18565 | 0.55843 |
| 6 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.15932 | 0.54346 |
| 7 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.15512 | 0.52497 |
| 8 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.17508 | 0.55290 |
| 9 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 10 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.11371 | 0.41735 |
| 11 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.11259 | 0.40441 |
| 12 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 13 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19568 | 0.55403 |
| 14 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.11527 | 0.39679 |
| 15 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 16 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.14250 | 0.52229 |
| 17 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.26141 | 0.69503 |
| 18 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.15107 | 0.51988 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.15318 | -0.16422 |
| 2 | – | 12 | paired | -0.18541 | -0.17628 |
| 3 | – | 9 | paired | -0.08791 | -0.02202 |
| 4 | – | 15 | paired | -0.08939 | -0.02449 |
| 5 | – | 15 | paired | -0.16305 | -0.16151 |
| 6 | – | 9 | paired | -0.18850 | -0.17389 |
| 7 | – | 15 | paired | -0.19359 | -0.19497 |
| 8 | – | 9 | paired | -0.17275 | -0.16445 |
| 10 | – | 12 | paired | -0.23573 | -0.30030 |
| 11 | – | 15 | paired | -0.23611 | -0.31553 |
| 13 | – | 12 | paired | -0.15377 | -0.16361 |
| 14 | – | 9 | paired | -0.23256 | -0.32055 |
| 16 | – | 12 | paired | -0.20694 | -0.19536 |
| 17 | – | 12 | paired | -0.08804 | -0.02262 |
| 18 | – | 15 | paired | -0.19764 | -0.20006 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.23480 | -0.31213 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17373 | -0.16741 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12808 | -0.08062 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16684 | -0.17427 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15806 | -0.13219 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.6426 | 0.5661 | – | 25067520 | – |
| 2 | – | – | 10.5388 | 0.5695 | – | 4116480 | – |
| 3 | – | – | 19.9873 | 1.4518 | – | 3227648 | – |
| 4 | – | – | 23.2213 | 1.6490 | – | 4681728 | – |
| 5 | – | – | 4.5452 | 0.6021 | – | 3645440 | – |
| 6 | – | – | 3.0113 | 0.6571 | – | 3899392 | – |
| 7 | – | – | 9.0893 | 0.7082 | – | 25821184 | – |
| 8 | – | – | 9.2313 | 0.5434 | – | 3993600 | – |
| 9 | – | – | 40.2025 | 2.8496 | – | – | – |
| 10 | – | – | 5.5853 | 0.6028 | – | 4562944 | – |
| 11 | – | – | 5.8121 | 0.6053 | – | 4014080 | – |
| 12 | – | – | 43.3640 | 2.1257 | – | – | – |
| 13 | – | – | 4.6190 | 0.5526 | – | 26030080 | – |
| 14 | – | – | 8.3317 | 0.6865 | – | 4526080 | – |
| 15 | – | – | 46.2991 | 2.0584 | – | – | – |
| 16 | – | – | 6.5972 | 0.6282 | – | 4554752 | – |
| 17 | – | – | 21.9114 | 1.7765 | – | 3616768 | – |
| 18 | – | – | 5.0456 | 0.5468 | – | 3141632 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
