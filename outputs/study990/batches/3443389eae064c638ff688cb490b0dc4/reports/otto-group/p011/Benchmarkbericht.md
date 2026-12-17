# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.46826 | 0.62847 |
| 3 | otto-group | logistic | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.45721 | 0.62355 |
| 4 | otto-group | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.41362 | 0.57167 |
| 5 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 6 | otto-group | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48144 | 0.63712 |
| 7 | otto-group | logistic | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47028 | 0.62023 |
| 8 | otto-group | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53615 | 0.67065 |
| 9 | otto-group | logistic | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.44439 | 0.60625 |
| 10 | otto-group | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50334 | 0.61304 |
| 11 | otto-group | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.40487 | 0.59583 |
| 12 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.23160 | -0.13857 |
| 3 | – | 12 | paired | -0.23808 | -0.14100 |
| 4 | – | 12 | paired | -0.28168 | -0.19287 |
| 6 | – | 5 | paired | -0.21827 | -0.12767 |
| 7 | – | 1 | paired | -0.22958 | -0.14682 |
| 8 | – | 12 | paired | -0.15914 | -0.09389 |
| 9 | – | 5 | paired | -0.25532 | -0.15853 |
| 10 | – | 5 | paired | -0.19638 | -0.15175 |
| 11 | – | 1 | paired | -0.29499 | -0.17122 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.26498 | -0.16392 |
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.19571 | -0.12807 |
| logistic | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.24099 | -0.14878 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.2507 | 0.1392 | – | – | – |
| 2 | – | – | 2.6980 | 0.1069 | – | 3162112 | – |
| 3 | – | – | 1.9239 | 0.0889 | – | 11984896 | – |
| 4 | – | – | 1.5831 | 0.1538 | – | 2285568 | – |
| 5 | – | – | 7.4080 | 0.1864 | – | – | – |
| 6 | – | – | 2.0786 | 0.1288 | – | 3727360 | – |
| 7 | – | – | 1.8864 | 0.0998 | – | 12681216 | – |
| 8 | – | – | 2.9635 | 0.1697 | – | 1818624 | – |
| 9 | – | – | 2.3890 | 0.1014 | – | 13602816 | – |
| 10 | – | – | 2.3928 | 0.1986 | – | 3268608 | – |
| 11 | – | – | 2.2712 | 0.1156 | – | 2543616 | – |
| 12 | – | – | 7.1660 | 0.3074 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
