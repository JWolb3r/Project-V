# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.16685 | 0.51662 |
| 3 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.15539 | 0.49833 |
| 4 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.14333 | 0.52199 |
| 5 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 6 | forest-cover-type | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.45140 | 0.68832 |
| 7 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.15123 | 0.52666 |
| 8 | forest-cover-type | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46691 | 0.70642 |
| 9 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.17885 | 0.51978 |
| 10 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.13661 | 0.50680 |
| 11 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.13705 | 0.49605 |
| 12 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 13 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.17387 | 0.53061 |
| 14 | forest-cover-type | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42265 | 0.68637 |
| 15 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.14509 | 0.51526 |
| 16 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.14882 | 0.52739 |
| 17 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.13102 | 0.49648 |
| 18 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.14975 | 0.50030 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.36836 | -0.20792 |
| 3 | – | 12 | paired | -0.37463 | -0.22803 |
| 4 | – | 1 | paired | -0.39330 | -0.20209 |
| 6 | – | 1 | paired | -0.08523 | -0.03576 |
| 7 | – | 1 | paired | -0.38539 | -0.19742 |
| 8 | – | 5 | paired | -0.06831 | -0.01812 |
| 9 | – | 12 | paired | -0.35117 | -0.20659 |
| 10 | – | 5 | paired | -0.39860 | -0.21774 |
| 11 | – | 12 | paired | -0.39297 | -0.23032 |
| 13 | – | 5 | paired | -0.36134 | -0.19394 |
| 14 | – | 12 | paired | -0.10737 | -0.04000 |
| 15 | – | 12 | paired | -0.38493 | -0.21110 |
| 16 | – | 5 | paired | -0.38639 | -0.19715 |
| 17 | – | 1 | paired | -0.40561 | -0.22761 |
| 18 | – | 1 | paired | -0.38688 | -0.22379 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.38053 | -0.21653 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.37956 | -0.20548 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.37888 | -0.21604 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.39089 | -0.20986 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.08697 | -0.03130 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 45.8108 | 0.9232 | – | – | – |
| 2 | – | – | 7.0713 | 0.7935 | – | 11247616 | – |
| 3 | – | – | 7.5938 | 1.0074 | – | 11657216 | – |
| 4 | – | – | 7.7161 | 0.6212 | – | 13615104 | – |
| 5 | – | – | 46.9885 | 0.9176 | – | – | – |
| 6 | – | – | 17.2896 | 0.6673 | – | 25976832 | – |
| 7 | – | – | 10.6876 | 0.9440 | – | 14008320 | – |
| 8 | – | – | 18.9997 | 0.7793 | – | 16003072 | – |
| 9 | – | – | 7.2378 | 0.7224 | – | 11206656 | – |
| 10 | – | – | 7.0930 | 0.7576 | – | 11206656 | – |
| 11 | – | – | 8.7238 | 0.7589 | – | 12763136 | – |
| 12 | – | – | 39.6354 | 1.1040 | – | – | – |
| 13 | – | – | 9.0699 | 0.6274 | – | 11206656 | – |
| 14 | – | – | 17.6123 | 0.8546 | – | 17567744 | – |
| 15 | – | – | 8.0982 | 0.9934 | – | 11730944 | – |
| 16 | – | – | 10.3367 | 0.8343 | – | 11206656 | – |
| 17 | – | – | 8.8389 | 0.7477 | – | 13541376 | – |
| 18 | – | – | 7.1241 | 0.7951 | – | 19881984 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
