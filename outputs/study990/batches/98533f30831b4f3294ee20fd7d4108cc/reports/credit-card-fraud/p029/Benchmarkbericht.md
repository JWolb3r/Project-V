# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69975 | 0.99900 |
| 2 | credit-card-fraud | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.82125 | 0.99930 |
| 3 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 4 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53815 | 0.99874 |
| 5 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49965 | 0.99860 |
| 6 | credit-card-fraud | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79979 | 0.99916 |
| 7 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.66457 | 0.99893 |
| 8 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53815 | 0.99874 |
| 9 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49967 | 0.99867 |
| 10 | credit-card-fraud | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.76192 | 0.99914 |
| 11 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51266 | 0.99868 |
| 12 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51249 | 0.99867 |
| 13 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49966 | 0.99865 |
| 14 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63949 | 0.99882 |
| 15 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 16 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.52532 | 0.99870 |
| 17 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |
| 18 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65528 | 0.99891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.12065 | -0.00018 |
| 2 | – | 15 | paired | +0.00085 | +0.00012 |
| 4 | – | 15 | paired | -0.28226 | -0.00044 |
| 5 | – | 3 | paired | -0.32076 | -0.00058 |
| 6 | – | 17 | paired | -0.02062 | -0.00002 |
| 7 | – | 17 | paired | -0.15584 | -0.00025 |
| 8 | – | 17 | paired | -0.28226 | -0.00044 |
| 9 | – | 15 | paired | -0.32074 | -0.00051 |
| 10 | – | 3 | paired | -0.05848 | -0.00004 |
| 11 | – | 3 | paired | -0.30775 | -0.00049 |
| 12 | – | 17 | paired | -0.30792 | -0.00051 |
| 13 | – | 15 | paired | -0.32074 | -0.00053 |
| 14 | – | 3 | paired | -0.18091 | -0.00035 |
| 16 | – | 17 | paired | -0.29509 | -0.00047 |
| 18 | – | 15 | paired | -0.16512 | -0.00026 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.20957 | -0.00033 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02608 | +0.00002 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.22839 | -0.00035 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.31219 | -0.00052 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.26986 | -0.00046 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3668 | 0.1744 | – | 10670080 | – |
| 2 | – | – | 0.4033 | 0.1563 | – | 12054528 | – |
| 3 | – | – | 0.9611 | 0.2396 | – | – | – |
| 4 | – | – | 0.4559 | 0.1791 | – | 9916416 | – |
| 5 | – | – | 0.4003 | 0.1794 | – | 5591040 | – |
| 6 | – | – | 0.3992 | 0.2169 | – | 8552448 | – |
| 7 | – | – | 0.4153 | 0.1718 | – | 8650752 | – |
| 8 | – | – | 0.4203 | 0.1737 | – | 14012416 | – |
| 9 | – | – | 0.4506 | 0.1579 | – | 10108928 | – |
| 10 | – | – | 0.3423 | 0.2050 | – | 10248192 | – |
| 11 | – | – | 0.3527 | 0.1735 | – | 9064448 | – |
| 12 | – | – | 0.4169 | 0.2204 | – | 9216000 | – |
| 13 | – | – | 0.3851 | 0.2146 | – | 7483392 | – |
| 14 | – | – | 0.3851 | 0.1785 | – | 5591040 | – |
| 15 | – | – | 1.1100 | 0.2686 | – | – | – |
| 16 | – | – | 0.3374 | 0.1911 | – | 6303744 | – |
| 17 | – | – | 1.3923 | 0.2877 | – | – | – |
| 18 | – | – | 0.3101 | 0.1752 | – | 8359936 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
