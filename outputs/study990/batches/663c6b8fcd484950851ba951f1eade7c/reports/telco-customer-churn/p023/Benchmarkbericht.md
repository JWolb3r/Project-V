# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 3 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.53214 | 0.73031 |
| 4 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67488 | 0.75444 |
| 5 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62960 | 0.74663 |
| 6 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63962 | 0.76437 |
| 7 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68088 | 0.78070 |
| 8 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 9 | telco-customer-churn | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65619 | 0.75940 |
| 10 | telco-customer-churn | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68410 | 0.77218 |
| 11 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65467 | 0.76295 |
| 12 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 13 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 14 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69337 | 0.78211 |
| 15 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.55696 | 0.74095 |
| 16 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66333 | 0.76650 |
| 17 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61345 | 0.76082 |
| 18 | telco-customer-churn | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.44002 | 0.72605 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 13 | paired | -0.32675 | -0.08162 |
| 3 | – | 8 | paired | -0.21745 | -0.08233 |
| 4 | – | 8 | paired | -0.07471 | -0.05820 |
| 5 | – | 2 | paired | -0.10394 | -0.05962 |
| 6 | – | 13 | paired | -0.11062 | -0.05181 |
| 7 | – | 8 | paired | -0.06870 | -0.03194 |
| 9 | – | 13 | paired | -0.09404 | -0.05678 |
| 10 | – | 2 | paired | -0.04944 | -0.03407 |
| 11 | – | 2 | paired | -0.07887 | -0.04329 |
| 12 | – | 2 | paired | -0.31005 | -0.07168 |
| 14 | – | 13 | paired | -0.05686 | -0.03407 |
| 15 | – | 13 | paired | -0.19327 | -0.07523 |
| 16 | – | 8 | paired | -0.08626 | -0.04613 |
| 17 | – | 2 | paired | -0.12009 | -0.04542 |
| 18 | – | 8 | paired | -0.30957 | -0.08659 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08235 | -0.04661 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.28475 | -0.07854 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12736 | -0.05086 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08807 | -0.05110 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15102 | -0.05914 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0362 | 0.0155 | – | 24576 | – |
| 2 | – | – | 0.1862 | 0.0621 | – | – | – |
| 3 | – | – | 0.0424 | 0.0125 | – | 16384 | – |
| 4 | – | – | 0.0375 | 0.0151 | – | 20480 | – |
| 5 | – | – | 0.0744 | 0.0124 | – | 49152 | – |
| 6 | – | – | 0.0894 | 0.0166 | – | 184320 | – |
| 7 | – | – | 0.0445 | 0.0136 | – | 28672 | – |
| 8 | – | – | 0.1766 | 0.0269 | – | – | – |
| 9 | – | – | 0.0382 | 0.0165 | – | 6316032 | – |
| 10 | – | – | 0.0390 | 0.0165 | – | 6688768 | – |
| 11 | – | – | 0.0744 | 0.0142 | – | 49152 | – |
| 12 | – | – | 0.0338 | 0.0169 | – | 32768 | – |
| 13 | – | – | 0.2470 | 0.0370 | – | – | – |
| 14 | – | – | 0.0412 | 0.0127 | – | 167936 | – |
| 15 | – | – | 0.0425 | 0.0139 | – | 40960 | – |
| 16 | – | – | 0.0492 | 0.0135 | – | 24576 | – |
| 17 | – | – | 0.0875 | 0.0143 | – | 20480 | – |
| 18 | – | – | 0.0341 | 0.0162 | – | 4669440 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
