# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.05914 | 0.32781 |
| 2 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.06041 | 0.32740 |
| 3 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.17683 | 0.55082 |
| 4 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 5 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.11776 | 0.40976 |
| 6 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.13656 | 0.46777 |
| 7 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.05994 | 0.32952 |
| 8 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 9 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34222 | 0.71153 |
| 10 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34719 | 0.70849 |
| 11 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 12 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.06001 | 0.32921 |
| 13 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.14738 | 0.48658 |
| 14 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.05913 | 0.32798 |
| 15 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33550 | 0.70701 |
| 16 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.05987 | 0.32773 |
| 17 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.16849 | 0.55231 |
| 18 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.15580 | 0.51729 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 11 | paired | -0.28956 | -0.39213 |
| 2 | – | 11 | paired | -0.28829 | -0.39254 |
| 3 | – | 8 | paired | -0.17261 | -0.16683 |
| 5 | – | 8 | paired | -0.23169 | -0.30789 |
| 6 | – | 4 | paired | -0.21126 | -0.24958 |
| 7 | – | 4 | paired | -0.28788 | -0.38782 |
| 9 | – | 4 | paired | -0.00560 | -0.00581 |
| 10 | – | 8 | paired | -0.00225 | -0.00916 |
| 12 | – | 8 | paired | -0.28943 | -0.38844 |
| 13 | – | 11 | paired | -0.20132 | -0.23336 |
| 14 | – | 4 | paired | -0.28869 | -0.38937 |
| 15 | – | 11 | paired | -0.01320 | -0.01293 |
| 16 | – | 8 | paired | -0.28958 | -0.38992 |
| 17 | – | 4 | paired | -0.17933 | -0.16503 |
| 18 | – | 11 | paired | -0.19290 | -0.20265 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12483 | -0.12561 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08350 | -0.10888 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.28901 | -0.38996 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.25982 | -0.33705 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.22406 | -0.26965 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.8171 | 1.5177 | – | 5115904 | – |
| 2 | – | – | 8.3164 | 1.4171 | – | 4120576 | – |
| 3 | – | – | 12.5501 | 1.2819 | – | 3620864 | – |
| 4 | – | – | 47.1449 | 1.9782 | – | – | – |
| 5 | – | – | 8.7696 | 1.5022 | – | 5726208 | – |
| 6 | – | – | 8.4953 | 1.4108 | – | 4001792 | – |
| 7 | – | – | 5.6507 | 1.2968 | – | 4579328 | – |
| 8 | – | – | 48.6195 | 2.2424 | – | – | – |
| 9 | – | – | 12.3463 | 1.9479 | – | 3842048 | – |
| 10 | – | – | 11.3689 | 1.6514 | – | 3981312 | – |
| 11 | – | – | 46.9761 | 1.8571 | – | – | – |
| 12 | – | – | 4.4990 | 1.6560 | – | 23203840 | – |
| 13 | – | – | 13.7345 | 2.0815 | – | 25985024 | – |
| 14 | – | – | 4.5346 | 1.6183 | – | 23846912 | – |
| 15 | – | – | 12.0207 | 1.8200 | – | 3502080 | – |
| 16 | – | – | 5.4272 | 1.5227 | – | 4292608 | – |
| 17 | – | – | 13.4690 | 1.7878 | – | 4034560 | – |
| 18 | – | – | 10.8017 | 1.4086 | – | 4689920 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
