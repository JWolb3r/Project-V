# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67594 | 0.77147 |
| 2 | telco-customer-churn | logistic | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72498 | 0.80270 |
| 3 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 4 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 5 | telco-customer-churn | logistic | 456 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72544 | 0.79418 |
| 6 | telco-customer-churn | logistic | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71835 | 0.79773 |
| 7 | telco-customer-churn | logistic | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73271 | 0.80270 |
| 8 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 9 | telco-customer-churn | logistic | 123 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72533 | 0.80483 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.05760 | -0.03478 |
| 2 | – | 8 | paired | -0.02525 | -0.01348 |
| 5 | – | 4 | paired | -0.02414 | -0.01845 |
| 6 | – | 3 | paired | -0.01519 | -0.00852 |
| 7 | – | 4 | paired | -0.01688 | -0.00994 |
| 9 | – | 8 | paired | -0.02490 | -0.01136 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01911 | -0.01065 |
| logistic | party_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03555 | -0.02153 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0415 | 0.0242 | – | 135168 | – |
| 2 | – | – | 0.0493 | 0.0222 | – | 6356992 | – |
| 3 | – | – | 0.1900 | 0.0694 | – | – | – |
| 4 | – | – | 0.1542 | 0.0607 | – | – | – |
| 5 | – | – | 0.0352 | 0.0256 | – | 20480 | – |
| 6 | – | – | 0.0651 | 0.0729 | – | 6660096 | – |
| 7 | – | – | 0.0488 | 0.0210 | – | 4747264 | – |
| 8 | – | – | 0.1744 | 0.0580 | – | – | – |
| 9 | – | – | 0.0846 | 0.0211 | – | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
