# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 2 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65528 | 0.99891 |
| 3 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51249 | 0.99867 |
| 4 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69975 | 0.99900 |
| 5 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53815 | 0.99874 |
| 6 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63949 | 0.99882 |
| 7 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53815 | 0.99874 |
| 8 | credit-card-fraud | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.76192 | 0.99914 |
| 9 | credit-card-fraud | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.82125 | 0.99930 |
| 10 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66457 | 0.99893 |
| 11 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52532 | 0.99870 |
| 12 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49965 | 0.99860 |
| 13 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51266 | 0.99868 |
| 14 | credit-card-fraud | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79979 | 0.99916 |
| 15 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99867 |
| 16 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49966 | 0.99865 |
| 17 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 18 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 17 | paired | -0.16512 | -0.00026 |
| 3 | – | 18 | paired | -0.30792 | -0.00051 |
| 4 | – | 1 | paired | -0.12065 | -0.00018 |
| 5 | – | 18 | paired | -0.28226 | -0.00044 |
| 6 | – | 1 | paired | -0.18091 | -0.00035 |
| 7 | – | 17 | paired | -0.28226 | -0.00044 |
| 8 | – | 1 | paired | -0.05848 | -0.00004 |
| 9 | – | 17 | paired | +0.00085 | +0.00012 |
| 10 | – | 18 | paired | -0.15584 | -0.00025 |
| 11 | – | 18 | paired | -0.29509 | -0.00047 |
| 12 | – | 1 | paired | -0.32076 | -0.00058 |
| 13 | – | 1 | paired | -0.30775 | -0.00049 |
| 14 | – | 18 | paired | -0.02062 | -0.00002 |
| 15 | – | 17 | paired | -0.32074 | -0.00051 |
| 16 | – | 17 | paired | -0.32074 | -0.00053 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.20957 | -0.00033 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.22839 | -0.00035 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02608 | +0.00002 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.26986 | -0.00046 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.31219 | -0.00052 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0059 | 0.1960 | – | – | – |
| 2 | – | – | 0.3494 | 0.1544 | – | 8044544 | – |
| 3 | – | – | 0.4081 | 0.1789 | – | 6336512 | – |
| 4 | – | – | 0.4587 | 0.1731 | – | 8495104 | – |
| 5 | – | – | 0.3302 | 0.1909 | – | 6250496 | – |
| 6 | – | – | 0.3431 | 0.1932 | – | 10027008 | – |
| 7 | – | – | 0.3416 | 0.1917 | – | 8773632 | – |
| 8 | – | – | 0.4041 | 0.1592 | – | 12267520 | – |
| 9 | – | – | 0.3567 | 0.1817 | – | 12111872 | – |
| 10 | – | – | 0.3708 | 0.2008 | – | 8720384 | – |
| 11 | – | – | 0.3499 | 0.1501 | – | 6307840 | – |
| 12 | – | – | 0.3403 | 0.1857 | – | 9846784 | – |
| 13 | – | – | 0.3835 | 0.1721 | – | 10059776 | – |
| 14 | – | – | 0.4108 | 0.1732 | – | 11214848 | – |
| 15 | – | – | 0.3735 | 0.1758 | – | 11186176 | – |
| 16 | – | – | 0.3858 | 0.1979 | – | 8908800 | – |
| 17 | – | – | 1.0276 | 0.2258 | – | – | – |
| 18 | – | – | 1.3472 | 0.2309 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
