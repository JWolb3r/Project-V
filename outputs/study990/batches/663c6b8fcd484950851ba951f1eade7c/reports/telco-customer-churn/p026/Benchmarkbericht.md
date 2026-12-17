# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.64996 | 0.76224 |
| 2 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51341 | 0.74450 |
| 3 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 4 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69470 | 0.78850 |
| 5 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69336 | 0.78637 |
| 6 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57459 | 0.74166 |
| 7 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61434 | 0.74592 |
| 8 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62219 | 0.74521 |
| 9 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 10 | telco-customer-churn | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49117 | 0.74237 |
| 11 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.67678 | 0.76934 |
| 12 | telco-customer-churn | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69880 | 0.78992 |
| 13 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.64968 | 0.74947 |
| 14 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69812 | 0.78921 |
| 15 | telco-customer-churn | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.63804 | 0.75444 |
| 16 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 17 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60556 | 0.73527 |
| 18 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62429 | 0.74450 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.08358 | -0.04400 |
| 2 | – | 3 | paired | -0.22013 | -0.06175 |
| 4 | – | 3 | paired | -0.03884 | -0.01774 |
| 5 | – | 16 | paired | -0.05687 | -0.02981 |
| 6 | – | 3 | paired | -0.15895 | -0.06458 |
| 7 | – | 16 | paired | -0.13589 | -0.07026 |
| 8 | – | 16 | paired | -0.12804 | -0.07097 |
| 10 | – | 9 | paired | -0.25841 | -0.07026 |
| 11 | – | 9 | paired | -0.07280 | -0.04329 |
| 12 | – | 16 | paired | -0.05144 | -0.02626 |
| 13 | – | 16 | paired | -0.10056 | -0.06671 |
| 14 | – | 9 | paired | -0.05147 | -0.02342 |
| 15 | – | 3 | paired | -0.09550 | -0.05181 |
| 17 | – | 9 | paired | -0.14402 | -0.07736 |
| 18 | – | 9 | paired | -0.12530 | -0.06813 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13321 | -0.05205 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07073 | -0.04258 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12116 | -0.06388 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11371 | -0.05418 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13512 | -0.04944 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0632 | 0.0121 | – | 53248 | – |
| 2 | – | – | 0.0448 | 0.0124 | – | 28672 | – |
| 3 | – | – | 0.1308 | 0.0571 | – | – | – |
| 4 | – | – | 0.0352 | 0.0107 | – | 98304 | – |
| 5 | – | – | 0.0986 | 0.0120 | – | 45056 | – |
| 6 | – | – | 0.0438 | 0.0122 | – | 217088 | – |
| 7 | – | – | 0.0625 | 0.0121 | – | 16384 | – |
| 8 | – | – | 0.0560 | 0.0126 | – | 40960 | – |
| 9 | – | – | 0.0963 | 0.0405 | – | – | – |
| 10 | – | – | 0.0327 | 0.0125 | – | 4685824 | – |
| 11 | – | – | 0.0362 | 0.0111 | – | 40960 | – |
| 12 | – | – | 0.0781 | 0.0126 | – | 6160384 | – |
| 13 | – | – | 0.0603 | 0.0120 | – | 16384 | – |
| 14 | – | – | 0.0531 | 0.0122 | – | 16384 | – |
| 15 | – | – | 0.0476 | 0.0117 | – | 6668288 | – |
| 16 | – | – | 0.1842 | 0.0450 | – | – | – |
| 17 | – | – | 0.0321 | 0.0129 | – | 16384 | – |
| 18 | – | – | 0.0667 | 0.0126 | – | 40960 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
