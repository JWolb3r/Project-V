# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.19287 | 0.51850 |
| 2 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 3 | forest-cover-type | logistic | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23096 | 0.54593 |
| 4 | forest-cover-type | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.18817 | 0.52079 |
| 5 | forest-cover-type | logistic | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.25140 | 0.55318 |
| 6 | forest-cover-type | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.26410 | 0.52225 |
| 7 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 8 | forest-cover-type | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.19863 | 0.51711 |
| 9 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 10 | forest-cover-type | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35114 | 0.67356 |
| 11 | forest-cover-type | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.38352 | 0.66867 |
| 12 | forest-cover-type | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35934 | 0.68081 |
| 13 | forest-cover-type | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.19957 | 0.55431 |
| 14 | forest-cover-type | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23657 | 0.56681 |
| 15 | forest-cover-type | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.24811 | 0.55019 |
| 16 | forest-cover-type | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.26770 | 0.53497 |
| 17 | forest-cover-type | logistic | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.21420 | 0.52717 |
| 18 | forest-cover-type | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.18183 | 0.51962 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.34234 | -0.20604 |
| 3 | – | 7 | paired | -0.30425 | -0.17861 |
| 4 | – | 9 | paired | -0.34185 | -0.20558 |
| 5 | – | 9 | paired | -0.27863 | -0.17319 |
| 6 | – | 2 | paired | -0.27253 | -0.20184 |
| 8 | – | 9 | paired | -0.33140 | -0.20925 |
| 10 | – | 9 | paired | -0.17888 | -0.05280 |
| 11 | – | 2 | paired | -0.15310 | -0.05541 |
| 12 | – | 7 | paired | -0.17588 | -0.04373 |
| 13 | – | 7 | paired | -0.33564 | -0.17023 |
| 14 | – | 2 | paired | -0.30006 | -0.15728 |
| 15 | – | 9 | paired | -0.28191 | -0.17617 |
| 16 | – | 7 | paired | -0.26752 | -0.18957 |
| 17 | – | 2 | paired | -0.32242 | -0.19691 |
| 18 | – | 2 | paired | -0.35480 | -0.20447 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19983 | -0.09926 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26342 | -0.15038 |
| logistic | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.30177 | -0.18290 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.34284 | -0.20659 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.30587 | -0.16789 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.0298 | 0.5393 | – | 11206656 | – |
| 2 | – | – | 47.2311 | 0.9342 | – | – | – |
| 3 | – | – | 7.6599 | 0.6617 | – | 17137664 | – |
| 4 | – | – | 5.9195 | 0.7306 | – | 12697600 | – |
| 5 | – | – | 7.5492 | 0.8197 | – | 20725760 | – |
| 6 | – | – | 7.4770 | 0.5761 | – | 19484672 | – |
| 7 | – | – | 49.5862 | 0.9441 | – | – | – |
| 8 | – | – | 9.1585 | 0.6046 | – | 13426688 | – |
| 9 | – | – | 43.0842 | 0.8809 | – | – | – |
| 10 | – | – | 10.6116 | 0.7799 | – | 13221888 | – |
| 11 | – | – | 9.6091 | 0.6777 | – | 13963264 | – |
| 12 | – | – | 10.8386 | 0.7350 | – | 18235392 | – |
| 13 | – | – | 10.6741 | 0.5392 | – | 11206656 | – |
| 14 | – | – | 8.4219 | 0.6785 | – | 19525632 | – |
| 15 | – | – | 11.0099 | 0.5790 | – | 14503936 | – |
| 16 | – | – | 9.5303 | 0.8305 | – | 11206656 | – |
| 17 | – | – | 9.1977 | 0.8254 | – | 25489408 | – |
| 18 | – | – | 9.9445 | 0.6580 | – | 19550208 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
