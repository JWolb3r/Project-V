# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 2 | telco-customer-churn | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71273 | 0.79631 |
| 3 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63944 | 0.74379 |
| 4 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70220 | 0.79276 |
| 5 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 6 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63367 | 0.75444 |
| 7 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69457 | 0.79205 |
| 8 | telco-customer-churn | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72498 | 0.80270 |
| 9 | telco-customer-churn | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71251 | 0.79418 |
| 10 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69117 | 0.78850 |
| 11 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 12 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51632 | 0.73527 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 11 | paired | -0.03751 | -0.01987 |
| 3 | – | 5 | paired | -0.11014 | -0.06884 |
| 4 | – | 11 | paired | -0.04804 | -0.02342 |
| 6 | – | 5 | paired | -0.11592 | -0.05820 |
| 7 | – | 11 | paired | -0.05566 | -0.02413 |
| 8 | – | 1 | paired | -0.00856 | -0.00355 |
| 9 | – | 5 | paired | -0.03708 | -0.01845 |
| 10 | – | 1 | paired | -0.04237 | -0.01774 |
| 12 | – | 1 | paired | -0.21722 | -0.07097 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06685 | -0.03667 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.12960 | -0.05110 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02771 | -0.01396 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2089 | 0.0424 | – | – | – |
| 2 | – | – | 0.0401 | 0.0161 | – | 5926912 | – |
| 3 | – | – | 0.0399 | 0.0153 | – | 24576 | – |
| 4 | – | – | 0.0670 | 0.0136 | – | 16384 | – |
| 5 | – | – | 0.1272 | 0.0244 | – | – | – |
| 6 | – | – | 0.0491 | 0.0138 | – | 40960 | – |
| 7 | – | – | 0.0393 | 0.0135 | – | 49152 | – |
| 8 | – | – | 0.0493 | 0.0155 | – | 6705152 | – |
| 9 | – | – | 0.0836 | 0.0153 | – | 6377472 | – |
| 10 | – | – | 0.0452 | 0.0135 | – | 20480 | – |
| 11 | – | – | 0.2047 | 0.0380 | – | – | – |
| 12 | – | – | 0.0357 | 0.0148 | – | 77824 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
