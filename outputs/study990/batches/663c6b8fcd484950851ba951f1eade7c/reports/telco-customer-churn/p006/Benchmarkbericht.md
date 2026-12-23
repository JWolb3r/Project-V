# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 2 | telco-customer-churn | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69470 | 0.78850 |
| 3 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73245 | 0.80625 |
| 4 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 5 | telco-customer-churn | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70816 | 0.78779 |
| 6 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73174 | 0.80554 |
| 7 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 8 | telco-customer-churn | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71431 | 0.79418 |
| 9 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71016 | 0.79560 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.05553 | -0.02768 |
| 3 | – | 7 | paired | -0.01779 | -0.00994 |
| 5 | – | 1 | paired | -0.02538 | -0.01845 |
| 6 | – | 4 | paired | -0.01784 | -0.00710 |
| 8 | – | 4 | paired | -0.03527 | -0.01845 |
| 9 | – | 1 | paired | -0.02338 | -0.01065 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03873 | -0.02153 |
| logistic | party_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01967 | -0.00923 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1800 | 0.0369 | – | – | – |
| 2 | – | – | 0.0671 | 0.0177 | – | 6610944 | – |
| 3 | – | – | 0.0564 | 0.0180 | – | 16384 | – |
| 4 | – | – | 0.2049 | 0.0700 | – | – | – |
| 5 | – | – | 0.0403 | 0.0182 | – | 6705152 | – |
| 6 | – | – | 0.0388 | 0.0175 | – | 16384 | – |
| 7 | – | – | 0.1393 | 0.0421 | – | – | – |
| 8 | – | – | 0.0582 | 0.0173 | – | 6422528 | – |
| 9 | – | – | 0.0421 | 0.0183 | – | 167936 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
