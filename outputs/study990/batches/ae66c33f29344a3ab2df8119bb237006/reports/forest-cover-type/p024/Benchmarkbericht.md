# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.18161 | 0.49761 |
| 3 | forest-cover-type | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.41644 | 0.68361 |
| 4 | forest-cover-type | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.20165 | 0.52446 |
| 5 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 6 | forest-cover-type | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.21777 | 0.56239 |
| 7 | forest-cover-type | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19541 | 0.53809 |
| 8 | forest-cover-type | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.15866 | 0.53752 |
| 9 | forest-cover-type | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.17505 | 0.55295 |
| 10 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 11 | forest-cover-type | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.41682 | 0.67700 |
| 12 | forest-cover-type | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24052 | 0.56077 |
| 13 | forest-cover-type | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.21803 | 0.55975 |
| 14 | forest-cover-type | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.10700 | 0.49168 |
| 15 | forest-cover-type | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.11592 | 0.49038 |
| 16 | forest-cover-type | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.14057 | 0.49858 |
| 17 | forest-cover-type | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.39383 | 0.67687 |
| 18 | forest-cover-type | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.15336 | 0.53277 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.35502 | -0.22647 |
| 3 | – | 5 | paired | -0.11877 | -0.04093 |
| 4 | – | 5 | paired | -0.33356 | -0.20008 |
| 6 | – | 5 | paired | -0.31744 | -0.16216 |
| 7 | – | 10 | paired | -0.33461 | -0.18827 |
| 8 | – | 5 | paired | -0.37655 | -0.18702 |
| 9 | – | 10 | paired | -0.35497 | -0.17342 |
| 11 | – | 10 | paired | -0.11320 | -0.04936 |
| 12 | – | 1 | paired | -0.29611 | -0.16332 |
| 13 | – | 10 | paired | -0.31199 | -0.16661 |
| 14 | – | 10 | paired | -0.42302 | -0.23468 |
| 15 | – | 5 | paired | -0.41929 | -0.23416 |
| 16 | – | 1 | paired | -0.39606 | -0.22550 |
| 17 | – | 1 | paired | -0.14280 | -0.04722 |
| 18 | – | 1 | paired | -0.38327 | -0.19131 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.34294 | -0.18600 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17602 | -0.08454 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.36964 | -0.21630 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.35616 | -0.18703 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.31412 | -0.15631 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 47.8309 | 0.9806 | – | – | – |
| 2 | – | – | 12.7619 | 0.6828 | – | 18722816 | – |
| 3 | – | – | 18.4031 | 1.1428 | – | 11206656 | – |
| 4 | – | – | 14.9825 | 0.9102 | – | 11206656 | – |
| 5 | – | – | 46.1270 | 0.8520 | – | – | – |
| 6 | – | – | 6.9851 | 0.9666 | – | 11206656 | – |
| 7 | – | – | 11.6541 | 0.9274 | – | 18210816 | – |
| 8 | – | – | 10.9560 | 0.9432 | – | 11206656 | – |
| 9 | – | – | 10.0807 | 0.7124 | – | 11702272 | – |
| 10 | – | – | 42.8890 | 0.8881 | – | – | – |
| 11 | – | – | 17.0349 | 0.9428 | – | 12996608 | – |
| 12 | – | – | 13.7216 | 0.6698 | – | 19214336 | – |
| 13 | – | – | 14.3060 | 0.8078 | – | 11673600 | – |
| 14 | – | – | 5.1115 | 1.3244 | – | 11665408 | – |
| 15 | – | – | 5.3518 | 0.7890 | – | 16031744 | – |
| 16 | – | – | 5.4424 | 0.6556 | – | 13643776 | – |
| 17 | – | – | 15.5739 | 0.9385 | – | 20627456 | – |
| 18 | – | – | 12.2809 | 0.7403 | – | 14028800 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
