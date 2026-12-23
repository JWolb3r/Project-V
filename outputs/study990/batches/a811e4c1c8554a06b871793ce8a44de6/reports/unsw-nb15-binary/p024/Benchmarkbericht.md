# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 2 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.73677 | 0.74312 |
| 3 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46319 | 0.63335 |
| 4 | unsw-nb15-binary | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78253 | 0.79387 |
| 5 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81860 | 0.82650 |
| 6 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62549 | 0.73079 |
| 7 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84020 | 0.86167 |
| 8 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.76331 | 0.76904 |
| 9 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 10 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81867 | 0.82657 |
| 11 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81635 | 0.84177 |
| 12 | unsw-nb15-binary | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69462 | 0.69995 |
| 13 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 14 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.67114 | 0.70701 |
| 15 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69570 | 0.74114 |
| 16 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82168 | 0.83770 |
| 17 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72508 | 0.73379 |
| 18 | unsw-nb15-binary | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51760 | 0.67901 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.13063 | -0.13352 |
| 3 | – | 9 | paired | -0.40459 | -0.24361 |
| 4 | – | 13 | paired | -0.08507 | -0.08291 |
| 5 | – | 1 | paired | -0.04880 | -0.05014 |
| 6 | – | 13 | paired | -0.24211 | -0.14599 |
| 7 | – | 1 | paired | -0.02719 | -0.01497 |
| 8 | – | 13 | paired | -0.10428 | -0.10774 |
| 10 | – | 9 | paired | -0.04911 | -0.05039 |
| 11 | – | 9 | paired | -0.05143 | -0.03519 |
| 12 | – | 9 | paired | -0.17316 | -0.17701 |
| 14 | – | 9 | paired | -0.19664 | -0.16995 |
| 15 | – | 13 | paired | -0.17189 | -0.13563 |
| 16 | – | 13 | paired | -0.04591 | -0.03907 |
| 17 | – | 1 | paired | -0.14231 | -0.14285 |
| 18 | – | 1 | paired | -0.34980 | -0.19763 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20268 | -0.15251 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06817 | -0.06436 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04074 | -0.03481 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26300 | -0.17748 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16638 | -0.14637 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.0899 | 1.6103 | – | – | – |
| 2 | – | – | 0.2325 | 0.4491 | – | 4669440 | – |
| 3 | – | – | 0.1593 | 0.6469 | – | 4538368 | – |
| 4 | – | – | 0.2163 | 0.4317 | – | 25137152 | – |
| 5 | – | – | 2.5878 | 1.3262 | – | 4653056 | – |
| 6 | – | – | 0.1733 | 0.4454 | – | 3198976 | – |
| 7 | – | – | 0.2623 | 0.4901 | – | 3174400 | – |
| 8 | – | – | 2.9472 | 1.2199 | – | 3473408 | – |
| 9 | – | – | 7.6247 | 1.7534 | – | – | – |
| 10 | – | – | 3.0599 | 1.6759 | – | 3436544 | – |
| 11 | – | – | 0.2408 | 0.6433 | – | 3710976 | – |
| 12 | – | – | 0.3069 | 0.4629 | – | 24289280 | – |
| 13 | – | – | 12.2303 | 1.8878 | – | – | – |
| 14 | – | – | 0.2853 | 0.5651 | – | 4968448 | – |
| 15 | – | – | 0.2545 | 0.5394 | – | 4562944 | – |
| 16 | – | – | 0.2003 | 0.4284 | – | 5185536 | – |
| 17 | – | – | 0.1772 | 0.5706 | – | 3457024 | – |
| 18 | – | – | 0.2099 | 0.4661 | – | 24748032 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
