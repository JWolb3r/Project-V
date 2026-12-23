# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 2 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73977 | 0.99909 |
| 3 | credit-card-fraud | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.80137 | 0.99912 |
| 4 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67365 | 0.99895 |
| 5 | credit-card-fraud | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.80447 | 0.99912 |
| 6 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73209 | 0.99907 |
| 7 | credit-card-fraud | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.78310 | 0.99909 |
| 8 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 9 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.08063 | -0.00009 |
| 3 | – | 8 | paired | -0.01904 | -0.00005 |
| 4 | – | 8 | paired | -0.14675 | -0.00023 |
| 5 | – | 1 | paired | -0.01594 | -0.00005 |
| 6 | – | 1 | paired | -0.08831 | -0.00011 |
| 7 | – | 9 | paired | -0.03730 | -0.00009 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02409 | -0.00006 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.10523 | -0.00014 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9916 | 0.1790 | – | – | – |
| 2 | – | – | 0.4184 | 0.2043 | – | 11243520 | – |
| 3 | – | – | 0.5773 | 0.2065 | – | 10399744 | – |
| 4 | – | – | 0.4984 | 0.1701 | – | 10076160 | – |
| 5 | – | – | 0.5743 | 0.1838 | – | 11902976 | – |
| 6 | – | – | 0.4854 | 0.1745 | – | 9117696 | – |
| 7 | – | – | 0.4798 | 0.2292 | – | 11862016 | – |
| 8 | – | – | 1.2328 | 0.2579 | – | – | – |
| 9 | – | – | 1.1203 | 0.1883 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
