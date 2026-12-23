# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 2 | telco-customer-churn | logistic | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.74000 | 0.80199 |
| 3 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 4 | telco-customer-churn | logistic | 456 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67066 | 0.77289 |
| 5 | telco-customer-churn | logistic | 123 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71825 | 0.79702 |
| 6 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 7 | telco-customer-churn | logistic | 42 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.64082 | 0.76366 |
| 8 | telco-customer-churn | logistic | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70282 | 0.79134 |
| 9 | telco-customer-churn | logistic | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72421 | 0.79844 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.00959 | -0.01065 |
| 4 | – | 3 | paired | -0.07892 | -0.03974 |
| 5 | – | 6 | paired | -0.03199 | -0.01916 |
| 7 | – | 1 | paired | -0.09272 | -0.04258 |
| 8 | – | 6 | paired | -0.04742 | -0.02484 |
| 9 | – | 1 | paired | -0.00934 | -0.00781 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06788 | -0.03383 |
| logistic | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02211 | -0.01443 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1911 | 0.0253 | – | – | – |
| 2 | – | – | 0.0599 | 0.0343 | – | 4624384 | – |
| 3 | – | – | 0.1638 | 0.0528 | – | – | – |
| 4 | – | – | 0.0514 | 0.0194 | – | 110592 | – |
| 5 | – | – | 0.0494 | 0.0233 | – | 196608 | – |
| 6 | – | – | 0.2230 | 0.0779 | – | – | – |
| 7 | – | – | 0.0910 | 0.0294 | – | 57344 | – |
| 8 | – | – | 0.2039 | 0.0300 | – | 4628480 | – |
| 9 | – | – | 0.0576 | 0.0355 | – | 6840320 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
