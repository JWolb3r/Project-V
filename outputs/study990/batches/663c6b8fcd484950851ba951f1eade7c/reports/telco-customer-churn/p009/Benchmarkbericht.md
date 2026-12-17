# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 2 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68275 | 0.77360 |
| 3 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65741 | 0.77147 |
| 4 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 5 | telco-customer-churn | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71894 | 0.79418 |
| 6 | telco-customer-churn | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.74557 | 0.81405 |
| 7 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.73089 | 0.80412 |
| 8 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 9 | telco-customer-churn | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71673 | 0.79915 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.05079 | -0.03265 |
| 3 | – | 8 | paired | -0.09283 | -0.04471 |
| 5 | – | 4 | paired | -0.03064 | -0.01845 |
| 6 | – | 8 | paired | -0.00467 | -0.00213 |
| 7 | – | 4 | paired | -0.01870 | -0.00852 |
| 9 | – | 1 | paired | -0.01681 | -0.00710 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05411 | -0.02863 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01737 | -0.00923 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1800 | 0.0818 | – | – | – |
| 2 | – | – | 0.0592 | 0.0229 | – | 258048 | – |
| 3 | – | – | 0.0791 | 0.0223 | – | 16384 | – |
| 4 | – | – | 0.2282 | 0.0743 | – | – | – |
| 5 | – | – | 0.0374 | 0.0209 | – | 5685248 | – |
| 6 | – | – | 0.0441 | 0.0220 | – | 5316608 | – |
| 7 | – | – | 0.0368 | 0.0220 | – | 28672 | – |
| 8 | – | – | 0.1459 | 0.0277 | – | – | – |
| 9 | – | – | 0.0454 | 0.0248 | – | 6742016 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
