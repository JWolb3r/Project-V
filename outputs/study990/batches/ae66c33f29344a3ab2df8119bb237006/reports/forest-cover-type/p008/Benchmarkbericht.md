# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38484 | 0.59821 |
| 3 | forest-cover-type | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.41073 | 0.69640 |
| 4 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 5 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38842 | 0.58749 |
| 6 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 7 | forest-cover-type | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42068 | 0.70084 |
| 8 | forest-cover-type | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.44945 | 0.70640 |
| 9 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.40195 | 0.60728 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.15037 | -0.12633 |
| 3 | – | 1 | paired | -0.12590 | -0.02768 |
| 5 | – | 1 | paired | -0.14820 | -0.13660 |
| 7 | – | 4 | paired | -0.11453 | -0.02370 |
| 8 | – | 6 | paired | -0.08057 | -0.01997 |
| 9 | – | 6 | paired | -0.12807 | -0.11908 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.10700 | -0.02378 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.14222 | -0.12734 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 48.7829 | 0.8720 | – | – | – |
| 2 | – | – | 15.1941 | 0.8381 | – | 14454784 | – |
| 3 | – | – | 20.5449 | 0.9060 | – | 25518080 | – |
| 4 | – | – | 49.8471 | 0.9957 | – | – | – |
| 5 | – | – | 19.6456 | 0.7486 | – | 18923520 | – |
| 6 | – | – | 44.7655 | 0.9498 | – | – | – |
| 7 | – | – | 14.0807 | 0.8036 | – | 19636224 | – |
| 8 | – | – | 23.6185 | 0.7548 | – | 26222592 | – |
| 9 | – | – | 13.4809 | 0.7905 | – | 13099008 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
