# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69473 | 0.78566 |
| 2 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 3 | telco-customer-churn | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67685 | 0.76792 |
| 4 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68295 | 0.78211 |
| 5 | telco-customer-churn | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65224 | 0.76295 |
| 6 | telco-customer-churn | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70284 | 0.79205 |
| 7 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69742 | 0.78708 |
| 8 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 9 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69272 | 0.78282 |
| 10 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64468 | 0.77644 |
| 11 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44903 | 0.71611 |
| 12 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.05485 | -0.02697 |
| 3 | – | 8 | paired | -0.07274 | -0.04471 |
| 4 | – | 2 | paired | -0.05059 | -0.02413 |
| 5 | – | 2 | paired | -0.08130 | -0.04329 |
| 6 | – | 12 | paired | -0.04739 | -0.02413 |
| 7 | – | 12 | paired | -0.05281 | -0.02910 |
| 9 | – | 8 | paired | -0.05687 | -0.02981 |
| 10 | – | 12 | paired | -0.10556 | -0.03974 |
| 11 | – | 2 | paired | -0.28451 | -0.09013 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13140 | -0.04968 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06714 | -0.03738 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07033 | -0.03028 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0915 | 0.0456 | – | 258048 | – |
| 2 | – | – | 0.3909 | 0.0907 | – | – | – |
| 3 | – | – | 0.1876 | 0.0247 | – | 5066752 | – |
| 4 | – | – | 0.0770 | 0.0209 | – | 36864 | – |
| 5 | – | – | 0.0701 | 0.0160 | – | 6672384 | – |
| 6 | – | – | 0.0484 | 0.0220 | – | 5644288 | – |
| 7 | – | – | 0.0520 | 0.0239 | – | 24576 | – |
| 8 | – | – | 0.2138 | 0.0639 | – | – | – |
| 9 | – | – | 0.0465 | 0.0230 | – | 16384 | – |
| 10 | – | – | 0.0460 | 0.0242 | – | 20480 | – |
| 11 | – | – | 0.0472 | 0.0226 | – | 102400 | – |
| 12 | – | – | 0.1724 | 0.0483 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
