# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.33673 | 0.71025 |
| 2 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 3 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.26275 | 0.60601 |
| 4 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32387 | 0.68188 |
| 5 | unsw-nb15-multiclass | logistic | 456 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.28232 | 0.67519 |
| 6 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 7 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 8 | unsw-nb15-multiclass | logistic | 42 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.26179 | 0.61603 |
| 9 | unsw-nb15-multiclass | logistic | 123 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32838 | 0.70770 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.01198 | -0.00969 |
| 3 | – | 2 | paired | -0.08507 | -0.11134 |
| 4 | – | 6 | paired | -0.02557 | -0.03577 |
| 5 | – | 6 | paired | -0.06712 | -0.04246 |
| 8 | – | 7 | paired | -0.08692 | -0.10391 |
| 9 | – | 2 | paired | -0.01944 | -0.00964 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04087 | -0.05227 |
| logistic | party_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05783 | -0.05201 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 31.5982 | 2.0669 | – | 25493504 | – |
| 2 | – | – | 44.7651 | 2.0951 | – | – | – |
| 3 | – | – | 9.5853 | 0.9471 | – | 23314432 | – |
| 4 | – | – | 34.1577 | 1.6867 | – | 24961024 | – |
| 5 | – | – | 10.4627 | 0.9655 | – | 3469312 | – |
| 6 | – | – | 50.4013 | 2.0667 | – | – | – |
| 7 | – | – | 51.3632 | 2.0945 | – | – | – |
| 8 | – | – | 13.4317 | 1.2399 | – | 3063808 | – |
| 9 | – | – | 29.6748 | 2.0369 | – | 3903488 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
