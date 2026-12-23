# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32004 | 0.49895 |
| 3 | otto-group | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33323 | 0.54161 |
| 4 | otto-group | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.34773 | 0.55058 |
| 5 | otto-group | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.43718 | 0.61183 |
| 6 | otto-group | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38268 | 0.56892 |
| 7 | otto-group | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.36523 | 0.55600 |
| 8 | otto-group | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39578 | 0.54848 |
| 9 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 10 | otto-group | logistic | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.34080 | 0.54266 |
| 11 | otto-group | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.34828 | 0.54872 |
| 12 | otto-group | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33004 | 0.52351 |
| 13 | otto-group | logistic | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39378 | 0.56109 |
| 14 | otto-group | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37957 | 0.58274 |
| 15 | otto-group | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42452 | 0.56157 |
| 16 | otto-group | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31927 | 0.51640 |
| 17 | otto-group | logistic | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38572 | 0.57781 |
| 18 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 18 | paired | -0.37525 | -0.26559 |
| 3 | – | 9 | paired | -0.36648 | -0.22317 |
| 4 | – | 1 | paired | -0.35213 | -0.21647 |
| 5 | – | 18 | paired | -0.25811 | -0.15271 |
| 6 | – | 18 | paired | -0.31261 | -0.19562 |
| 7 | – | 18 | paired | -0.33006 | -0.20855 |
| 8 | – | 9 | paired | -0.30394 | -0.21631 |
| 10 | – | 9 | paired | -0.35891 | -0.22212 |
| 11 | – | 1 | paired | -0.35158 | -0.21833 |
| 12 | – | 1 | paired | -0.36982 | -0.24354 |
| 13 | – | 18 | paired | -0.30151 | -0.20346 |
| 14 | – | 9 | paired | -0.32014 | -0.18205 |
| 15 | – | 1 | paired | -0.27534 | -0.20548 |
| 16 | – | 9 | paired | -0.38045 | -0.24838 |
| 17 | – | 1 | paired | -0.31414 | -0.18924 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.35421 | -0.22447 |
| logistic | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.32486 | -0.20494 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.31814 | -0.20809 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.34899 | -0.22199 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.31062 | -0.20419 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.7760 | 0.1639 | – | – | – |
| 2 | – | – | 1.3942 | 0.0966 | – | 1904640 | – |
| 3 | – | – | 2.0606 | 0.0954 | – | 4317184 | – |
| 4 | – | – | 1.2992 | 0.0949 | – | 3547136 | – |
| 5 | – | – | 1.5092 | 0.0779 | – | 1929216 | – |
| 6 | – | – | 1.3520 | 0.0757 | – | 2330624 | – |
| 7 | – | – | 1.7731 | 0.0893 | – | 1593344 | – |
| 8 | – | – | 1.4302 | 0.1110 | – | 3792896 | – |
| 9 | – | – | 6.5546 | 0.1669 | – | – | – |
| 10 | – | – | 1.6464 | 0.1084 | – | 13295616 | – |
| 11 | – | – | 0.9783 | 0.0667 | – | 2236416 | – |
| 12 | – | – | 1.5452 | 0.0908 | – | 1527808 | – |
| 13 | – | – | 1.2028 | 0.0937 | – | 11698176 | – |
| 14 | – | – | 1.3637 | 0.1636 | – | 3141632 | – |
| 15 | – | – | 1.3518 | 0.1067 | – | 1699840 | – |
| 16 | – | – | 1.5864 | 0.0978 | – | 4317184 | – |
| 17 | – | – | 1.5247 | 0.1169 | – | 10903552 | – |
| 18 | – | – | 7.9032 | 0.1423 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
