# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 2 | telco-customer-churn | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70604 | 0.79134 |
| 3 | telco-customer-churn | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70176 | 0.78424 |
| 4 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69989 | 0.78424 |
| 5 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52996 | 0.73385 |
| 6 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.54434 | 0.75018 |
| 7 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68313 | 0.77999 |
| 8 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 9 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66115 | 0.76579 |
| 10 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 11 | telco-customer-churn | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 12 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68446 | 0.78141 |
| 13 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.55728 | 0.74521 |
| 14 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 15 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64176 | 0.75869 |
| 16 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62064 | 0.76295 |
| 17 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 18 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 17 | paired | -0.04419 | -0.02484 |
| 3 | – | 1 | paired | -0.03178 | -0.02200 |
| 4 | – | 17 | paired | -0.05034 | -0.03194 |
| 5 | – | 1 | paired | -0.20358 | -0.07239 |
| 6 | – | 17 | paired | -0.20589 | -0.06600 |
| 7 | – | 10 | paired | -0.06646 | -0.03265 |
| 8 | – | 10 | paired | -0.32610 | -0.07807 |
| 9 | – | 10 | paired | -0.08844 | -0.04684 |
| 11 | – | 10 | paired | -0.03735 | -0.02484 |
| 12 | – | 1 | paired | -0.04908 | -0.02484 |
| 13 | – | 10 | paired | -0.19230 | -0.06742 |
| 14 | – | 17 | paired | -0.32675 | -0.08162 |
| 15 | – | 17 | paired | -0.10848 | -0.05749 |
| 16 | – | 1 | paired | -0.11290 | -0.04329 |
| 18 | – | 1 | paired | -0.31005 | -0.07168 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03778 | -0.02389 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.08390 | -0.04069 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.14909 | -0.05276 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.23442 | -0.06198 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.21272 | -0.06932 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2074 | 0.0455 | – | – | – |
| 2 | – | – | 0.0600 | 0.0185 | – | 6172672 | – |
| 3 | – | – | 0.0714 | 0.0465 | – | 6701056 | – |
| 4 | – | – | 0.0623 | 0.0114 | – | 102400 | – |
| 5 | – | – | 0.0502 | 0.0174 | – | 16384 | – |
| 6 | – | – | 0.0570 | 0.0330 | – | 24576 | – |
| 7 | – | – | 0.0432 | 0.0159 | – | 20480 | – |
| 8 | – | – | 0.0535 | 0.0166 | – | 28672 | – |
| 9 | – | – | 0.0663 | 0.0179 | – | 24576 | – |
| 10 | – | – | 0.2266 | 0.0609 | – | – | – |
| 11 | – | – | 0.0516 | 0.0126 | – | 6062080 | – |
| 12 | – | – | 0.0807 | 0.0156 | – | 36864 | – |
| 13 | – | – | 0.0559 | 0.0177 | – | 20480 | – |
| 14 | – | – | 0.0468 | 0.0184 | – | 0 | – |
| 15 | – | – | 0.0487 | 0.0151 | – | 16384 | – |
| 16 | – | – | 0.0528 | 0.0173 | – | 36864 | – |
| 17 | – | – | 0.2274 | 0.0388 | – | – | – |
| 18 | – | – | 0.0591 | 0.0215 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
