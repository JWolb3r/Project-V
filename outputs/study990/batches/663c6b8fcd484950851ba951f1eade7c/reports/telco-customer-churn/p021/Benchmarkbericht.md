# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68677 | 0.78850 |
| 2 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 3 | telco-customer-churn | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.66716 | 0.76579 |
| 4 | telco-customer-churn | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67838 | 0.77644 |
| 5 | telco-customer-churn | logistic | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.62356 | 0.75231 |
| 6 | telco-customer-churn | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63866 | 0.76224 |
| 7 | telco-customer-churn | logistic | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.62262 | 0.76650 |
| 8 | telco-customer-churn | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71016 | 0.79560 |
| 9 | telco-customer-churn | logistic | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.44109 | 0.73456 |
| 10 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 11 | telco-customer-churn | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67501 | 0.75869 |
| 12 | telco-customer-churn | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60867 | 0.74024 |
| 13 | telco-customer-churn | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69673 | 0.79134 |
| 14 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 15 | telco-customer-churn | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68343 | 0.77289 |
| 16 | telco-customer-churn | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72517 | 0.80057 |
| 17 | telco-customer-churn | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.66040 | 0.75586 |
| 18 | telco-customer-churn | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.62760 | 0.75373 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.04677 | -0.01774 |
| 3 | – | 2 | paired | -0.06638 | -0.04045 |
| 4 | – | 2 | paired | -0.05516 | -0.02981 |
| 5 | – | 14 | paired | -0.12667 | -0.06388 |
| 6 | – | 2 | paired | -0.09488 | -0.04400 |
| 7 | – | 2 | paired | -0.11092 | -0.03974 |
| 8 | – | 14 | paired | -0.04008 | -0.02058 |
| 9 | – | 10 | paired | -0.30850 | -0.07807 |
| 11 | – | 10 | paired | -0.07458 | -0.05394 |
| 12 | – | 10 | paired | -0.14092 | -0.07239 |
| 13 | – | 14 | paired | -0.05351 | -0.02484 |
| 15 | – | 14 | paired | -0.06680 | -0.04329 |
| 16 | – | 10 | paired | -0.02441 | -0.01207 |
| 17 | – | 10 | paired | -0.08918 | -0.05678 |
| 18 | – | 14 | paired | -0.12264 | -0.06246 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18203 | -0.06056 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06984 | -0.03951 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09273 | -0.05323 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08040 | -0.03833 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04879 | -0.02839 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0616 | 0.0170 | – | 233472 | – |
| 2 | – | – | 0.1737 | 0.1121 | – | – | – |
| 3 | – | – | 0.0435 | 0.0135 | – | 16384 | – |
| 4 | – | – | 0.0359 | 0.0144 | – | 16384 | – |
| 5 | – | – | 0.0661 | 0.0172 | – | 5009408 | – |
| 6 | – | – | 0.0496 | 0.0162 | – | 167936 | – |
| 7 | – | – | 0.0501 | 0.0151 | – | 6742016 | – |
| 8 | – | – | 0.0474 | 0.0177 | – | 28672 | – |
| 9 | – | – | 0.0509 | 0.0163 | – | 4775936 | – |
| 10 | – | – | 0.1068 | 0.0505 | – | – | – |
| 11 | – | – | 0.0392 | 0.0168 | – | 16384 | – |
| 12 | – | – | 0.0375 | 0.0188 | – | 24576 | – |
| 13 | – | – | 0.2135 | 0.0168 | – | 20480 | – |
| 14 | – | – | 0.0992 | 0.0646 | – | – | – |
| 15 | – | – | 0.0308 | 0.0168 | – | 16384 | – |
| 16 | – | – | 0.2020 | 0.0137 | – | 20480 | – |
| 17 | – | – | 0.0356 | 0.0155 | – | 16384 | – |
| 18 | – | – | 0.0396 | 0.0158 | – | 36864 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
