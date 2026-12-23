# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77799 | 0.98406 |
| 2 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83511 | 0.98687 |
| 3 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.74509 | 0.98244 |
| 4 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82296 | 0.98638 |
| 5 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77826 | 0.98456 |
| 6 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61712 | 0.97881 |
| 7 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62069 | 0.97781 |
| 8 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.66317 | 0.97956 |
| 9 | scania-aps-failure | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60541 | 0.97850 |
| 10 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 11 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.67396 | 0.97962 |
| 12 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.80149 | 0.98494 |
| 13 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 14 | scania-aps-failure | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70583 | 0.98194 |
| 15 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82566 | 0.98662 |
| 16 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 17 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.75531 | 0.98344 |
| 18 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81161 | 0.98600 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 13 | paired | -0.10680 | -0.00619 |
| 2 | – | 16 | paired | -0.04343 | -0.00288 |
| 3 | – | 13 | paired | -0.13971 | -0.00781 |
| 4 | – | 10 | paired | -0.05419 | -0.00338 |
| 5 | – | 16 | paired | -0.10028 | -0.00519 |
| 6 | – | 13 | paired | -0.26767 | -0.01144 |
| 7 | – | 16 | paired | -0.25786 | -0.01194 |
| 8 | – | 13 | paired | -0.22162 | -0.01069 |
| 9 | – | 10 | paired | -0.27174 | -0.01125 |
| 11 | – | 10 | paired | -0.20319 | -0.01013 |
| 12 | – | 16 | paired | -0.07705 | -0.00481 |
| 14 | – | 16 | paired | -0.17271 | -0.00781 |
| 15 | – | 13 | paired | -0.05913 | -0.00362 |
| 17 | – | 10 | paired | -0.12183 | -0.00631 |
| 18 | – | 10 | paired | -0.06553 | -0.00375 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17503 | -0.00867 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18375 | -0.00842 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06346 | -0.00394 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17313 | -0.00869 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12554 | -0.00602 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9037 | 0.1063 | – | 22487040 | – |
| 2 | – | – | 0.6424 | 0.0945 | – | 5013504 | – |
| 3 | – | – | 0.3311 | 0.0991 | – | 4329472 | – |
| 4 | – | – | 0.6027 | 0.0906 | – | 4612096 | – |
| 5 | – | – | 0.2602 | 0.0924 | – | 5197824 | – |
| 6 | – | – | 0.4891 | 0.0975 | – | 2256896 | – |
| 7 | – | – | 0.4355 | 0.0705 | – | 3948544 | – |
| 8 | – | – | 0.2952 | 0.0777 | – | 2404352 | – |
| 9 | – | – | 0.3372 | 0.0755 | – | 23265280 | – |
| 10 | – | – | 4.7776 | 0.3633 | – | – | – |
| 11 | – | – | 0.2626 | 0.0835 | – | 4321280 | – |
| 12 | – | – | 0.4901 | 0.0721 | – | 4362240 | – |
| 13 | – | – | 3.7915 | 0.3584 | – | – | – |
| 14 | – | – | 0.3848 | 0.0797 | – | 22695936 | – |
| 15 | – | – | 0.4129 | 0.0697 | – | 3444736 | – |
| 16 | – | – | 4.4530 | 0.2437 | – | – | – |
| 17 | – | – | 0.2335 | 0.0843 | – | 4468736 | – |
| 18 | – | – | 0.6379 | 0.0991 | – | 4198400 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
