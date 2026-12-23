# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65961 | 0.76934 |
| 2 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 3 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68096 | 0.77999 |
| 4 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65786 | 0.77573 |
| 5 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48601 | 0.73669 |
| 6 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.56723 | 0.73527 |
| 7 | telco-customer-churn | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.63544 | 0.75444 |
| 8 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 9 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.69069 | 0.78282 |
| 10 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.57986 | 0.73456 |
| 11 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.69192 | 0.77644 |
| 12 | telco-customer-churn | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60941 | 0.75089 |
| 13 | telco-customer-churn | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.54450 | 0.74166 |
| 14 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.55609 | 0.74166 |
| 15 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.63693 | 0.74734 |
| 16 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 17 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58266 | 0.73669 |
| 18 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64996 | 0.76224 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.08998 | -0.04329 |
| 3 | – | 16 | paired | -0.06928 | -0.03620 |
| 4 | – | 2 | paired | -0.07568 | -0.03052 |
| 5 | – | 2 | paired | -0.24753 | -0.06955 |
| 6 | – | 16 | paired | -0.18301 | -0.08091 |
| 7 | – | 16 | paired | -0.11480 | -0.06175 |
| 9 | – | 16 | paired | -0.05955 | -0.03336 |
| 10 | – | 8 | paired | -0.16973 | -0.07807 |
| 11 | – | 8 | paired | -0.05767 | -0.03620 |
| 12 | – | 8 | paired | -0.14018 | -0.06175 |
| 13 | – | 2 | paired | -0.18904 | -0.06458 |
| 14 | – | 8 | paired | -0.19349 | -0.07097 |
| 15 | – | 16 | paired | -0.11331 | -0.06884 |
| 17 | – | 2 | paired | -0.15088 | -0.06955 |
| 18 | – | 2 | paired | -0.08358 | -0.04400 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.08094 | -0.04116 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.17579 | -0.07381 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.14801 | -0.06269 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.08222 | -0.04519 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.15893 | -0.06033 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0450 | 0.0130 | – | 16384 | – |
| 2 | – | – | 0.0979 | 0.0318 | – | – | – |
| 3 | – | – | 0.0345 | 0.0131 | – | 20480 | – |
| 4 | – | – | 0.0343 | 0.0111 | – | 24576 | – |
| 5 | – | – | 0.0687 | 0.0122 | – | 20480 | – |
| 6 | – | – | 0.1140 | 0.0124 | – | 20480 | – |
| 7 | – | – | 0.0815 | 0.0127 | – | 5902336 | – |
| 8 | – | – | 0.2027 | 0.0941 | – | – | – |
| 9 | – | – | 0.0330 | 0.0113 | – | 24576 | – |
| 10 | – | – | 0.0340 | 0.0124 | – | 24576 | – |
| 11 | – | – | 0.0399 | 0.0113 | – | 16384 | – |
| 12 | – | – | 0.0991 | 0.0138 | – | 5283840 | – |
| 13 | – | – | 0.0551 | 0.0121 | – | 6692864 | – |
| 14 | – | – | 0.0376 | 0.0124 | – | 16384 | – |
| 15 | – | – | 0.0315 | 0.0118 | – | 73728 | – |
| 16 | – | – | 0.1184 | 0.0442 | – | – | – |
| 17 | – | – | 0.0351 | 0.0125 | – | 20480 | – |
| 18 | – | – | 0.1062 | 0.0117 | – | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
