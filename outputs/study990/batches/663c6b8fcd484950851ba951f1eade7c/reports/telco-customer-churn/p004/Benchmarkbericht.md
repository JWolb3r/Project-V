# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 2 | telco-customer-churn | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66608 | 0.77644 |
| 3 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67412 | 0.77502 |
| 4 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71059 | 0.79347 |
| 5 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 6 | telco-customer-churn | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69203 | 0.77999 |
| 7 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 8 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67989 | 0.78282 |
| 9 | telco-customer-churn | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69533 | 0.78211 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.08415 | -0.03974 |
| 3 | – | 5 | paired | -0.07546 | -0.03762 |
| 4 | – | 7 | paired | -0.03964 | -0.02271 |
| 6 | – | 5 | paired | -0.05756 | -0.03265 |
| 8 | – | 1 | paired | -0.05365 | -0.02342 |
| 9 | – | 1 | paired | -0.03821 | -0.02413 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05625 | -0.02792 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05997 | -0.03217 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1577 | 0.0287 | – | – | – |
| 2 | – | – | 0.0414 | 0.0201 | – | 6017024 | – |
| 3 | – | – | 0.0662 | 0.0177 | – | 24576 | – |
| 4 | – | – | 0.0360 | 0.0169 | – | 16384 | – |
| 5 | – | – | 0.1230 | 0.0632 | – | – | – |
| 6 | – | – | 0.0952 | 0.0186 | – | 5386240 | – |
| 7 | – | – | 0.1548 | 0.0613 | – | – | – |
| 8 | – | – | 0.0348 | 0.0167 | – | 188416 | – |
| 9 | – | – | 0.0522 | 0.0189 | – | 6737920 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
