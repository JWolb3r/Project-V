# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.66431 | 0.76508 |
| 2 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59393 | 0.75089 |
| 3 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 4 | telco-customer-churn | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42301 | 0.73314 |
| 5 | telco-customer-churn | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 7 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 8 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64755 | 0.76721 |
| 9 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.67207 | 0.77360 |
| 10 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69472 | 0.78779 |
| 11 | telco-customer-churn | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50070 | 0.74521 |
| 12 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.67816 | 0.77857 |
| 13 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 14 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51252 | 0.73740 |
| 15 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.53284 | 0.74521 |
| 16 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70984 | 0.79205 |
| 17 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 18 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48896 | 0.72818 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.06923 | -0.04116 |
| 2 | – | 6 | paired | -0.15566 | -0.06175 |
| 4 | – | 6 | paired | -0.32657 | -0.07949 |
| 5 | – | 3 | paired | -0.31005 | -0.07168 |
| 7 | – | 6 | paired | -0.32610 | -0.07807 |
| 8 | – | 13 | paired | -0.10269 | -0.04897 |
| 9 | – | 6 | paired | -0.07752 | -0.03903 |
| 10 | – | 6 | paired | -0.05487 | -0.02484 |
| 11 | – | 13 | paired | -0.24953 | -0.07097 |
| 12 | – | 3 | paired | -0.05538 | -0.02768 |
| 14 | – | 3 | paired | -0.22102 | -0.06884 |
| 15 | – | 13 | paired | -0.21740 | -0.07097 |
| 16 | – | 13 | paired | -0.04040 | -0.02413 |
| 17 | – | 3 | paired | -0.31005 | -0.07168 |
| 18 | – | 13 | paired | -0.26127 | -0.08801 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.29539 | -0.07405 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13601 | -0.05607 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10922 | -0.04116 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.24628 | -0.06624 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13903 | -0.05157 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0385 | 0.0151 | – | 204800 | – |
| 2 | – | – | 0.1306 | 0.0135 | – | 28672 | – |
| 3 | – | – | 0.1743 | 0.0329 | – | – | – |
| 4 | – | – | 0.0307 | 0.0118 | – | 5107712 | – |
| 5 | – | – | 0.0388 | 0.0123 | – | 6561792 | – |
| 6 | – | – | 0.1354 | 0.0522 | – | – | – |
| 7 | – | – | 0.0403 | 0.0128 | – | 90112 | – |
| 8 | – | – | 0.0371 | 0.0118 | – | 32768 | – |
| 9 | – | – | 0.0518 | 0.0128 | – | 24576 | – |
| 10 | – | – | 0.0328 | 0.0117 | – | 40960 | – |
| 11 | – | – | 0.0796 | 0.0119 | – | 5537792 | – |
| 12 | – | – | 0.0626 | 0.0113 | – | 262144 | – |
| 13 | – | – | 0.1805 | 0.0419 | – | – | – |
| 14 | – | – | 0.0392 | 0.0130 | – | 229376 | – |
| 15 | – | – | 0.0784 | 0.0122 | – | 24576 | – |
| 16 | – | – | 0.0321 | 0.0112 | – | 192512 | – |
| 17 | – | – | 0.0328 | 0.0114 | – | 143360 | – |
| 18 | – | – | 0.0324 | 0.0168 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
