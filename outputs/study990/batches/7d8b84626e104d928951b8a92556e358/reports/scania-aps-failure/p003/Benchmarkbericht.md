# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.79244 | 0.98487 |
| 2 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 3 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86585 | 0.98900 |
| 4 | scania-aps-failure | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.76887 | 0.98419 |
| 5 | scania-aps-failure | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.78805 | 0.98494 |
| 6 | scania-aps-failure | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86794 | 0.98919 |
| 7 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 8 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 9 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85655 | 0.98838 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.09235 | -0.00538 |
| 3 | – | 8 | paired | -0.01269 | -0.00075 |
| 4 | – | 8 | paired | -0.10967 | -0.00556 |
| 5 | – | 2 | paired | -0.08910 | -0.00481 |
| 6 | – | 7 | paired | -0.01685 | -0.00106 |
| 9 | – | 2 | paired | -0.02060 | -0.00138 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04188 | -0.00250 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07187 | -0.00381 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.4119 | 0.1792 | – | 5062656 | – |
| 2 | – | – | 6.2077 | 0.1944 | – | – | – |
| 3 | – | – | 1.8374 | 0.3529 | – | 5148672 | – |
| 4 | – | – | 2.0939 | 0.2709 | – | 23719936 | – |
| 5 | – | – | 1.3246 | 0.2225 | – | 23920640 | – |
| 6 | – | – | 1.8314 | 0.1472 | – | 24453120 | – |
| 7 | – | – | 3.9970 | 0.3409 | – | – | – |
| 8 | – | – | 4.7054 | 0.3737 | – | – | – |
| 9 | – | – | 3.1292 | 0.2517 | – | 3452928 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
