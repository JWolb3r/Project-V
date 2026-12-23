# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 2 | credit-card-fraud | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.79342 | 0.99909 |
| 3 | credit-card-fraud | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60856 | 0.99861 |
| 4 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.80687 | 0.99914 |
| 5 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.81560 | 0.99926 |
| 6 | credit-card-fraud | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64553 | 0.99881 |
| 7 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 8 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |
| 9 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.79578 | 0.99910 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.02698 | -0.00009 |
| 3 | – | 1 | paired | -0.21184 | -0.00056 |
| 4 | – | 8 | paired | -0.01353 | -0.00004 |
| 5 | – | 7 | paired | -0.00480 | +0.00009 |
| 6 | – | 8 | paired | -0.17487 | -0.00037 |
| 9 | – | 1 | paired | -0.02463 | -0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01432 | -0.00001 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.13790 | -0.00034 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3479 | 0.4210 | – | – | – |
| 2 | – | – | 0.5499 | 0.2608 | – | 9732096 | – |
| 3 | – | – | 1.0031 | 0.2945 | – | 11960320 | – |
| 4 | – | – | 0.5093 | 0.2368 | – | 8601600 | – |
| 5 | – | – | 0.4974 | 0.2334 | – | 7483392 | – |
| 6 | – | – | 0.8006 | 0.2358 | – | 10575872 | – |
| 7 | – | – | 1.3893 | 0.2448 | – | – | – |
| 8 | – | – | 1.2210 | 0.2646 | – | – | – |
| 9 | – | – | 0.5698 | 0.1955 | – | 7430144 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
