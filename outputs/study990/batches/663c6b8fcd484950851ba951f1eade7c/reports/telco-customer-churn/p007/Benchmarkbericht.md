# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 2 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.74404 | 0.81050 |
| 3 | telco-customer-churn | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.75256 | 0.82044 |
| 4 | telco-customer-churn | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72992 | 0.79986 |
| 5 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70662 | 0.79063 |
| 6 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 7 | telco-customer-churn | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71481 | 0.79844 |
| 8 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71080 | 0.78992 |
| 9 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.00555 | -0.00213 |
| 3 | – | 9 | paired | +0.00232 | +0.00426 |
| 4 | – | 6 | paired | -0.01966 | -0.01278 |
| 5 | – | 9 | paired | -0.04362 | -0.02555 |
| 7 | – | 1 | paired | -0.01873 | -0.00781 |
| 8 | – | 1 | paired | -0.02274 | -0.01632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01203 | -0.00544 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02397 | -0.01467 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1630 | 0.0259 | – | – | – |
| 2 | – | – | 0.0391 | 0.0248 | – | 16384 | – |
| 3 | – | – | 0.0573 | 0.0251 | – | 6283264 | – |
| 4 | – | – | 0.0471 | 0.0245 | – | 6332416 | – |
| 5 | – | – | 0.0444 | 0.0243 | – | 98304 | – |
| 6 | – | – | 0.1635 | 0.0608 | – | – | – |
| 7 | – | – | 0.1122 | 0.0248 | – | 6766592 | – |
| 8 | – | – | 0.0403 | 0.0231 | – | 155648 | – |
| 9 | – | – | 0.1588 | 0.0909 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
