# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69185 | 0.78921 |
| 2 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69430 | 0.77502 |
| 3 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 4 | telco-customer-churn | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65577 | 0.76508 |
| 5 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.67874 | 0.77999 |
| 6 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 7 | telco-customer-churn | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62906 | 0.76437 |
| 8 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51227 | 0.72889 |
| 9 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66249 | 0.76224 |
| 10 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 11 | telco-customer-churn | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64592 | 0.77147 |
| 12 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71438 | 0.79063 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 10 | paired | -0.05839 | -0.02697 |
| 2 | – | 3 | paired | -0.03924 | -0.03123 |
| 4 | – | 6 | paired | -0.09381 | -0.04755 |
| 5 | – | 10 | paired | -0.07150 | -0.03620 |
| 7 | – | 3 | paired | -0.10448 | -0.04187 |
| 8 | – | 6 | paired | -0.23731 | -0.08375 |
| 9 | – | 3 | paired | -0.07105 | -0.04400 |
| 11 | – | 10 | paired | -0.10431 | -0.04471 |
| 12 | – | 6 | paired | -0.03520 | -0.02200 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12225 | -0.05157 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04864 | -0.02981 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10087 | -0.04471 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0556 | 0.0297 | – | 20480 | – |
| 2 | – | – | 0.0850 | 0.0282 | – | 266240 | – |
| 3 | – | – | 0.3332 | 0.1605 | – | – | – |
| 4 | – | – | 0.0550 | 0.0265 | – | 5632000 | – |
| 5 | – | – | 0.0519 | 0.0201 | – | 24576 | – |
| 6 | – | – | 0.2323 | 0.3110 | – | – | – |
| 7 | – | – | 0.0569 | 0.0345 | – | 6680576 | – |
| 8 | – | – | 0.0556 | 0.0340 | – | 77824 | – |
| 9 | – | – | 0.0949 | 0.0240 | – | 184320 | – |
| 10 | – | – | 0.1829 | 0.1063 | – | – | – |
| 11 | – | – | 0.0929 | 0.0295 | – | 5267456 | – |
| 12 | – | – | 0.0606 | 0.0267 | – | 139264 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
