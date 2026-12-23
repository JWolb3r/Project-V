# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 2 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61104 | 0.75160 |
| 3 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 4 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70724 | 0.79063 |
| 5 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64641 | 0.76011 |
| 6 | telco-customer-churn | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72657 | 0.80199 |
| 7 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 8 | telco-customer-churn | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71431 | 0.79418 |
| 9 | telco-customer-churn | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72408 | 0.79063 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.13920 | -0.06458 |
| 4 | – | 3 | paired | -0.04234 | -0.02200 |
| 5 | – | 1 | paired | -0.08713 | -0.04613 |
| 6 | – | 7 | paired | -0.02367 | -0.01419 |
| 8 | – | 1 | paired | -0.01923 | -0.01207 |
| 9 | – | 3 | paired | -0.02551 | -0.02200 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08956 | -0.04424 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02280 | -0.01609 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2266 | 0.0970 | – | – | – |
| 2 | – | – | 0.0518 | 0.0318 | – | 4096 | – |
| 3 | – | – | 0.2448 | 0.0476 | – | – | – |
| 4 | – | – | 0.1518 | 0.0164 | – | 106496 | – |
| 5 | – | – | 0.0757 | 0.0298 | – | 102400 | – |
| 6 | – | – | 0.0635 | 0.0255 | – | 6180864 | – |
| 7 | – | – | 0.3125 | 0.0576 | – | – | – |
| 8 | – | – | 0.0676 | 0.0306 | – | 6647808 | – |
| 9 | – | – | 0.0398 | 0.0242 | – | 5029888 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
