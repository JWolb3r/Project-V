# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.20042 | 0.56162 |
| 2 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25100 | 0.60256 |
| 3 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.23467 | 0.58694 |
| 4 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31263 | 0.69467 |
| 5 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25506 | 0.63744 |
| 6 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 7 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.23268 | 0.59464 |
| 8 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25276 | 0.61936 |
| 9 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 10 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 11 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29339 | 0.64430 |
| 12 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.28571 | 0.65289 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.14740 | -0.15573 |
| 2 | – | 9 | paired | -0.09844 | -0.11508 |
| 3 | – | 6 | paired | -0.11316 | -0.13040 |
| 4 | – | 9 | paired | -0.03681 | -0.02297 |
| 5 | – | 9 | paired | -0.09439 | -0.08020 |
| 7 | – | 10 | paired | -0.11602 | -0.12530 |
| 8 | – | 10 | paired | -0.09594 | -0.10058 |
| 11 | – | 6 | paired | -0.05443 | -0.07305 |
| 12 | – | 10 | paired | -0.06299 | -0.06705 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09018 | -0.09255 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06909 | -0.07377 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.11393 | -0.12380 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.1140 | 1.1534 | – | 3952640 | – |
| 2 | – | – | 8.9135 | 0.7417 | – | 5529600 | – |
| 3 | – | – | 6.7100 | 0.6633 | – | 26427392 | – |
| 4 | – | – | 33.1417 | 1.6275 | – | 4788224 | – |
| 5 | – | – | 9.0645 | 1.1724 | – | 24821760 | – |
| 6 | – | – | 41.0054 | 2.1140 | – | – | – |
| 7 | – | – | 10.3595 | 0.7281 | – | 3190784 | – |
| 8 | – | – | 8.4154 | 1.3433 | – | 3923968 | – |
| 9 | – | – | 48.9442 | 2.0302 | – | – | – |
| 10 | – | – | 45.2811 | 2.4501 | – | – | – |
| 11 | – | – | 23.2796 | 2.3580 | – | 3330048 | – |
| 12 | – | – | 24.2755 | 1.4959 | – | 25034752 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
