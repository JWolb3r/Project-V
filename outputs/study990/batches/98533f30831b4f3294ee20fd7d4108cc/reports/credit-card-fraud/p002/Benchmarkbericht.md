# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 2 | credit-card-fraud | logistic | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78310 | 0.99909 |
| 3 | credit-card-fraud | logistic | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.53373 | 0.99856 |
| 4 | credit-card-fraud | logistic | 42 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83589 | 0.99930 |
| 5 | credit-card-fraud | logistic | 123 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.75220 | 0.99910 |
| 6 | credit-card-fraud | logistic | 456 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.78432 | 0.99907 |
| 7 | credit-card-fraud | logistic | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.80986 | 0.99914 |
| 8 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 9 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.03730 | -0.00009 |
| 3 | – | 9 | paired | -0.28667 | -0.00061 |
| 4 | – | 8 | paired | +0.01549 | +0.00012 |
| 5 | – | 1 | paired | -0.06820 | -0.00007 |
| 6 | – | 9 | paired | -0.03608 | -0.00011 |
| 7 | – | 1 | paired | -0.01054 | -0.00004 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02960 | -0.00002 |
| logistic | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11150 | -0.00025 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3009 | 0.1906 | – | – | – |
| 2 | – | – | 0.4607 | 0.2291 | – | 9826304 | – |
| 3 | – | – | 0.7027 | 0.1834 | – | 10149888 | – |
| 4 | – | – | 0.6467 | 0.2976 | – | 7847936 | – |
| 5 | – | – | 0.4932 | 0.2152 | – | 6385664 | – |
| 6 | – | – | 0.3841 | 0.1886 | – | 8192000 | – |
| 7 | – | – | 0.4030 | 0.1762 | – | 10215424 | – |
| 8 | – | – | 1.1099 | 0.2592 | – | – | – |
| 9 | – | – | 1.1239 | 0.2109 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
