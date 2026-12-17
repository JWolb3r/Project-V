# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 2 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64351 | 0.64502 |
| 3 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67789 | 0.69465 |
| 4 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79059 | 0.82918 |
| 5 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.75150 | 0.76181 |
| 6 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 7 | unsw-nb15-binary | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78701 | 0.79669 |
| 8 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80746 | 0.82313 |
| 9 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80404 | 0.81867 |
| 10 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 11 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58777 | 0.62945 |
| 12 | unsw-nb15-binary | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88599 | 0.90738 |
| 13 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64803 | 0.65371 |
| 14 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71532 | 0.73746 |
| 15 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67381 | 0.68915 |
| 16 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80963 | 0.82816 |
| 17 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71822 | 0.75010 |
| 18 | unsw-nb15-binary | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66286 | 0.66585 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 10 | paired | -0.22408 | -0.23176 |
| 3 | – | 6 | paired | -0.18989 | -0.18231 |
| 4 | – | 1 | paired | -0.07681 | -0.04746 |
| 5 | – | 10 | paired | -0.11609 | -0.11496 |
| 7 | – | 10 | paired | -0.08058 | -0.08008 |
| 8 | – | 1 | paired | -0.05994 | -0.05351 |
| 9 | – | 6 | paired | -0.06374 | -0.05829 |
| 11 | – | 10 | paired | -0.27983 | -0.24733 |
| 12 | – | 1 | paired | +0.01859 | +0.03074 |
| 13 | – | 10 | paired | -0.21957 | -0.22307 |
| 14 | – | 1 | paired | -0.15208 | -0.13918 |
| 15 | – | 1 | paired | -0.19359 | -0.18749 |
| 16 | – | 6 | paired | -0.05815 | -0.04880 |
| 17 | – | 6 | paired | -0.14956 | -0.12686 |
| 18 | – | 6 | paired | -0.20492 | -0.21111 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.12261 | -0.11708 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.17524 | -0.16593 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.14012 | -0.11769 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.15646 | -0.15296 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.08897 | -0.08682 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 11.2336 | 1.6132 | – | – | – |
| 2 | – | – | 0.1932 | 0.5073 | – | 4100096 | – |
| 3 | – | – | 2.0021 | 1.4867 | – | 4272128 | – |
| 4 | – | – | 0.1825 | 0.5331 | – | 3334144 | – |
| 5 | – | – | 2.2092 | 1.1669 | – | 3837952 | – |
| 6 | – | – | 7.8535 | 1.6585 | – | – | – |
| 7 | – | – | 1.0920 | 0.6741 | – | 25808896 | – |
| 8 | – | – | 0.2883 | 0.4587 | – | 2727936 | – |
| 9 | – | – | 0.8308 | 0.7460 | – | 4243456 | – |
| 10 | – | – | 9.9889 | 1.6690 | – | – | – |
| 11 | – | – | 0.2421 | 0.4697 | – | 3510272 | – |
| 12 | – | – | 0.3785 | 0.5345 | – | 26472448 | – |
| 13 | – | – | 0.2132 | 0.4896 | – | 3878912 | – |
| 14 | – | – | 0.5129 | 0.5997 | – | 3076096 | – |
| 15 | – | – | 2.1915 | 1.3088 | – | 5083136 | – |
| 16 | – | – | 0.1694 | 0.4724 | – | 4198400 | – |
| 17 | – | – | 0.2736 | 0.5218 | – | 4653056 | – |
| 18 | – | – | 0.1938 | 0.4126 | – | 24154112 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
