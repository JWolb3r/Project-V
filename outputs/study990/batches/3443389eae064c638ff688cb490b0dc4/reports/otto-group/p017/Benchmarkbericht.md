# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.43187 | 0.60690 |
| 3 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.51042 | 0.64367 |
| 4 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.46425 | 0.62112 |
| 5 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.44733 | 0.60835 |
| 6 | otto-group | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.43713 | 0.61021 |
| 7 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 8 | otto-group | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41843 | 0.57288 |
| 9 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54872 | 0.66023 |
| 10 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49179 | 0.63066 |
| 11 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.52527 | 0.67081 |
| 12 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.26784 | -0.15789 |
| 3 | – | 12 | paired | -0.18487 | -0.12088 |
| 4 | – | 7 | paired | -0.23546 | -0.14367 |
| 5 | – | 1 | paired | -0.25253 | -0.15869 |
| 6 | – | 12 | paired | -0.25816 | -0.15433 |
| 8 | – | 1 | paired | -0.28143 | -0.19417 |
| 9 | – | 7 | paired | -0.15099 | -0.10456 |
| 10 | – | 12 | paired | -0.20350 | -0.13389 |
| 11 | – | 1 | paired | -0.17459 | -0.09623 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.26914 | -0.16879 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.19613 | -0.12804 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.20452 | -0.12460 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.8663 | 0.1882 | – | – | – |
| 2 | – | – | 2.1026 | 0.0926 | – | 13320192 | – |
| 3 | – | – | 2.0790 | 0.1242 | – | 1757184 | – |
| 4 | – | – | 2.1587 | 0.0823 | – | 3620864 | – |
| 5 | – | – | 1.8820 | 0.0943 | – | 1867776 | – |
| 6 | – | – | 1.7997 | 0.1526 | – | 11386880 | – |
| 7 | – | – | 5.4120 | 0.2939 | – | – | – |
| 8 | – | – | 1.7349 | 0.0920 | – | 11374592 | – |
| 9 | – | – | 1.8460 | 0.1105 | – | 4214784 | – |
| 10 | – | – | 1.7508 | 0.1280 | – | 1888256 | – |
| 11 | – | – | 2.5606 | 0.1086 | – | 2711552 | – |
| 12 | – | – | 7.5323 | 0.1772 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
