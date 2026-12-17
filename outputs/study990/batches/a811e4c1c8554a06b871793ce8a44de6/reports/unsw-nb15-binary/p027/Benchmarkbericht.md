# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 2 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82715 | 0.84653 |
| 3 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.74917 | 0.75921 |
| 4 | unsw-nb15-binary | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78220 | 0.80853 |
| 5 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.77107 | 0.80106 |
| 6 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78348 | 0.80357 |
| 7 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 8 | unsw-nb15-binary | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.68246 | 0.69112 |
| 9 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81368 | 0.82855 |
| 10 | unsw-nb15-binary | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69383 | 0.70762 |
| 11 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.74677 | 0.77316 |
| 12 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 13 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86098 | 0.88611 |
| 14 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.73622 | 0.74584 |
| 15 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.66318 | 0.68247 |
| 16 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78088 | 0.79183 |
| 17 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79914 | 0.81211 |
| 18 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.68271 | 0.71097 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.04063 | -0.03043 |
| 3 | – | 12 | paired | -0.11842 | -0.11757 |
| 4 | – | 12 | paired | -0.08539 | -0.06825 |
| 5 | – | 12 | paired | -0.09652 | -0.07572 |
| 6 | – | 1 | paired | -0.08392 | -0.07307 |
| 8 | – | 7 | paired | -0.18532 | -0.18584 |
| 9 | – | 7 | paired | -0.05410 | -0.04841 |
| 10 | – | 1 | paired | -0.17356 | -0.16902 |
| 11 | – | 12 | paired | -0.12082 | -0.10362 |
| 13 | – | 7 | paired | -0.00680 | +0.00915 |
| 14 | – | 1 | paired | -0.13117 | -0.13080 |
| 15 | – | 12 | paired | -0.20441 | -0.19431 |
| 16 | – | 1 | paired | -0.08651 | -0.08481 |
| 17 | – | 1 | paired | -0.06825 | -0.06453 |
| 18 | – | 7 | paired | -0.18507 | -0.16599 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.14809 | -0.14104 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.11414 | -0.10526 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.07456 | -0.06366 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.14489 | -0.13812 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06529 | -0.05300 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.8599 | 1.7898 | – | – | – |
| 2 | – | – | 1.0017 | 1.4728 | – | 4714496 | – |
| 3 | – | – | 0.4723 | 1.2814 | – | 5566464 | – |
| 4 | – | – | 0.8583 | 1.6356 | – | 24653824 | – |
| 5 | – | – | 0.3630 | 1.1475 | – | 3403776 | – |
| 6 | – | – | 1.0949 | 1.8591 | – | 4374528 | – |
| 7 | – | – | 8.4311 | 1.4433 | – | – | – |
| 8 | – | – | 0.7839 | 1.4483 | – | 24256512 | – |
| 9 | – | – | 0.6027 | 1.1998 | – | 3084288 | – |
| 10 | – | – | 0.4431 | 1.2058 | – | 25587712 | – |
| 11 | – | – | 0.6365 | 1.3144 | – | 4222976 | – |
| 12 | – | – | 10.2546 | 1.6155 | – | – | – |
| 13 | – | – | 0.4810 | 1.3150 | – | 5259264 | – |
| 14 | – | – | 0.6342 | 1.2389 | – | 4489216 | – |
| 15 | – | – | 0.4934 | 1.0698 | – | 5943296 | – |
| 16 | – | – | 1.1090 | 1.5428 | – | 3919872 | – |
| 17 | – | – | 0.6371 | 1.2826 | – | 4890624 | – |
| 18 | – | – | 0.6813 | 0.9279 | – | 5279744 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
