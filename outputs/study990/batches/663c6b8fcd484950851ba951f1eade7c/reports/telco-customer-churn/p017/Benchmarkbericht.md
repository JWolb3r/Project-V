# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62650 | 0.75798 |
| 2 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 3 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69045 | 0.77218 |
| 4 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71919 | 0.79560 |
| 5 | telco-customer-churn | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72113 | 0.80057 |
| 6 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72088 | 0.79560 |
| 7 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 8 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71029 | 0.79063 |
| 9 | telco-customer-churn | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72346 | 0.80057 |
| 10 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.66835 | 0.77715 |
| 11 | telco-customer-churn | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71587 | 0.79702 |
| 12 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.10704 | -0.04826 |
| 3 | – | 7 | paired | -0.05914 | -0.04045 |
| 4 | – | 7 | paired | -0.03040 | -0.01703 |
| 5 | – | 12 | paired | -0.02910 | -0.01561 |
| 6 | – | 2 | paired | -0.01266 | -0.01065 |
| 8 | – | 12 | paired | -0.03995 | -0.02555 |
| 9 | – | 7 | paired | -0.02612 | -0.01207 |
| 10 | – | 12 | paired | -0.08188 | -0.03903 |
| 11 | – | 2 | paired | -0.01767 | -0.00923 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.08269 | -0.04258 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02430 | -0.01230 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02767 | -0.01774 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0390 | 0.0815 | – | 45056 | – |
| 2 | – | – | 0.1747 | 0.0851 | – | – | – |
| 3 | – | – | 0.0550 | 0.0198 | – | 40960 | – |
| 4 | – | – | 0.0343 | 0.0206 | – | 20480 | – |
| 5 | – | – | 0.0383 | 0.0206 | – | 6365184 | – |
| 6 | – | – | 0.0382 | 0.0216 | – | 40960 | – |
| 7 | – | – | 0.1658 | 0.0535 | – | – | – |
| 8 | – | – | 0.0374 | 0.0205 | – | 90112 | – |
| 9 | – | – | 0.0525 | 0.0205 | – | 6307840 | – |
| 10 | – | – | 0.0357 | 0.0179 | – | 102400 | – |
| 11 | – | – | 0.0661 | 0.0211 | – | 6643712 | – |
| 12 | – | – | 0.2880 | 0.0529 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
