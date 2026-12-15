# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 2 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51266 | 0.99868 |
| 3 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.55032 | 0.99875 |
| 4 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66640 | 0.99895 |
| 5 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60559 | 0.99882 |
| 6 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 7 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59609 | 0.99882 |
| 8 | credit-card-fraud | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78683 | 0.99919 |
| 9 | credit-card-fraud | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62192 | 0.99881 |
| 10 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49964 | 0.99854 |
| 11 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52375 | 0.99861 |
| 12 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.55011 | 0.99844 |
| 13 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.77025 | 0.99902 |
| 14 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70809 | 0.99902 |
| 15 | credit-card-fraud | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78777 | 0.99907 |
| 16 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 17 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62763 | 0.99888 |
| 18 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 18 | paired | -0.30775 | -0.00049 |
| 3 | – | 16 | paired | -0.27008 | -0.00042 |
| 4 | – | 18 | paired | -0.15400 | -0.00023 |
| 5 | – | 18 | paired | -0.21482 | -0.00035 |
| 6 | – | 1 | paired | -0.32073 | -0.00049 |
| 7 | – | 1 | paired | -0.22431 | -0.00035 |
| 8 | – | 18 | paired | -0.03357 | +0.00002 |
| 9 | – | 16 | paired | -0.19848 | -0.00037 |
| 10 | – | 1 | paired | -0.32077 | -0.00063 |
| 11 | – | 16 | paired | -0.29665 | -0.00056 |
| 12 | – | 18 | paired | -0.27029 | -0.00074 |
| 13 | – | 16 | paired | -0.05016 | -0.00016 |
| 14 | – | 16 | paired | -0.11232 | -0.00016 |
| 15 | – | 1 | paired | -0.03264 | -0.00011 |
| 17 | – | 1 | paired | -0.19278 | -0.00030 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17108 | -0.00040 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19570 | -0.00034 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.29952 | -0.00047 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.24526 | -0.00042 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08823 | -0.00015 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9791 | 0.2052 | – | – | – |
| 2 | – | – | 0.4321 | 0.2070 | – | 6299648 | – |
| 3 | – | – | 0.4150 | 0.2153 | – | 8466432 | – |
| 4 | – | – | 0.3372 | 0.2233 | – | 6361088 | – |
| 5 | – | – | 0.4035 | 0.1771 | – | 6213632 | – |
| 6 | – | – | 0.3230 | 0.1799 | – | 9580544 | – |
| 7 | – | – | 0.3577 | 0.2033 | – | 9359360 | – |
| 8 | – | – | 0.3391 | 0.1668 | – | 9658368 | – |
| 9 | – | – | 0.3976 | 0.2204 | – | 11960320 | – |
| 10 | – | – | 0.3067 | 0.1951 | – | 5632000 | – |
| 11 | – | – | 0.3544 | 0.2372 | – | 6524928 | – |
| 12 | – | – | 0.3969 | 0.2105 | – | 6373376 | – |
| 13 | – | – | 0.3948 | 0.1572 | – | 10932224 | – |
| 14 | – | – | 0.3610 | 0.1502 | – | 8572928 | – |
| 15 | – | – | 0.3847 | 0.1878 | – | 10985472 | – |
| 16 | – | – | 1.0511 | 0.1952 | – | – | – |
| 17 | – | – | 0.3906 | 0.1837 | – | 10608640 | – |
| 18 | – | – | 0.9344 | 0.2038 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
