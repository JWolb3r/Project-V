# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.63804 | 0.76153 |
| 2 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 3 | telco-customer-churn | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70545 | 0.79205 |
| 4 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66474 | 0.77857 |
| 5 | telco-customer-churn | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72428 | 0.80199 |
| 6 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 7 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70944 | 0.78850 |
| 8 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66048 | 0.76082 |
| 9 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64812 | 0.77289 |
| 10 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.62512 | 0.74237 |
| 11 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 12 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64288 | 0.75515 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.09550 | -0.04471 |
| 3 | – | 11 | paired | -0.04479 | -0.02413 |
| 4 | – | 2 | paired | -0.06880 | -0.02768 |
| 5 | – | 6 | paired | -0.02530 | -0.01065 |
| 7 | – | 2 | paired | -0.02410 | -0.01774 |
| 8 | – | 6 | paired | -0.08911 | -0.05181 |
| 9 | – | 11 | paired | -0.10211 | -0.04329 |
| 10 | – | 11 | paired | -0.12512 | -0.07381 |
| 12 | – | 6 | paired | -0.10670 | -0.05749 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.08667 | -0.04093 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05520 | -0.02650 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.08531 | -0.04968 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0721 | 0.0159 | – | 6672384 | – |
| 2 | – | – | 0.1691 | 0.0461 | – | – | – |
| 3 | – | – | 0.0499 | 0.0202 | – | 6393856 | – |
| 4 | – | – | 0.0732 | 0.0230 | – | 139264 | – |
| 5 | – | – | 0.1199 | 0.0224 | – | 6287360 | – |
| 6 | – | – | 0.1098 | 0.0407 | – | – | – |
| 7 | – | – | 0.0483 | 0.0216 | – | 135168 | – |
| 8 | – | – | 0.0775 | 0.0240 | – | 184320 | – |
| 9 | – | – | 0.0453 | 0.0219 | – | 167936 | – |
| 10 | – | – | 0.0478 | 0.0205 | – | 262144 | – |
| 11 | – | – | 0.3106 | 0.0524 | – | – | – |
| 12 | – | – | 0.0520 | 0.0253 | – | 49152 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
