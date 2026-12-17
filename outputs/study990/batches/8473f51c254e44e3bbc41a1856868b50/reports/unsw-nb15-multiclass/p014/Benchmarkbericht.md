# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.25779 | 0.67740 |
| 2 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.25078 | 0.59559 |
| 3 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31731 | 0.70237 |
| 4 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.26163 | 0.68219 |
| 5 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 6 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.16677 | 0.54578 |
| 7 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.16594 | 0.52016 |
| 8 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 9 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.17066 | 0.54627 |
| 10 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 11 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.17931 | 0.56176 |
| 12 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.20045 | 0.58802 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.09003 | -0.03995 |
| 2 | – | 8 | paired | -0.09866 | -0.12206 |
| 3 | – | 10 | paired | -0.03139 | -0.01757 |
| 4 | – | 8 | paired | -0.08781 | -0.03546 |
| 6 | – | 10 | paired | -0.18193 | -0.17416 |
| 7 | – | 8 | paired | -0.18351 | -0.19749 |
| 9 | – | 10 | paired | -0.17805 | -0.17367 |
| 11 | – | 5 | paired | -0.16851 | -0.15558 |
| 12 | – | 5 | paired | -0.14737 | -0.12933 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15182 | -0.13720 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09952 | -0.09840 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13774 | -0.11282 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 28.7939 | 1.5204 | – | 3387392 | – |
| 2 | – | – | 6.5082 | 0.4951 | – | 3641344 | – |
| 3 | – | – | 28.1317 | 2.1194 | – | 4829184 | – |
| 4 | – | – | 24.6700 | 1.4837 | – | 25321472 | – |
| 5 | – | – | 44.0648 | 1.9182 | – | – | – |
| 6 | – | – | 7.3364 | 0.8262 | – | 3379200 | – |
| 7 | – | – | 10.3761 | 0.5577 | – | 4354048 | – |
| 8 | – | – | 50.1875 | 1.9264 | – | – | – |
| 9 | – | – | 11.5473 | 0.5820 | – | 25321472 | – |
| 10 | – | – | 44.4194 | 1.7349 | – | – | – |
| 11 | – | – | 11.0074 | 0.5363 | – | 3354624 | – |
| 12 | – | – | 7.1010 | 0.5492 | – | 24305664 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
