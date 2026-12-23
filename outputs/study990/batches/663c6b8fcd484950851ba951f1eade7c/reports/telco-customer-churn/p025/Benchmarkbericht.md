# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 2 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61502 | 0.76011 |
| 3 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.68636 | 0.78495 |
| 4 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70350 | 0.79205 |
| 5 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69574 | 0.77786 |
| 6 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.72069 | 0.79773 |
| 7 | telco-customer-churn | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.68379 | 0.78070 |
| 8 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 9 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67630 | 0.76082 |
| 10 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70662 | 0.79063 |
| 11 | telco-customer-churn | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65873 | 0.76224 |
| 12 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70384 | 0.77715 |
| 13 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65496 | 0.76508 |
| 14 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 15 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69128 | 0.78637 |
| 16 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67942 | 0.77147 |
| 17 | telco-customer-churn | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66423 | 0.77005 |
| 18 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62732 | 0.75018 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.11852 | -0.04613 |
| 3 | – | 14 | paired | -0.06388 | -0.03123 |
| 4 | – | 14 | paired | -0.04673 | -0.02413 |
| 5 | – | 1 | paired | -0.03780 | -0.02839 |
| 6 | – | 8 | paired | -0.02890 | -0.01490 |
| 7 | – | 1 | paired | -0.04975 | -0.02555 |
| 9 | – | 8 | paired | -0.07329 | -0.05181 |
| 10 | – | 8 | paired | -0.04297 | -0.02200 |
| 11 | – | 8 | paired | -0.09086 | -0.05039 |
| 12 | – | 14 | paired | -0.04640 | -0.03903 |
| 13 | – | 1 | paired | -0.07858 | -0.04116 |
| 15 | – | 1 | paired | -0.04226 | -0.01987 |
| 16 | – | 14 | paired | -0.07081 | -0.04471 |
| 17 | – | 14 | paired | -0.08601 | -0.04613 |
| 18 | – | 8 | paired | -0.12227 | -0.06246 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07554 | -0.04069 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03919 | -0.02460 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06894 | -0.03833 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07743 | -0.03762 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07192 | -0.04140 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1392 | 0.0291 | – | – | – |
| 2 | – | – | 0.0358 | 0.0177 | – | 28672 | – |
| 3 | – | – | 0.0447 | 0.0174 | – | 155648 | – |
| 4 | – | – | 0.0353 | 0.0153 | – | 16384 | – |
| 5 | – | – | 0.0514 | 0.0155 | – | 77824 | – |
| 6 | – | – | 0.0505 | 0.0196 | – | 20480 | – |
| 7 | – | – | 0.0628 | 0.0181 | – | 6643712 | – |
| 8 | – | – | 0.1225 | 0.0421 | – | – | – |
| 9 | – | – | 0.0559 | 0.0171 | – | 28672 | – |
| 10 | – | – | 0.0662 | 0.0163 | – | 32768 | – |
| 11 | – | – | 0.0370 | 0.0194 | – | 4898816 | – |
| 12 | – | – | 0.0570 | 0.0163 | – | 45056 | – |
| 13 | – | – | 0.0379 | 0.0173 | – | 221184 | – |
| 14 | – | – | 0.1340 | 0.0706 | – | – | – |
| 15 | – | – | 0.0676 | 0.0169 | – | 36864 | – |
| 16 | – | – | 0.0414 | 0.0166 | – | 94208 | – |
| 17 | – | – | 0.0952 | 0.0182 | – | 5865472 | – |
| 18 | – | – | 0.0332 | 0.0261 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
