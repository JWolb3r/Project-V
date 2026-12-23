# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 2 | credit-card-fraud | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81175 | 0.99928 |
| 3 | credit-card-fraud | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.74978 | 0.99912 |
| 4 | credit-card-fraud | logistic | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.79289 | 0.99916 |
| 5 | credit-card-fraud | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66457 | 0.99893 |
| 6 | credit-card-fraud | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71404 | 0.99902 |
| 7 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 8 | credit-card-fraud | logistic | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71625 | 0.99903 |
| 9 | credit-card-fraud | logistic | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70188 | 0.99902 |
| 10 | credit-card-fraud | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72524 | 0.99902 |
| 11 | credit-card-fraud | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82125 | 0.99930 |
| 12 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 12 | paired | -0.00866 | +0.00011 |
| 3 | – | 1 | paired | -0.07062 | -0.00005 |
| 4 | – | 1 | paired | -0.02751 | -0.00002 |
| 5 | – | 1 | paired | -0.15584 | -0.00025 |
| 6 | – | 7 | paired | -0.10636 | -0.00016 |
| 8 | – | 12 | paired | -0.10415 | -0.00014 |
| 9 | – | 7 | paired | -0.11852 | -0.00016 |
| 10 | – | 12 | paired | -0.09516 | -0.00016 |
| 11 | – | 7 | paired | +0.00085 | +0.00012 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08340 | -0.00011 |
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02614 | +0.00006 |
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11912 | -0.00019 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1681 | 0.2905 | – | – | – |
| 2 | – | – | 0.6624 | 0.3491 | – | 5591040 | – |
| 3 | – | – | 0.5198 | 0.2534 | – | 9076736 | – |
| 4 | – | – | 0.4600 | 0.2265 | – | 10534912 | – |
| 5 | – | – | 0.5354 | 0.3559 | – | 11005952 | – |
| 6 | – | – | 0.6504 | 0.2286 | – | 11341824 | – |
| 7 | – | – | 1.4327 | 0.2170 | – | – | – |
| 8 | – | – | 0.5068 | 0.2583 | – | 8331264 | – |
| 9 | – | – | 0.4609 | 0.2037 | – | 10153984 | – |
| 10 | – | – | 0.5868 | 0.3024 | – | 5591040 | – |
| 11 | – | – | 0.5256 | 0.2957 | – | 7544832 | – |
| 12 | – | – | 1.2489 | 0.2502 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
