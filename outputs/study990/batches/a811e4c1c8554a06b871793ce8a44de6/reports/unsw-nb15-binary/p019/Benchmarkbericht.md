# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73599 | 0.76215 |
| 2 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 3 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.82564 | 0.84542 |
| 4 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73355 | 0.74483 |
| 5 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78838 | 0.80877 |
| 6 | unsw-nb15-binary | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86412 | 0.87404 |
| 7 | unsw-nb15-binary | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.82882 | 0.84112 |
| 8 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 9 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.82871 | 0.84245 |
| 10 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 11 | unsw-nb15-binary | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87614 | 0.88708 |
| 12 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71367 | 0.77027 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 10 | paired | -0.13160 | -0.11463 |
| 3 | – | 2 | paired | -0.04176 | -0.03122 |
| 4 | – | 10 | paired | -0.13404 | -0.13194 |
| 5 | – | 8 | paired | -0.07940 | -0.06819 |
| 6 | – | 8 | paired | -0.00366 | -0.00292 |
| 7 | – | 2 | paired | -0.03858 | -0.03553 |
| 9 | – | 2 | paired | -0.03868 | -0.03419 |
| 11 | – | 10 | paired | +0.00854 | +0.01030 |
| 12 | – | 8 | paired | -0.15411 | -0.10669 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08404 | -0.07811 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.10916 | -0.08418 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01123 | -0.00938 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7753 | 1.5341 | – | 4440064 | – |
| 2 | – | – | 11.1057 | 1.7522 | – | – | – |
| 3 | – | – | 0.5490 | 1.1739 | – | 4251648 | – |
| 4 | – | – | 1.1925 | 1.4544 | – | 3661824 | – |
| 5 | – | – | 1.3824 | 1.3177 | – | 3190784 | – |
| 6 | – | – | 2.8846 | 1.4136 | – | 23875584 | – |
| 7 | – | – | 2.1601 | 1.4070 | – | 25296896 | – |
| 8 | – | – | 6.5354 | 1.7450 | – | – | – |
| 9 | – | – | 0.9858 | 1.2871 | – | 3522560 | – |
| 10 | – | – | 12.2438 | 2.2306 | – | – | – |
| 11 | – | – | 2.3358 | 1.3871 | – | 24432640 | – |
| 12 | – | – | 1.1053 | 1.1226 | – | 4521984 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
