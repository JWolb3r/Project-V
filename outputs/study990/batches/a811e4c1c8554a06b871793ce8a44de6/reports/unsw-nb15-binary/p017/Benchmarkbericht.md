# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 2 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84321 | 0.85497 |
| 3 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82690 | 0.83885 |
| 4 | unsw-nb15-binary | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.79861 | 0.81533 |
| 5 | unsw-nb15-binary | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.75391 | 0.76104 |
| 6 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 7 | unsw-nb15-binary | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86805 | 0.88184 |
| 8 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72098 | 0.75816 |
| 9 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.79510 | 0.80224 |
| 10 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 11 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81528 | 0.83283 |
| 12 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.75059 | 0.76736 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.02419 | -0.02167 |
| 3 | – | 6 | paired | -0.04088 | -0.03811 |
| 4 | – | 1 | paired | -0.06878 | -0.06131 |
| 5 | – | 10 | paired | -0.11368 | -0.11573 |
| 7 | – | 6 | paired | +0.00027 | +0.00488 |
| 8 | – | 1 | paired | -0.14642 | -0.11848 |
| 9 | – | 10 | paired | -0.07249 | -0.07454 |
| 11 | – | 10 | paired | -0.05231 | -0.04395 |
| 12 | – | 6 | paired | -0.11719 | -0.10960 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07129 | -0.06860 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07987 | -0.06685 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.06073 | -0.05739 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.5480 | 1.6130 | – | – | – |
| 2 | – | – | 2.7626 | 1.3536 | – | 3198976 | – |
| 3 | – | – | 1.5873 | 1.2682 | – | 4796416 | – |
| 4 | – | – | 2.3294 | 1.6727 | – | 26214400 | – |
| 5 | – | – | 2.5006 | 1.5853 | – | 23764992 | – |
| 6 | – | – | 7.4729 | 1.6587 | – | – | – |
| 7 | – | – | 1.9514 | 1.2961 | – | 25305088 | – |
| 8 | – | – | 2.4816 | 1.3301 | – | 3887104 | – |
| 9 | – | – | 1.5256 | 1.3981 | – | 5050368 | – |
| 10 | – | – | 13.4378 | 1.6069 | – | – | – |
| 11 | – | – | 2.6642 | 1.6137 | – | 5509120 | – |
| 12 | – | – | 2.6187 | 1.3773 | – | 3694592 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
