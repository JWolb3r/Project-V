# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.26211 | 0.54783 |
| 2 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 3 | forest-cover-type | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.19793 | 0.51533 |
| 4 | forest-cover-type | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.20608 | 0.52871 |
| 5 | forest-cover-type | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33235 | 0.66903 |
| 6 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 7 | forest-cover-type | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24882 | 0.51584 |
| 8 | forest-cover-type | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.21750 | 0.54775 |
| 9 | forest-cover-type | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.19588 | 0.53463 |
| 10 | forest-cover-type | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.25491 | 0.54159 |
| 11 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 12 | forest-cover-type | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34280 | 0.67790 |
| 13 | forest-cover-type | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.29712 | 0.57677 |
| 14 | forest-cover-type | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.21437 | 0.52290 |
| 15 | forest-cover-type | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.37381 | 0.68701 |
| 16 | forest-cover-type | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.20128 | 0.52321 |
| 17 | forest-cover-type | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.19988 | 0.53554 |
| 18 | forest-cover-type | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22364 | 0.54427 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 11 | paired | -0.26792 | -0.17853 |
| 3 | – | 2 | paired | -0.33870 | -0.20876 |
| 4 | – | 6 | paired | -0.32913 | -0.19583 |
| 5 | – | 6 | paired | -0.20287 | -0.05551 |
| 7 | – | 11 | paired | -0.28120 | -0.21053 |
| 8 | – | 6 | paired | -0.31771 | -0.17679 |
| 9 | – | 2 | paired | -0.34074 | -0.18945 |
| 10 | – | 6 | paired | -0.28030 | -0.18296 |
| 12 | – | 11 | paired | -0.18722 | -0.04847 |
| 13 | – | 11 | paired | -0.23291 | -0.14960 |
| 14 | – | 6 | paired | -0.32084 | -0.20165 |
| 15 | – | 2 | paired | -0.16282 | -0.03707 |
| 16 | – | 11 | paired | -0.32874 | -0.20315 |
| 17 | – | 2 | paired | -0.33675 | -0.18855 |
| 18 | – | 2 | paired | -0.31299 | -0.17981 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.30024 | -0.18473 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.22363 | -0.09573 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.31526 | -0.19155 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.27494 | -0.15183 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.29954 | -0.17838 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.0504 | 0.7539 | – | 13307904 | – |
| 2 | – | – | 47.0101 | 0.9107 | – | – | – |
| 3 | – | – | 7.4276 | 0.7725 | – | 14954496 | – |
| 4 | – | – | 5.9776 | 1.0210 | – | 11206656 | – |
| 5 | – | – | 9.5109 | 0.7723 | – | 11206656 | – |
| 6 | – | – | 48.0743 | 0.9836 | – | – | – |
| 7 | – | – | 8.6438 | 0.6234 | – | 11616256 | – |
| 8 | – | – | 7.4695 | 0.6802 | – | 11206656 | – |
| 9 | – | – | 11.2455 | 0.7908 | – | 19607552 | – |
| 10 | – | – | 9.3160 | 0.6962 | – | 16072704 | – |
| 11 | – | – | 44.0936 | 0.7020 | – | – | – |
| 12 | – | – | 12.7909 | 0.7349 | – | 13246464 | – |
| 13 | – | – | 7.7730 | 0.6605 | – | 11759616 | – |
| 14 | – | – | 9.6924 | 0.7508 | – | 11206656 | – |
| 15 | – | – | 16.2142 | 0.7585 | – | 14577664 | – |
| 16 | – | – | 8.7789 | 0.7356 | – | 18661376 | – |
| 17 | – | – | 9.0751 | 1.1790 | – | 25608192 | – |
| 18 | – | – | 6.4657 | 0.7701 | – | 19476480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
