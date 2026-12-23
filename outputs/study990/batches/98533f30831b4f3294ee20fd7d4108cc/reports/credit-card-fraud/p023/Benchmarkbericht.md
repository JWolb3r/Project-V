# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.77845 | 0.99905 |
| 2 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 3 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68254 | 0.99896 |
| 4 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63608 | 0.99888 |
| 5 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49962 | 0.99847 |
| 6 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65528 | 0.99891 |
| 7 | credit-card-fraud | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49967 | 0.99867 |
| 8 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49955 | 0.99821 |
| 9 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51126 | 0.99853 |
| 10 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79894 | 0.99917 |
| 11 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.71625 | 0.99903 |
| 12 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49955 | 0.99821 |
| 13 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62763 | 0.99888 |
| 14 | credit-card-fraud | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70809 | 0.99902 |
| 15 | credit-card-fraud | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.80231 | 0.99917 |
| 16 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65528 | 0.99891 |
| 17 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 18 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 18 | paired | -0.04195 | -0.00012 |
| 3 | – | 17 | paired | -0.13787 | -0.00021 |
| 4 | – | 2 | paired | -0.18432 | -0.00030 |
| 5 | – | 2 | paired | -0.32079 | -0.00070 |
| 6 | – | 18 | paired | -0.16512 | -0.00026 |
| 7 | – | 18 | paired | -0.32074 | -0.00051 |
| 8 | – | 17 | paired | -0.32085 | -0.00097 |
| 9 | – | 18 | paired | -0.30915 | -0.00065 |
| 10 | – | 2 | paired | -0.02147 | +0.00000 |
| 11 | – | 18 | paired | -0.10415 | -0.00014 |
| 12 | – | 2 | paired | -0.32085 | -0.00097 |
| 13 | – | 17 | paired | -0.19278 | -0.00030 |
| 14 | – | 2 | paired | -0.11232 | -0.00016 |
| 15 | – | 17 | paired | -0.01809 | +0.00000 |
| 16 | – | 17 | paired | -0.16512 | -0.00026 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.22786 | -0.00060 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08783 | -0.00012 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15038 | -0.00022 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.27426 | -0.00064 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.17152 | -0.00028 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4454 | 0.2586 | – | 6299648 | – |
| 2 | – | – | 1.0385 | 0.1994 | – | – | – |
| 3 | – | – | 0.4998 | 0.2192 | – | 7299072 | – |
| 4 | – | – | 0.4798 | 0.1837 | – | 9285632 | – |
| 5 | – | – | 0.3699 | 0.2126 | – | 8515584 | – |
| 6 | – | – | 0.4113 | 0.1752 | – | 6373376 | – |
| 7 | – | – | 0.4550 | 0.1937 | – | 12996608 | – |
| 8 | – | – | 0.5394 | 0.2892 | – | 9961472 | – |
| 9 | – | – | 0.4771 | 0.2715 | – | 9883648 | – |
| 10 | – | – | 0.4231 | 0.1778 | – | 8986624 | – |
| 11 | – | – | 0.3915 | 0.1936 | – | 8863744 | – |
| 12 | – | – | 0.4175 | 0.1980 | – | 6852608 | – |
| 13 | – | – | 0.3179 | 0.1815 | – | 7188480 | – |
| 14 | – | – | 0.4212 | 0.1870 | – | 7692288 | – |
| 15 | – | – | 0.4593 | 0.1982 | – | 10285056 | – |
| 16 | – | – | 0.3872 | 0.2223 | – | 9764864 | – |
| 17 | – | – | 1.1750 | 0.3256 | – | – | – |
| 18 | – | – | 0.9801 | 0.2640 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
