# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 2 | telco-customer-churn | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.63790 | 0.75727 |
| 3 | telco-customer-churn | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68415 | 0.78495 |
| 4 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 5 | telco-customer-churn | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71500 | 0.79489 |
| 6 | telco-customer-churn | logistic | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70390 | 0.78779 |
| 7 | telco-customer-churn | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71786 | 0.79844 |
| 8 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 9 | telco-customer-churn | logistic | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70119 | 0.78495 |
| 10 | telco-customer-churn | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.63459 | 0.76508 |
| 11 | telco-customer-churn | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62965 | 0.75940 |
| 12 | telco-customer-churn | logistic | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69539 | 0.78424 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.11168 | -0.05536 |
| 3 | – | 1 | paired | -0.04939 | -0.02129 |
| 5 | – | 4 | paired | -0.03459 | -0.01774 |
| 6 | – | 4 | paired | -0.04569 | -0.02484 |
| 7 | – | 8 | paired | -0.03238 | -0.01774 |
| 9 | – | 1 | paired | -0.03235 | -0.02129 |
| 10 | – | 1 | paired | -0.09895 | -0.04116 |
| 11 | – | 8 | paired | -0.12059 | -0.05678 |
| 12 | – | 8 | paired | -0.05485 | -0.03194 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04430 | -0.02602 |
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06819 | -0.03194 |
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08100 | -0.03809 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1785 | 0.0677 | – | – | – |
| 2 | – | – | 0.0591 | 0.0142 | – | 20480 | – |
| 3 | – | – | 0.0840 | 0.0151 | – | 155648 | – |
| 4 | – | – | 0.1670 | 0.0360 | – | – | – |
| 5 | – | – | 0.0524 | 0.0148 | – | 151552 | – |
| 6 | – | – | 0.0835 | 0.0151 | – | 6447104 | – |
| 7 | – | – | 0.0854 | 0.0134 | – | 217088 | – |
| 8 | – | – | 0.1460 | 0.0604 | – | – | – |
| 9 | – | – | 0.0395 | 0.0158 | – | 6680576 | – |
| 10 | – | – | 0.0386 | 0.0149 | – | 196608 | – |
| 11 | – | – | 0.0375 | 0.0145 | – | 163840 | – |
| 12 | – | – | 0.0596 | 0.0157 | – | 5201920 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
