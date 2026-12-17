# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 2 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58078 | 0.74024 |
| 3 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47530 | 0.73172 |
| 4 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 5 | telco-customer-churn | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73860 | 0.80554 |
| 6 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.66121 | 0.76934 |
| 7 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63424 | 0.76579 |
| 8 | telco-customer-churn | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72824 | 0.80199 |
| 9 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63995 | 0.76579 |
| 10 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64351 | 0.76366 |
| 11 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59599 | 0.74095 |
| 12 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.52075 | 0.73953 |
| 13 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 14 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58883 | 0.73882 |
| 15 | telco-customer-churn | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71526 | 0.79702 |
| 16 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49964 | 0.73385 |
| 17 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62279 | 0.74592 |
| 18 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63838 | 0.76721 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.16881 | -0.07239 |
| 3 | – | 4 | paired | -0.27429 | -0.08091 |
| 5 | – | 4 | paired | -0.01098 | -0.00710 |
| 6 | – | 4 | paired | -0.08837 | -0.04329 |
| 7 | – | 1 | paired | -0.09930 | -0.04045 |
| 8 | – | 1 | paired | -0.00530 | -0.00426 |
| 9 | – | 13 | paired | -0.11029 | -0.05039 |
| 10 | – | 4 | paired | -0.10607 | -0.04897 |
| 11 | – | 13 | paired | -0.15425 | -0.07523 |
| 12 | – | 1 | paired | -0.21279 | -0.06671 |
| 14 | – | 1 | paired | -0.14471 | -0.06742 |
| 15 | – | 13 | paired | -0.03497 | -0.01916 |
| 16 | – | 13 | paired | -0.25060 | -0.08233 |
| 17 | – | 1 | paired | -0.11075 | -0.06033 |
| 18 | – | 13 | paired | -0.11186 | -0.04897 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14179 | -0.06293 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.21378 | -0.07428 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.09932 | -0.04471 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01709 | -0.01017 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.15581 | -0.06388 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2095 | 0.0460 | – | – | – |
| 2 | – | – | 0.0715 | 0.0251 | – | 20480 | – |
| 3 | – | – | 0.0835 | 0.0264 | – | 16384 | – |
| 4 | – | – | 0.1486 | 0.0869 | – | – | – |
| 5 | – | – | 0.0608 | 0.0286 | – | 5517312 | – |
| 6 | – | – | 0.0532 | 0.0219 | – | 20480 | – |
| 7 | – | – | 0.0648 | 0.0320 | – | 20480 | – |
| 8 | – | – | 0.0644 | 0.0272 | – | 6684672 | – |
| 9 | – | – | 0.0677 | 0.0280 | – | 20480 | – |
| 10 | – | – | 0.0436 | 0.0277 | – | 86016 | – |
| 11 | – | – | 0.0512 | 0.0229 | – | 16384 | – |
| 12 | – | – | 0.0574 | 0.0151 | – | 167936 | – |
| 13 | – | – | 0.1667 | 0.0690 | – | – | – |
| 14 | – | – | 0.0712 | 0.0384 | – | 20480 | – |
| 15 | – | – | 0.0588 | 0.0172 | – | 4870144 | – |
| 16 | – | – | 0.0494 | 0.0265 | – | 20480 | – |
| 17 | – | – | 0.0476 | 0.0345 | – | 24576 | – |
| 18 | – | – | 0.0417 | 0.0235 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
