# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61345 | 0.89240 |
| 2 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 3 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52466 | 0.88267 |
| 4 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49221 | 0.88289 |
| 5 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 6 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49555 | 0.88278 |
| 7 | bank-marketing | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60909 | 0.89141 |
| 8 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47875 | 0.88212 |
| 9 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47342 | 0.88245 |
| 10 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 11 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 12 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47559 | 0.88345 |
| 13 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49796 | 0.88422 |
| 14 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48015 | 0.88345 |
| 15 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50518 | 0.88234 |
| 16 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47643 | 0.88322 |
| 17 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59516 | 0.89174 |
| 18 | bank-marketing | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49930 | 0.88356 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | +0.00716 | +0.00155 |
| 2 | – | 11 | paired | -0.13575 | -0.00785 |
| 3 | – | 11 | paired | -0.08003 | -0.00818 |
| 4 | – | 10 | paired | -0.09800 | -0.00597 |
| 6 | – | 10 | paired | -0.09466 | -0.00608 |
| 7 | – | 10 | paired | +0.01888 | +0.00254 |
| 8 | – | 5 | paired | -0.12754 | -0.00874 |
| 9 | – | 11 | paired | -0.13127 | -0.00840 |
| 12 | – | 10 | paired | -0.11462 | -0.00542 |
| 13 | – | 5 | paired | -0.10833 | -0.00663 |
| 14 | – | 10 | paired | -0.11006 | -0.00542 |
| 15 | – | 5 | paired | -0.10112 | -0.00851 |
| 16 | – | 5 | paired | -0.12987 | -0.00763 |
| 17 | – | 11 | paired | -0.00953 | +0.00088 |
| 18 | – | 11 | paired | -0.10539 | -0.00730 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.11142 | -0.00704 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.07835 | -0.00461 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10665 | -0.00708 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02645 | -0.00107 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.11716 | -0.00726 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1216 | 0.0494 | – | 6807552 | – |
| 2 | – | – | 0.0952 | 0.0546 | – | 630784 | – |
| 3 | – | – | 0.0829 | 0.0496 | – | 1429504 | – |
| 4 | – | – | 0.1275 | 0.0426 | – | 1392640 | – |
| 5 | – | – | 0.2906 | 0.0662 | – | – | – |
| 6 | – | – | 0.1184 | 0.0502 | – | 2101248 | – |
| 7 | – | – | 0.1116 | 0.0538 | – | 5255168 | – |
| 8 | – | – | 0.1369 | 0.0546 | – | 172032 | – |
| 9 | – | – | 0.1244 | 0.0659 | – | 299008 | – |
| 10 | – | – | 0.3200 | 0.0804 | – | – | – |
| 11 | – | – | 0.3441 | 0.0980 | – | – | – |
| 12 | – | – | 0.1332 | 0.0518 | – | 659456 | – |
| 13 | – | – | 0.1349 | 0.0599 | – | 360448 | – |
| 14 | – | – | 0.1072 | 0.0407 | – | 847872 | – |
| 15 | – | – | 0.1027 | 0.0436 | – | 516096 | – |
| 16 | – | – | 0.1609 | 0.0552 | – | 851968 | – |
| 17 | – | – | 0.1107 | 0.0595 | – | 1437696 | – |
| 18 | – | – | 0.1096 | 0.0474 | – | 6381568 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
