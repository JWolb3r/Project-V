# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 2 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69947 | 0.79347 |
| 3 | telco-customer-churn | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69541 | 0.78637 |
| 4 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.72126 | 0.79773 |
| 5 | telco-customer-churn | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67032 | 0.77928 |
| 6 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 7 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 8 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.72054 | 0.80057 |
| 9 | telco-customer-churn | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68671 | 0.77289 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.03407 | -0.01278 |
| 3 | – | 1 | paired | -0.03813 | -0.01987 |
| 4 | – | 6 | paired | -0.02833 | -0.01490 |
| 5 | – | 7 | paired | -0.07991 | -0.03691 |
| 8 | – | 7 | paired | -0.02970 | -0.01561 |
| 9 | – | 6 | paired | -0.06288 | -0.03974 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06031 | -0.03217 |
| logistic | party_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03070 | -0.01443 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1585 | 0.0565 | – | – | – |
| 2 | – | – | 0.0724 | 0.0326 | – | 155648 | – |
| 3 | – | – | 0.0570 | 0.0304 | – | 6451200 | – |
| 4 | – | – | 0.0538 | 0.0319 | – | 258048 | – |
| 5 | – | – | 0.0734 | 0.0323 | – | 6127616 | – |
| 6 | – | – | 0.1886 | 0.0615 | – | – | – |
| 7 | – | – | 0.3956 | 0.1211 | – | – | – |
| 8 | – | – | 0.0880 | 0.0321 | – | 122880 | – |
| 9 | – | – | 0.0432 | 0.0420 | – | 6246400 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
