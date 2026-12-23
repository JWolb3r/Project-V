# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 3 | forest-cover-type | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51264 | 0.71396 |
| 4 | forest-cover-type | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50587 | 0.72059 |
| 5 | forest-cover-type | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.20059 | 0.56490 |
| 6 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 7 | forest-cover-type | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49944 | 0.70798 |
| 8 | forest-cover-type | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.19616 | 0.54308 |
| 9 | forest-cover-type | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.22019 | 0.53345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 1 | paired | -0.02399 | -0.01013 |
| 4 | – | 6 | paired | -0.02416 | -0.00577 |
| 5 | – | 1 | paired | -0.33603 | -0.15919 |
| 7 | – | 2 | paired | -0.03577 | -0.01657 |
| 8 | – | 6 | paired | -0.33386 | -0.18329 |
| 9 | – | 2 | paired | -0.31502 | -0.19110 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12106 | -0.06900 |
| logistic | party_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.23522 | -0.11968 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 50.4611 | 0.9885 | – | – | – |
| 2 | – | – | 51.5860 | 0.7766 | – | – | – |
| 3 | – | – | 30.8697 | 0.6876 | – | 25649152 | – |
| 4 | – | – | 30.7524 | 0.8696 | – | 27181056 | – |
| 5 | – | – | 11.2353 | 0.9136 | – | 19419136 | – |
| 6 | – | – | 43.2001 | 0.9339 | – | – | – |
| 7 | – | – | 25.8520 | 0.9335 | – | 12091392 | – |
| 8 | – | – | 11.1767 | 0.8768 | – | 14389248 | – |
| 9 | – | – | 22.4716 | 0.8249 | – | 20291584 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
