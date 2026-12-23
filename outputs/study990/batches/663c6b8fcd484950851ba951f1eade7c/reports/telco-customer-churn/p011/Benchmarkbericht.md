# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71942 | 0.79702 |
| 2 | telco-customer-churn | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74078 | 0.80979 |
| 3 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 4 | telco-customer-churn | logistic | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71412 | 0.79276 |
| 5 | telco-customer-churn | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72242 | 0.80128 |
| 6 | telco-customer-churn | logistic | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66256 | 0.76650 |
| 7 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 8 | telco-customer-churn | logistic | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72964 | 0.80625 |
| 9 | telco-customer-churn | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65207 | 0.76934 |
| 10 | telco-customer-churn | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.63991 | 0.76366 |
| 11 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 12 | telco-customer-churn | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72440 | 0.79418 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.01412 | -0.00923 |
| 2 | – | 7 | paired | -0.00880 | -0.00284 |
| 4 | – | 7 | paired | -0.03546 | -0.01987 |
| 5 | – | 11 | paired | -0.02782 | -0.01490 |
| 6 | – | 3 | paired | -0.07098 | -0.03974 |
| 8 | – | 11 | paired | -0.02059 | -0.00994 |
| 9 | – | 3 | paired | -0.08147 | -0.03691 |
| 10 | – | 11 | paired | -0.11032 | -0.05252 |
| 12 | – | 7 | paired | -0.02519 | -0.01845 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04482 | -0.02342 |
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04442 | -0.02153 |
| logistic | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04235 | -0.02318 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0589 | 0.0348 | – | 327680 | – |
| 2 | – | – | 0.0516 | 0.0337 | – | 114688 | – |
| 3 | – | – | 0.1984 | 0.1060 | – | – | – |
| 4 | – | – | 0.0475 | 0.0363 | – | 5808128 | – |
| 5 | – | – | 0.0481 | 0.0328 | – | 16384 | – |
| 6 | – | – | 0.0708 | 0.1017 | – | 6631424 | – |
| 7 | – | – | 0.1743 | 0.0412 | – | – | – |
| 8 | – | – | 0.0839 | 0.0312 | – | 5701632 | – |
| 9 | – | – | 0.0788 | 0.2243 | – | 65536 | – |
| 10 | – | – | 0.0582 | 0.0289 | – | 24576 | – |
| 11 | – | – | 0.2276 | 0.1207 | – | – | – |
| 12 | – | – | 0.0662 | 0.0367 | – | 167936 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
