# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.14333 | 0.52199 |
| 3 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.15123 | 0.52666 |
| 4 | forest-cover-type | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46691 | 0.70642 |
| 5 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.17387 | 0.53061 |
| 6 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 7 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.14975 | 0.50030 |
| 8 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.14509 | 0.51526 |
| 9 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.13705 | 0.49605 |
| 10 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 11 | forest-cover-type | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.45140 | 0.68832 |
| 12 | forest-cover-type | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42265 | 0.68637 |
| 13 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.14882 | 0.52739 |
| 14 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.13102 | 0.49648 |
| 15 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.16685 | 0.51662 |
| 16 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.13661 | 0.50680 |
| 17 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.17885 | 0.51978 |
| 18 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.15539 | 0.49833 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.39330 | -0.20209 |
| 3 | – | 1 | paired | -0.38539 | -0.19742 |
| 4 | – | 6 | paired | -0.06831 | -0.01812 |
| 5 | – | 6 | paired | -0.36134 | -0.19394 |
| 7 | – | 1 | paired | -0.38688 | -0.22379 |
| 8 | – | 10 | paired | -0.38493 | -0.21110 |
| 9 | – | 10 | paired | -0.39297 | -0.23032 |
| 11 | – | 1 | paired | -0.08523 | -0.03576 |
| 12 | – | 10 | paired | -0.10737 | -0.04000 |
| 13 | – | 6 | paired | -0.38639 | -0.19715 |
| 14 | – | 1 | paired | -0.40561 | -0.22761 |
| 15 | – | 6 | paired | -0.36836 | -0.20792 |
| 16 | – | 6 | paired | -0.39860 | -0.21774 |
| 17 | – | 10 | paired | -0.35117 | -0.20659 |
| 18 | – | 10 | paired | -0.37463 | -0.22803 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.38053 | -0.21653 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.39089 | -0.20986 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.37956 | -0.20548 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.08697 | -0.03130 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.37888 | -0.21604 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 44.9975 | 0.7673 | – | – | – |
| 2 | – | – | 7.5006 | 0.6138 | – | 19226624 | – |
| 3 | – | – | 10.4881 | 0.7120 | – | 13680640 | – |
| 4 | – | – | 17.8117 | 0.8272 | – | 17715200 | – |
| 5 | – | – | 8.3414 | 0.6940 | – | 11206656 | – |
| 6 | – | – | 47.3533 | 0.8461 | – | – | – |
| 7 | – | – | 6.3867 | 0.7231 | – | 14520320 | – |
| 8 | – | – | 8.1138 | 0.7110 | – | 12177408 | – |
| 9 | – | – | 9.0342 | 0.6542 | – | 19390464 | – |
| 10 | – | – | 39.7894 | 0.9435 | – | – | – |
| 11 | – | – | 17.3126 | 0.7466 | – | 25407488 | – |
| 12 | – | – | 16.7919 | 0.8202 | – | 20717568 | – |
| 13 | – | – | 9.7515 | 0.6426 | – | 11206656 | – |
| 14 | – | – | 8.5130 | 0.6717 | – | 18771968 | – |
| 15 | – | – | 6.4286 | 0.8305 | – | 11206656 | – |
| 16 | – | – | 7.5678 | 0.7771 | – | 11448320 | – |
| 17 | – | – | 6.3391 | 0.5474 | – | 17936384 | – |
| 18 | – | – | 7.4241 | 0.7340 | – | 12230656 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
