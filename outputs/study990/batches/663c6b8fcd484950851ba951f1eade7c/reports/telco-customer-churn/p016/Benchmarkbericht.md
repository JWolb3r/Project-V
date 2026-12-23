# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 2 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68415 | 0.78495 |
| 3 | telco-customer-churn | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71526 | 0.79702 |
| 4 | telco-customer-churn | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70690 | 0.79489 |
| 5 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.63404 | 0.76011 |
| 6 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65514 | 0.76082 |
| 7 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 8 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70525 | 0.78921 |
| 9 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65893 | 0.77786 |
| 10 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68016 | 0.76934 |
| 11 | telco-customer-churn | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72252 | 0.79844 |
| 12 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.04939 | -0.02129 |
| 3 | – | 12 | paired | -0.03497 | -0.01916 |
| 4 | – | 1 | paired | -0.02664 | -0.01136 |
| 5 | – | 7 | paired | -0.11554 | -0.05252 |
| 6 | – | 7 | paired | -0.09445 | -0.05181 |
| 8 | – | 12 | paired | -0.04498 | -0.02697 |
| 9 | – | 12 | paired | -0.09130 | -0.03833 |
| 10 | – | 1 | paired | -0.05338 | -0.03691 |
| 11 | – | 7 | paired | -0.02706 | -0.01419 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07130 | -0.03880 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07838 | -0.03714 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02956 | -0.01490 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2127 | 0.0609 | – | – | – |
| 2 | – | – | 0.0916 | 0.0317 | – | 282624 | – |
| 3 | – | – | 0.0442 | 0.0277 | – | 6406144 | – |
| 4 | – | – | 0.0586 | 0.0180 | – | 6684672 | – |
| 5 | – | – | 0.0558 | 0.0247 | – | 16384 | – |
| 6 | – | – | 0.0532 | 0.0246 | – | 4096 | – |
| 7 | – | – | 0.2951 | 0.0485 | – | – | – |
| 8 | – | – | 0.0510 | 0.0205 | – | 221184 | – |
| 9 | – | – | 0.0465 | 0.0226 | – | 307200 | – |
| 10 | – | – | 0.0662 | 0.0228 | – | 49152 | – |
| 11 | – | – | 0.1088 | 0.0232 | – | 6041600 | – |
| 12 | – | – | 0.1799 | 0.0438 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
