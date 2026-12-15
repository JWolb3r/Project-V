# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31940 | 0.54908 |
| 2 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35815 | 0.56991 |
| 3 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 4 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33600 | 0.55382 |
| 5 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 6 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31410 | 0.54904 |
| 7 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36622 | 0.57702 |
| 8 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33311 | 0.55761 |
| 9 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35833 | 0.57382 |
| 10 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.32218 | 0.55485 |
| 11 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |
| 12 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31975 | 0.54816 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.08018 | -0.03631 |
| 2 | – | 3 | paired | -0.04157 | -0.01402 |
| 4 | – | 3 | paired | -0.06373 | -0.03011 |
| 6 | – | 3 | paired | -0.08562 | -0.03489 |
| 7 | – | 5 | paired | -0.03336 | -0.00837 |
| 8 | – | 11 | paired | -0.06575 | -0.02798 |
| 9 | – | 11 | paired | -0.04054 | -0.01177 |
| 10 | – | 5 | paired | -0.07741 | -0.03053 |
| 12 | – | 11 | paired | -0.07912 | -0.03744 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07342 | -0.03269 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04690 | -0.01679 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06878 | -0.02766 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 25.7531 | 0.4082 | – | 14016512 | – |
| 2 | – | – | 13.4863 | 0.2696 | – | 13840384 | – |
| 3 | – | – | 90.3048 | 0.5757 | – | – | – |
| 4 | – | – | 18.0383 | 0.2691 | – | 92639232 | – |
| 5 | – | – | 95.5629 | 0.7361 | – | – | – |
| 6 | – | – | 19.0602 | 0.2977 | – | 14036992 | – |
| 7 | – | – | 7.0016 | 0.1861 | – | 13770752 | – |
| 8 | – | – | 14.4483 | 0.2433 | – | 14262272 | – |
| 9 | – | – | 15.5819 | 0.2748 | – | 14417920 | – |
| 10 | – | – | 11.2440 | 0.2391 | – | 99336192 | – |
| 11 | – | – | 106.0641 | 0.7516 | – | – | – |
| 12 | – | – | 18.6348 | 0.3307 | – | 95633408 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
