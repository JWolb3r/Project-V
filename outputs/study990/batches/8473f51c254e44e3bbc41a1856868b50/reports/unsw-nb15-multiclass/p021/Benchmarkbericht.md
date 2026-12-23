# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18770 | 0.54768 |
| 2 | unsw-nb15-multiclass | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.20590 | 0.55275 |
| 3 | unsw-nb15-multiclass | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.21077 | 0.59328 |
| 4 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25636 | 0.63596 |
| 5 | unsw-nb15-multiclass | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24633 | 0.67905 |
| 6 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.20376 | 0.56156 |
| 7 | unsw-nb15-multiclass | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23280 | 0.61587 |
| 8 | unsw-nb15-multiclass | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.22617 | 0.57602 |
| 9 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 10 | unsw-nb15-multiclass | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.17483 | 0.55107 |
| 11 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 12 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19455 | 0.52020 |
| 13 | unsw-nb15-multiclass | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19598 | 0.58225 |
| 14 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 15 | unsw-nb15-multiclass | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.20314 | 0.54101 |
| 16 | unsw-nb15-multiclass | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.21656 | 0.59362 |
| 17 | unsw-nb15-multiclass | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.22172 | 0.58247 |
| 18 | unsw-nb15-multiclass | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.16794 | 0.54988 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.16013 | -0.16966 |
| 2 | – | 14 | paired | -0.14280 | -0.16719 |
| 3 | – | 14 | paired | -0.13794 | -0.12666 |
| 4 | – | 9 | paired | -0.09146 | -0.08138 |
| 5 | – | 11 | paired | -0.10312 | -0.03860 |
| 6 | – | 11 | paired | -0.14569 | -0.15609 |
| 7 | – | 14 | paired | -0.11591 | -0.10407 |
| 8 | – | 9 | paired | -0.12165 | -0.14132 |
| 10 | – | 11 | paired | -0.17461 | -0.16657 |
| 12 | – | 14 | paired | -0.15415 | -0.19974 |
| 13 | – | 11 | paired | -0.15346 | -0.13539 |
| 15 | – | 11 | paired | -0.14630 | -0.17663 |
| 16 | – | 9 | paired | -0.13126 | -0.12372 |
| 17 | – | 9 | paired | -0.12610 | -0.13488 |
| 18 | – | 14 | paired | -0.18076 | -0.17006 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14078 | -0.15012 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12090 | -0.10220 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15516 | -0.14306 |
| logistic | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13043 | -0.14574 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14784 | -0.15621 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.6133 | 2.0815 | – | 4313088 | – |
| 2 | – | – | 10.2446 | 1.7273 | – | 4722688 | – |
| 3 | – | – | 9.1721 | 1.7887 | – | 2985984 | – |
| 4 | – | – | 9.2666 | 2.2662 | – | 25460736 | – |
| 5 | – | – | 6.5401 | 1.6193 | – | 3059712 | – |
| 6 | – | – | 8.4995 | 1.8514 | – | 26427392 | – |
| 7 | – | – | 10.1545 | 1.7559 | – | 3796992 | – |
| 8 | – | – | 9.0143 | 1.5074 | – | 5513216 | – |
| 9 | – | – | 42.6728 | 2.1333 | – | – | – |
| 10 | – | – | 7.5373 | 1.3938 | – | 4124672 | – |
| 11 | – | – | 44.9161 | 1.9677 | – | – | – |
| 12 | – | – | 9.1753 | 1.3433 | – | 26341376 | – |
| 13 | – | – | 8.7165 | 1.3645 | – | 4067328 | – |
| 14 | – | – | 45.8838 | 1.7968 | – | – | – |
| 15 | – | – | 11.0482 | 1.4865 | – | 3133440 | – |
| 16 | – | – | 8.4848 | 1.4921 | – | 5636096 | – |
| 17 | – | – | 8.7231 | 1.3970 | – | 5648384 | – |
| 18 | – | – | 8.4936 | 1.6403 | – | 2469888 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
