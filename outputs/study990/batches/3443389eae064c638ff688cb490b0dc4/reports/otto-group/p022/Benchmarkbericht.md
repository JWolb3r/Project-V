# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33323 | 0.54161 |
| 3 | otto-group | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.38268 | 0.56892 |
| 4 | otto-group | logistic | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.39378 | 0.56109 |
| 5 | otto-group | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37957 | 0.58274 |
| 6 | otto-group | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.39578 | 0.54848 |
| 7 | otto-group | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42452 | 0.56157 |
| 8 | otto-group | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.43718 | 0.61183 |
| 9 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 10 | otto-group | logistic | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.38572 | 0.57781 |
| 11 | otto-group | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31927 | 0.51640 |
| 12 | otto-group | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.34828 | 0.54872 |
| 13 | otto-group | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33004 | 0.52351 |
| 14 | otto-group | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.34773 | 0.55058 |
| 15 | otto-group | logistic | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.34080 | 0.54266 |
| 16 | otto-group | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32004 | 0.49895 |
| 17 | otto-group | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.36523 | 0.55600 |
| 18 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.36648 | -0.22317 |
| 3 | – | 18 | paired | -0.31261 | -0.19562 |
| 4 | – | 18 | paired | -0.30151 | -0.20346 |
| 5 | – | 9 | paired | -0.32014 | -0.18205 |
| 6 | – | 9 | paired | -0.30394 | -0.21631 |
| 7 | – | 1 | paired | -0.27534 | -0.20548 |
| 8 | – | 18 | paired | -0.25811 | -0.15271 |
| 10 | – | 1 | paired | -0.31414 | -0.18924 |
| 11 | – | 9 | paired | -0.38045 | -0.24838 |
| 12 | – | 1 | paired | -0.35158 | -0.21833 |
| 13 | – | 1 | paired | -0.36982 | -0.24354 |
| 14 | – | 1 | paired | -0.35213 | -0.21647 |
| 15 | – | 9 | paired | -0.35891 | -0.22212 |
| 16 | – | 18 | paired | -0.37525 | -0.26559 |
| 17 | – | 18 | paired | -0.33006 | -0.20855 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.31814 | -0.20809 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.35421 | -0.22447 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.34899 | -0.22199 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.31062 | -0.20419 |
| logistic | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.32486 | -0.20494 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.2568 | 0.1630 | – | – | – |
| 2 | – | – | 1.8829 | 0.0596 | – | 2424832 | – |
| 3 | – | – | 1.4800 | 0.0893 | – | 1654784 | – |
| 4 | – | – | 1.3609 | 0.1104 | – | 11886592 | – |
| 5 | – | – | 1.5168 | 0.1522 | – | 3690496 | – |
| 6 | – | – | 1.5223 | 0.0743 | – | 4202496 | – |
| 7 | – | – | 1.4899 | 0.0953 | – | 3059712 | – |
| 8 | – | – | 1.5235 | 0.1102 | – | 1449984 | – |
| 9 | – | – | 6.2571 | 0.3493 | – | – | – |
| 10 | – | – | 1.6641 | 0.0960 | – | 11227136 | – |
| 11 | – | – | 1.4068 | 0.2776 | – | 3350528 | – |
| 12 | – | – | 1.2160 | 0.0839 | – | 1691648 | – |
| 13 | – | – | 1.4927 | 0.1165 | – | 2334720 | – |
| 14 | – | – | 1.4326 | 0.0768 | – | 2449408 | – |
| 15 | – | – | 1.5025 | 0.0776 | – | 13537280 | – |
| 16 | – | – | 1.2823 | 0.1043 | – | 1069056 | – |
| 17 | – | – | 1.7529 | 0.0896 | – | 1851392 | – |
| 18 | – | – | 6.6358 | 0.2947 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
