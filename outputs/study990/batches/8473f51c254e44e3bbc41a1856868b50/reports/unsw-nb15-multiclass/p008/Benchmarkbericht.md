# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.27724 | 0.62542 |
| 2 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 3 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.27264 | 0.64664 |
| 4 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 5 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.29943 | 0.68396 |
| 6 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.25659 | 0.66532 |
| 7 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 8 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.28007 | 0.65382 |
| 9 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.30655 | 0.64683 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.07058 | -0.09193 |
| 3 | – | 4 | paired | -0.07681 | -0.07101 |
| 5 | – | 7 | paired | -0.04927 | -0.03598 |
| 6 | – | 2 | paired | -0.09123 | -0.05203 |
| 8 | – | 7 | paired | -0.06864 | -0.06612 |
| 9 | – | 4 | paired | -0.04289 | -0.07082 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.07201 | -0.07635 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06113 | -0.05294 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.8989 | 0.5496 | – | 3395584 | – |
| 2 | – | – | 48.2973 | 2.0533 | – | – | – |
| 3 | – | – | 12.6523 | 0.8671 | – | 3977216 | – |
| 4 | – | – | 50.3530 | 1.8686 | – | – | – |
| 5 | – | – | 37.0669 | 1.9886 | – | 25251840 | – |
| 6 | – | – | 35.3897 | 2.0633 | – | 23089152 | – |
| 7 | – | – | 48.2725 | 1.8637 | – | – | – |
| 8 | – | – | 11.9003 | 0.8151 | – | 3502080 | – |
| 9 | – | – | 27.7211 | 1.7485 | – | 24600576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
