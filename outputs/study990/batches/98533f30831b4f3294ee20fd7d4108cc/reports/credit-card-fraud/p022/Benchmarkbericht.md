# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77618 | 0.99903 |
| 2 | credit-card-fraud | logistic | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78683 | 0.99919 |
| 3 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 4 | credit-card-fraud | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.53815 | 0.99874 |
| 5 | credit-card-fraud | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62763 | 0.99888 |
| 6 | credit-card-fraud | logistic | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52565 | 0.99872 |
| 7 | credit-card-fraud | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.72657 | 0.99907 |
| 8 | credit-card-fraud | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65528 | 0.99891 |
| 9 | credit-card-fraud | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58507 | 0.99881 |
| 10 | credit-card-fraud | logistic | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78202 | 0.99905 |
| 11 | credit-card-fraud | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58303 | 0.99877 |
| 12 | credit-card-fraud | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 13 | credit-card-fraud | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65528 | 0.99891 |
| 14 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 15 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |
| 16 | credit-card-fraud | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52565 | 0.99872 |
| 17 | credit-card-fraud | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70562 | 0.99895 |
| 18 | credit-card-fraud | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61465 | 0.99882 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 15 | paired | -0.04422 | -0.00014 |
| 2 | – | 3 | paired | -0.03357 | +0.00002 |
| 4 | – | 3 | paired | -0.28226 | -0.00044 |
| 5 | – | 15 | paired | -0.19278 | -0.00030 |
| 6 | – | 15 | paired | -0.29475 | -0.00046 |
| 7 | – | 15 | paired | -0.09383 | -0.00011 |
| 8 | – | 14 | paired | -0.16512 | -0.00026 |
| 9 | – | 14 | paired | -0.23534 | -0.00037 |
| 10 | – | 14 | paired | -0.03838 | -0.00012 |
| 11 | – | 3 | paired | -0.23738 | -0.00040 |
| 12 | – | 14 | paired | -0.32073 | -0.00049 |
| 13 | – | 3 | paired | -0.16512 | -0.00026 |
| 16 | – | 15 | paired | -0.29475 | -0.00046 |
| 17 | – | 3 | paired | -0.11479 | -0.00023 |
| 18 | – | 14 | paired | -0.20576 | -0.00035 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.23679 | -0.00037 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19323 | -0.00029 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.23242 | -0.00037 |
| logistic | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12223 | -0.00019 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12159 | -0.00024 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4517 | 0.2104 | – | 6246400 | – |
| 2 | – | – | 0.4252 | 0.2239 | – | 12402688 | – |
| 3 | – | – | 1.1952 | 0.2162 | – | – | – |
| 4 | – | – | 0.5081 | 0.2352 | – | 9211904 | – |
| 5 | – | – | 0.4441 | 0.2248 | – | 6848512 | – |
| 6 | – | – | 0.4006 | 0.3153 | – | 14016512 | – |
| 7 | – | – | 0.3654 | 0.2366 | – | 6262784 | – |
| 8 | – | – | 0.4710 | 0.2741 | – | 6254592 | – |
| 9 | – | – | 0.3513 | 0.2260 | – | 7135232 | – |
| 10 | – | – | 0.4526 | 0.2218 | – | 10997760 | – |
| 11 | – | – | 0.3924 | 0.2172 | – | 8146944 | – |
| 12 | – | – | 0.4190 | 0.1968 | – | 11018240 | – |
| 13 | – | – | 0.3822 | 0.2611 | – | 10977280 | – |
| 14 | – | – | 1.2227 | 0.2363 | – | – | – |
| 15 | – | – | 1.1916 | 0.3079 | – | – | – |
| 16 | – | – | 0.3992 | 0.2028 | – | 6189056 | – |
| 17 | – | – | 0.4311 | 0.2286 | – | 9740288 | – |
| 18 | – | – | 0.5016 | 0.2280 | – | 7413760 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
