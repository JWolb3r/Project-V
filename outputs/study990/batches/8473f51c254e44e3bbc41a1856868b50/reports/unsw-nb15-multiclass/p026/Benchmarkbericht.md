# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.17894 | 0.52659 |
| 2 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.21512 | 0.57436 |
| 3 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.21985 | 0.57461 |
| 4 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.17748 | 0.55010 |
| 5 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.17278 | 0.56155 |
| 6 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 7 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27449 | 0.61816 |
| 8 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23155 | 0.60169 |
| 9 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.18157 | 0.55559 |
| 10 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 11 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.17214 | 0.55116 |
| 12 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.21703 | 0.56964 |
| 13 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.18839 | 0.53701 |
| 14 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23057 | 0.59457 |
| 15 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24350 | 0.62613 |
| 16 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 17 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.19908 | 0.57708 |
| 18 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22824 | 0.59381 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 10 | paired | -0.17051 | -0.19106 |
| 2 | – | 10 | paired | -0.13432 | -0.14329 |
| 3 | – | 16 | paired | -0.12885 | -0.14533 |
| 4 | – | 10 | paired | -0.17196 | -0.16755 |
| 5 | – | 6 | paired | -0.17505 | -0.15579 |
| 7 | – | 10 | paired | -0.07496 | -0.09949 |
| 8 | – | 6 | paired | -0.11627 | -0.11565 |
| 9 | – | 6 | paired | -0.16626 | -0.16176 |
| 11 | – | 16 | paired | -0.17656 | -0.16878 |
| 12 | – | 6 | paired | -0.13079 | -0.14771 |
| 13 | – | 6 | paired | -0.15944 | -0.18034 |
| 14 | – | 10 | paired | -0.11888 | -0.12307 |
| 15 | – | 16 | paired | -0.10520 | -0.09381 |
| 17 | – | 16 | paired | -0.14963 | -0.14286 |
| 18 | – | 16 | paired | -0.12046 | -0.12613 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14492 | -0.14256 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16883 | -0.18006 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10365 | -0.11367 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13903 | -0.14284 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14328 | -0.14174 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.2519 | 1.1969 | – | 24150016 | – |
| 2 | – | – | 5.0302 | 0.7350 | – | 3796992 | – |
| 3 | – | – | 4.2119 | 0.6072 | – | 4444160 | – |
| 4 | – | – | 6.4066 | 0.5631 | – | 2805760 | – |
| 5 | – | – | 5.4938 | 0.7044 | – | 3592192 | – |
| 6 | – | – | 42.4081 | 2.2261 | – | – | – |
| 7 | – | – | 23.4293 | 1.5553 | – | 2748416 | – |
| 8 | – | – | 24.0965 | 1.3759 | – | 3620864 | – |
| 9 | – | – | 7.3803 | 1.0500 | – | 3960832 | – |
| 10 | – | – | 45.0932 | 1.8603 | – | – | – |
| 11 | – | – | 5.9622 | 0.5712 | – | 26492928 | – |
| 12 | – | – | 4.1587 | 0.7083 | – | 4440064 | – |
| 13 | – | – | 5.7038 | 0.6039 | – | 23121920 | – |
| 14 | – | – | 4.1476 | 0.6435 | – | 3510272 | – |
| 15 | – | – | 5.6985 | 0.8845 | – | 2748416 | – |
| 16 | – | – | 44.8120 | 2.5982 | – | – | – |
| 17 | – | – | 6.1548 | 0.8845 | – | 2408448 | – |
| 18 | – | – | 24.2749 | 1.6113 | – | 3227648 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
