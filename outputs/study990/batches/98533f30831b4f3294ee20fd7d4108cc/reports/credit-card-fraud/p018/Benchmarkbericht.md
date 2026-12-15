# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 2 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68453 | 0.99898 |
| 3 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81015 | 0.99923 |
| 4 | credit-card-fraud | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78777 | 0.99907 |
| 5 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77845 | 0.99905 |
| 6 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.73209 | 0.99907 |
| 7 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59609 | 0.99882 |
| 8 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66640 | 0.99895 |
| 9 | credit-card-fraud | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.75940 | 0.99912 |
| 10 | credit-card-fraud | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55032 | 0.99875 |
| 11 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 12 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 11 | paired | -0.13588 | -0.00019 |
| 3 | – | 12 | paired | -0.01025 | +0.00005 |
| 4 | – | 1 | paired | -0.03264 | -0.00011 |
| 5 | – | 11 | paired | -0.04195 | -0.00012 |
| 6 | – | 12 | paired | -0.08831 | -0.00011 |
| 7 | – | 1 | paired | -0.22431 | -0.00035 |
| 8 | – | 1 | paired | -0.15400 | -0.00023 |
| 9 | – | 11 | paired | -0.06101 | -0.00005 |
| 10 | – | 12 | paired | -0.27008 | -0.00042 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09217 | -0.00014 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.12606 | -0.00018 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.12124 | -0.00019 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9703 | 0.2170 | – | – | – |
| 2 | – | – | 0.4150 | 0.1711 | – | 8048640 | – |
| 3 | – | – | 0.4431 | 0.1628 | – | 9117696 | – |
| 4 | – | – | 0.4626 | 0.2328 | – | 10616832 | – |
| 5 | – | – | 0.5344 | 0.1898 | – | 11042816 | – |
| 6 | – | – | 0.4047 | 0.1726 | – | 10395648 | – |
| 7 | – | – | 0.3963 | 0.1784 | – | 7561216 | – |
| 8 | – | – | 0.3887 | 0.1607 | – | 7000064 | – |
| 9 | – | – | 0.4485 | 0.1592 | – | 10231808 | – |
| 10 | – | – | 0.4517 | 0.1831 | – | 9461760 | – |
| 11 | – | – | 1.1148 | 0.2395 | – | – | – |
| 12 | – | – | 1.1291 | 0.2238 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
