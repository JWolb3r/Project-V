# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46893 | 0.88300 |
| 2 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47081 | 0.88300 |
| 4 | bank-marketing | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58691 | 0.89008 |
| 5 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 6 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46974 | 0.88256 |
| 7 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 8 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 9 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46893 | 0.88300 |
| 10 | bank-marketing | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59516 | 0.89074 |
| 11 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46890 | 0.88289 |
| 12 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47356 | 0.88289 |
| 13 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47081 | 0.88300 |
| 14 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46949 | 0.88168 |
| 15 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47081 | 0.88300 |
| 16 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46893 | 0.88300 |
| 17 | bank-marketing | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.60869 | 0.89152 |
| 18 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47651 | 0.88345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.12127 | -0.00586 |
| 2 | – | 5 | paired | -0.13736 | -0.00785 |
| 3 | – | 7 | paired | -0.11940 | -0.00586 |
| 4 | – | 7 | paired | -0.00329 | +0.00122 |
| 6 | – | 5 | paired | -0.13655 | -0.00829 |
| 9 | – | 8 | paired | -0.13575 | -0.00785 |
| 10 | – | 8 | paired | -0.00953 | -0.00011 |
| 11 | – | 8 | paired | -0.13579 | -0.00796 |
| 12 | – | 7 | paired | -0.11664 | -0.00597 |
| 13 | – | 5 | paired | -0.13549 | -0.00785 |
| 14 | – | 8 | paired | -0.13520 | -0.00918 |
| 15 | – | 8 | paired | -0.13388 | -0.00785 |
| 16 | – | 7 | paired | -0.12127 | -0.00586 |
| 17 | – | 5 | paired | +0.00239 | +0.00066 |
| 18 | – | 5 | paired | -0.12979 | -0.00741 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.13003 | -0.00763 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.13057 | -0.00734 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12894 | -0.00704 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12993 | -0.00726 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00348 | +0.00059 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0682 | 0.0296 | – | 16384 | – |
| 2 | – | – | 0.1068 | 0.0294 | – | 765952 | – |
| 3 | – | – | 0.0818 | 0.0266 | – | 98304 | – |
| 4 | – | – | 0.1033 | 0.0325 | – | 5509120 | – |
| 5 | – | – | 0.2564 | 0.0646 | – | – | – |
| 6 | – | – | 0.0626 | 0.0265 | – | 823296 | – |
| 7 | – | – | 0.3459 | 0.0694 | – | – | – |
| 8 | – | – | 0.3159 | 0.0652 | – | – | – |
| 9 | – | – | 0.0845 | 0.0344 | – | 1118208 | – |
| 10 | – | – | 0.0879 | 0.0297 | – | 5910528 | – |
| 11 | – | – | 0.0662 | 0.0260 | – | 1429504 | – |
| 12 | – | – | 0.1059 | 0.0312 | – | 823296 | – |
| 13 | – | – | 0.0947 | 0.0286 | – | 921600 | – |
| 14 | – | – | 0.1006 | 0.0264 | – | 118784 | – |
| 15 | – | – | 0.0940 | 0.0283 | – | 221184 | – |
| 16 | – | – | 0.0675 | 0.0276 | – | 1720320 | – |
| 17 | – | – | 0.1261 | 0.0350 | – | 6098944 | – |
| 18 | – | – | 0.0659 | 0.0277 | – | 401408 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
