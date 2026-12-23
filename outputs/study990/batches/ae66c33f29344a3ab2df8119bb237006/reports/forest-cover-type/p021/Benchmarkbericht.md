# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18817 | 0.52079 |
| 3 | forest-cover-type | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35114 | 0.67356 |
| 4 | forest-cover-type | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35934 | 0.68081 |
| 5 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 6 | forest-cover-type | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24811 | 0.55019 |
| 7 | forest-cover-type | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.26770 | 0.53497 |
| 8 | forest-cover-type | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18183 | 0.51962 |
| 9 | forest-cover-type | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38352 | 0.66867 |
| 10 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 11 | forest-cover-type | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.26410 | 0.52225 |
| 12 | forest-cover-type | logistic | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25140 | 0.55318 |
| 13 | forest-cover-type | logistic | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23096 | 0.54593 |
| 14 | forest-cover-type | logistic | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.21420 | 0.52717 |
| 15 | forest-cover-type | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23657 | 0.56681 |
| 16 | forest-cover-type | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19863 | 0.51711 |
| 17 | forest-cover-type | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19957 | 0.55431 |
| 18 | forest-cover-type | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19287 | 0.51850 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 10 | paired | -0.34185 | -0.20558 |
| 3 | – | 10 | paired | -0.17888 | -0.05280 |
| 4 | – | 5 | paired | -0.17588 | -0.04373 |
| 6 | – | 10 | paired | -0.28191 | -0.17617 |
| 7 | – | 5 | paired | -0.26752 | -0.18957 |
| 8 | – | 1 | paired | -0.35480 | -0.20447 |
| 9 | – | 1 | paired | -0.15310 | -0.05541 |
| 11 | – | 1 | paired | -0.27253 | -0.20184 |
| 12 | – | 10 | paired | -0.27863 | -0.17319 |
| 13 | – | 5 | paired | -0.30425 | -0.17861 |
| 14 | – | 1 | paired | -0.32242 | -0.19691 |
| 15 | – | 1 | paired | -0.30006 | -0.15728 |
| 16 | – | 10 | paired | -0.33140 | -0.20925 |
| 17 | – | 5 | paired | -0.33564 | -0.17023 |
| 18 | – | 5 | paired | -0.34234 | -0.20604 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.26342 | -0.15038 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.34284 | -0.20659 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.30587 | -0.16789 |
| logistic | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.30177 | -0.18290 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19983 | -0.09926 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 46.6682 | 1.0002 | – | – | – |
| 2 | – | – | 6.8401 | 0.8106 | – | 20353024 | – |
| 3 | – | – | 11.0496 | 0.9766 | – | 12488704 | – |
| 4 | – | – | 10.4949 | 0.6834 | – | 11206656 | – |
| 5 | – | – | 47.8049 | 0.9870 | – | – | – |
| 6 | – | – | 12.7261 | 0.7389 | – | 15491072 | – |
| 7 | – | – | 9.2337 | 0.8337 | – | 13078528 | – |
| 8 | – | – | 10.1122 | 0.7761 | – | 14389248 | – |
| 9 | – | – | 9.8084 | 0.8442 | – | 13574144 | – |
| 10 | – | – | 44.0332 | 0.9161 | – | – | – |
| 11 | – | – | 7.7825 | 0.6612 | – | 18890752 | – |
| 12 | – | – | 7.6933 | 0.7594 | – | 20115456 | – |
| 13 | – | – | 8.1843 | 0.8653 | – | 15970304 | – |
| 14 | – | – | 9.9879 | 0.7179 | – | 25411584 | – |
| 15 | – | – | 8.5496 | 0.7597 | – | 18714624 | – |
| 16 | – | – | 9.6961 | 0.9057 | – | 18264064 | – |
| 17 | – | – | 10.0238 | 0.7736 | – | 11206656 | – |
| 18 | – | – | 7.8100 | 0.7239 | – | 11206656 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
