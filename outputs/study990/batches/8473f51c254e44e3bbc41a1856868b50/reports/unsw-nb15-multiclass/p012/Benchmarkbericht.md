# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21649 | 0.57471 |
| 2 | unsw-nb15-multiclass | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29080 | 0.66514 |
| 3 | unsw-nb15-multiclass | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24620 | 0.62373 |
| 4 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.23261 | 0.59375 |
| 5 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 6 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 7 | unsw-nb15-multiclass | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30267 | 0.67182 |
| 8 | unsw-nb15-multiclass | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.23210 | 0.56840 |
| 9 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 10 | unsw-nb15-multiclass | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.25325 | 0.59791 |
| 11 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.19865 | 0.56927 |
| 12 | unsw-nb15-multiclass | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.28599 | 0.64210 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.13221 | -0.14523 |
| 2 | – | 9 | paired | -0.05791 | -0.05480 |
| 3 | – | 5 | paired | -0.10162 | -0.09362 |
| 4 | – | 5 | paired | -0.11521 | -0.12360 |
| 7 | – | 6 | paired | -0.04677 | -0.04582 |
| 8 | – | 9 | paired | -0.11661 | -0.15154 |
| 10 | – | 6 | paired | -0.09620 | -0.11974 |
| 11 | – | 6 | paired | -0.15079 | -0.14837 |
| 12 | – | 5 | paired | -0.06183 | -0.07524 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08833 | -0.09700 |
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07198 | -0.08326 |
| logistic | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13274 | -0.13907 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.1562 | 0.5911 | – | 24825856 | – |
| 2 | – | – | 25.4483 | 2.1375 | – | 4456448 | – |
| 3 | – | – | 24.2756 | 1.9647 | – | 3448832 | – |
| 4 | – | – | 9.8105 | 0.6713 | – | 24928256 | – |
| 5 | – | – | 48.1057 | 2.1245 | – | – | – |
| 6 | – | – | 50.1913 | 2.2861 | – | – | – |
| 7 | – | – | 21.5876 | 1.6258 | – | 4931584 | – |
| 8 | – | – | 9.4872 | 1.2378 | – | 3444736 | – |
| 9 | – | – | 39.8298 | 1.8801 | – | – | – |
| 10 | – | – | 6.6489 | 0.8122 | – | 5963776 | – |
| 11 | – | – | 10.7309 | 0.7408 | – | 23322624 | – |
| 12 | – | – | 9.4475 | 0.7652 | – | 3448832 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
