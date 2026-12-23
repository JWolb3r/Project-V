# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43187 | 0.60690 |
| 3 | otto-group | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43713 | 0.61021 |
| 4 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52527 | 0.67081 |
| 5 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51042 | 0.64367 |
| 6 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 7 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49179 | 0.63066 |
| 8 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44733 | 0.60835 |
| 9 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46425 | 0.62112 |
| 10 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54872 | 0.66023 |
| 11 | otto-group | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.41843 | 0.57288 |
| 12 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.26784 | -0.15789 |
| 3 | – | 12 | paired | -0.25816 | -0.15433 |
| 4 | – | 1 | paired | -0.17459 | -0.09623 |
| 5 | – | 12 | paired | -0.18487 | -0.12088 |
| 7 | – | 12 | paired | -0.20350 | -0.13389 |
| 8 | – | 1 | paired | -0.25253 | -0.15869 |
| 9 | – | 6 | paired | -0.23546 | -0.14367 |
| 10 | – | 6 | paired | -0.15099 | -0.10456 |
| 11 | – | 1 | paired | -0.28143 | -0.19417 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.19613 | -0.12804 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.26914 | -0.16879 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.20452 | -0.12460 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.6588 | 0.2579 | – | – | – |
| 2 | – | – | 1.7181 | 0.0644 | – | 13529088 | – |
| 3 | – | – | 1.7142 | 0.0881 | – | 12378112 | – |
| 4 | – | – | 2.2326 | 0.0806 | – | 2961408 | – |
| 5 | – | – | 2.0796 | 0.0908 | – | 1904640 | – |
| 6 | – | – | 5.6808 | 0.1198 | – | – | – |
| 7 | – | – | 2.0058 | 0.0629 | – | 2764800 | – |
| 8 | – | – | 1.5560 | 0.0741 | – | 3051520 | – |
| 9 | – | – | 2.6063 | 0.0981 | – | 3764224 | – |
| 10 | – | – | 1.8637 | 0.0814 | – | 4247552 | – |
| 11 | – | – | 1.7325 | 0.0759 | – | 12800000 | – |
| 12 | – | – | 6.7894 | 0.1690 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
