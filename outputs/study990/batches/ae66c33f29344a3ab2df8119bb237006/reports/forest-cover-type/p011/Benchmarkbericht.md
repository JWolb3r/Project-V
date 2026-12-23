# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28633 | 0.57645 |
| 3 | forest-cover-type | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.40935 | 0.69380 |
| 4 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 5 | forest-cover-type | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42351 | 0.69888 |
| 6 | forest-cover-type | logistic | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.41231 | 0.68941 |
| 7 | forest-cover-type | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.23619 | 0.56481 |
| 8 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 9 | forest-cover-type | logistic | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36477 | 0.61220 |
| 10 | forest-cover-type | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.19382 | 0.50983 |
| 11 | forest-cover-type | logistic | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28126 | 0.54964 |
| 12 | forest-cover-type | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26113 | 0.52155 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.24888 | -0.14809 |
| 3 | – | 1 | paired | -0.12728 | -0.03028 |
| 5 | – | 8 | paired | -0.10652 | -0.02749 |
| 6 | – | 4 | paired | -0.12290 | -0.03514 |
| 7 | – | 1 | paired | -0.30044 | -0.15927 |
| 9 | – | 8 | paired | -0.16526 | -0.11417 |
| 10 | – | 8 | paired | -0.33620 | -0.21653 |
| 11 | – | 1 | paired | -0.25537 | -0.17444 |
| 12 | – | 4 | paired | -0.27408 | -0.20299 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.16929 | -0.08692 |
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.29517 | -0.17463 |
| logistic | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.18118 | -0.10792 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 49.3159 | 0.9204 | – | – | – |
| 2 | – | – | 12.6141 | 0.6336 | – | 15507456 | – |
| 3 | – | – | 18.3241 | 0.6941 | – | 19611648 | – |
| 4 | – | – | 48.8110 | 0.7174 | – | – | – |
| 5 | – | – | 13.7617 | 0.7661 | – | 11796480 | – |
| 6 | – | – | 16.4756 | 0.8358 | – | 18214912 | – |
| 7 | – | – | 14.1472 | 0.9043 | – | 19087360 | – |
| 8 | – | – | 42.7223 | 0.9791 | – | – | – |
| 9 | – | – | 15.3868 | 0.9030 | – | 20332544 | – |
| 10 | – | – | 10.4126 | 0.7597 | – | 13529088 | – |
| 11 | – | – | 14.7823 | 0.9486 | – | 25677824 | – |
| 12 | – | – | 12.3911 | 1.0978 | – | 13156352 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
