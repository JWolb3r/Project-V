# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69336 | 0.78637 |
| 3 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 4 | telco-customer-churn | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65805 | 0.75727 |
| 5 | telco-customer-churn | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65865 | 0.76650 |
| 6 | telco-customer-churn | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69865 | 0.77218 |
| 7 | telco-customer-churn | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69538 | 0.78921 |
| 8 | telco-customer-churn | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66228 | 0.74876 |
| 9 | telco-customer-churn | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51341 | 0.74450 |
| 10 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 11 | telco-customer-churn | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 12 | telco-customer-churn | logistic | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62632 | 0.74379 |
| 13 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 14 | telco-customer-churn | logistic | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.67694 | 0.76437 |
| 15 | telco-customer-churn | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42690 | 0.72960 |
| 16 | telco-customer-churn | logistic | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56917 | 0.73456 |
| 17 | telco-customer-churn | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 18 | telco-customer-churn | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70741 | 0.79276 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 10 | paired | -0.32610 | -0.07807 |
| 2 | – | 13 | paired | -0.05687 | -0.02981 |
| 4 | – | 13 | paired | -0.09219 | -0.05891 |
| 5 | – | 3 | paired | -0.07489 | -0.03974 |
| 6 | – | 13 | paired | -0.05159 | -0.04400 |
| 7 | – | 10 | paired | -0.05420 | -0.02342 |
| 8 | – | 10 | paired | -0.08731 | -0.06388 |
| 9 | – | 3 | paired | -0.22013 | -0.06175 |
| 11 | – | 3 | paired | -0.31005 | -0.07168 |
| 12 | – | 3 | paired | -0.10722 | -0.06246 |
| 14 | – | 10 | paired | -0.07264 | -0.04826 |
| 15 | – | 13 | paired | -0.32334 | -0.08659 |
| 16 | – | 13 | paired | -0.18106 | -0.08162 |
| 17 | – | 10 | paired | -0.32610 | -0.07807 |
| 18 | – | 3 | paired | -0.02613 | -0.01348 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08480 | -0.05418 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19927 | -0.06127 |
| logistic | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12031 | -0.06411 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.31983 | -0.07878 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04574 | -0.02224 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0531 | 0.0167 | – | 16384 | – |
| 2 | – | – | 0.0508 | 0.0195 | – | 16384 | – |
| 3 | – | – | 0.1632 | 0.0487 | – | – | – |
| 4 | – | – | 0.0559 | 0.0191 | – | 0 | – |
| 5 | – | – | 0.0639 | 0.0171 | – | 20480 | – |
| 6 | – | – | 0.0359 | 0.0178 | – | 0 | – |
| 7 | – | – | 0.0998 | 0.0166 | – | 4096 | – |
| 8 | – | – | 0.0463 | 0.0202 | – | 65536 | – |
| 9 | – | – | 0.0541 | 0.0147 | – | 20480 | – |
| 10 | – | – | 0.2187 | 0.0552 | – | – | – |
| 11 | – | – | 0.0711 | 0.0175 | – | 114688 | – |
| 12 | – | – | 0.0568 | 0.0203 | – | 6627328 | – |
| 13 | – | – | 0.1814 | 0.0577 | – | – | – |
| 14 | – | – | 0.0667 | 0.0183 | – | 4599808 | – |
| 15 | – | – | 0.0490 | 0.0173 | – | 20480 | – |
| 16 | – | – | 0.0511 | 0.0221 | – | 4792320 | – |
| 17 | – | – | 0.0529 | 0.0222 | – | 32768 | – |
| 18 | – | – | 0.0597 | 0.0133 | – | 176128 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
