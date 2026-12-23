# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 2 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61465 | 0.99882 |
| 3 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52565 | 0.99872 |
| 4 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58303 | 0.99877 |
| 5 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.54968 | 0.99874 |
| 6 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61736 | 0.99886 |
| 7 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58403 | 0.99879 |
| 8 | credit-card-fraud | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51216 | 0.99863 |
| 9 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.69562 | 0.99896 |
| 10 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78952 | 0.99921 |
| 11 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80537 | 0.99926 |
| 12 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68453 | 0.99898 |
| 13 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.76902 | 0.99916 |
| 14 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 15 | credit-card-fraud | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.63511 | 0.99877 |
| 16 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |
| 17 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51283 | 0.99870 |
| 18 | credit-card-fraud | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79342 | 0.99909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.20576 | -0.00035 |
| 3 | – | 14 | paired | -0.29475 | -0.00046 |
| 4 | – | 16 | paired | -0.23738 | -0.00040 |
| 5 | – | 1 | paired | -0.27072 | -0.00044 |
| 6 | – | 14 | paired | -0.20304 | -0.00032 |
| 7 | – | 16 | paired | -0.23637 | -0.00039 |
| 8 | – | 16 | paired | -0.30825 | -0.00054 |
| 9 | – | 14 | paired | -0.12479 | -0.00021 |
| 10 | – | 16 | paired | -0.03088 | +0.00004 |
| 11 | – | 14 | paired | -0.01503 | +0.00009 |
| 12 | – | 1 | paired | -0.13588 | -0.00019 |
| 13 | – | 16 | paired | -0.05138 | -0.00002 |
| 15 | – | 14 | paired | -0.18529 | -0.00040 |
| 17 | – | 1 | paired | -0.30757 | -0.00047 |
| 18 | – | 1 | paired | -0.02698 | -0.00009 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.15441 | -0.00022 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.21506 | -0.00035 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.11238 | -0.00012 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.17351 | -0.00035 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.22267 | -0.00035 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0217 | 0.1752 | – | – | – |
| 2 | – | – | 0.4650 | 0.2328 | – | 8015872 | – |
| 3 | – | – | 0.3639 | 0.1687 | – | 11001856 | – |
| 4 | – | – | 0.4106 | 0.2145 | – | 6201344 | – |
| 5 | – | – | 0.3563 | 0.1855 | – | 8671232 | – |
| 6 | – | – | 0.4442 | 0.2111 | – | 6926336 | – |
| 7 | – | – | 0.4262 | 0.2722 | – | 8347648 | – |
| 8 | – | – | 0.4577 | 0.3035 | – | 8237056 | – |
| 9 | – | – | 0.4301 | 0.2782 | – | 7012352 | – |
| 10 | – | – | 0.4114 | 0.2194 | – | 6266880 | – |
| 11 | – | – | 0.3802 | 0.2034 | – | 9138176 | – |
| 12 | – | – | 0.4438 | 0.1859 | – | 7450624 | – |
| 13 | – | – | 0.4607 | 0.2344 | – | 8667136 | – |
| 14 | – | – | 1.1246 | 0.2220 | – | – | – |
| 15 | – | – | 0.4096 | 0.2611 | – | 11169792 | – |
| 16 | – | – | 1.5775 | 0.3247 | – | – | – |
| 17 | – | – | 0.4597 | 0.2561 | – | 10903552 | – |
| 18 | – | – | 0.3364 | 0.2202 | – | 10780672 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
