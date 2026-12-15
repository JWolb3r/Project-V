# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.33198 | 0.56655 |
| 2 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 3 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 4 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32898 | 0.55687 |
| 5 | diabetes-130-us-hospitals | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38086 | 0.57667 |
| 6 | diabetes-130-us-hospitals | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.33652 | 0.56205 |
| 7 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34898 | 0.55290 |
| 8 | diabetes-130-us-hospitals | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31248 | 0.55441 |
| 9 | diabetes-130-us-hospitals | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.36315 | 0.57220 |
| 10 | diabetes-130-us-hospitals | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31466 | 0.55027 |
| 11 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |
| 12 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29133 | 0.54578 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.06760 | -0.01884 |
| 4 | – | 11 | paired | -0.06989 | -0.02872 |
| 5 | – | 2 | paired | -0.01887 | -0.00726 |
| 6 | – | 3 | paired | -0.06307 | -0.02334 |
| 7 | – | 3 | paired | -0.05061 | -0.03249 |
| 8 | – | 2 | paired | -0.08725 | -0.02951 |
| 9 | – | 11 | paired | -0.03572 | -0.01340 |
| 10 | – | 11 | paired | -0.08421 | -0.03532 |
| 12 | – | 2 | paired | -0.10839 | -0.03815 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04073 | -0.01316 |
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07818 | -0.02939 |
| logistic | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07630 | -0.03312 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.8984 | 0.3262 | – | 12677120 | – |
| 2 | – | – | 102.0922 | 0.5999 | – | – | – |
| 3 | – | – | 130.8018 | 0.6856 | – | – | – |
| 4 | – | – | 17.4707 | 0.2827 | – | 94965760 | – |
| 5 | – | – | 34.1795 | 0.5214 | – | 12410880 | – |
| 6 | – | – | 22.8328 | 0.6637 | – | 16199680 | – |
| 7 | – | – | 34.8877 | 1.1140 | – | 102342656 | – |
| 8 | – | – | 20.4287 | 0.3586 | – | 13520896 | – |
| 9 | – | – | 17.2636 | 0.4601 | – | 12378112 | – |
| 10 | – | – | 15.1506 | 0.5265 | – | 12099584 | – |
| 11 | – | – | 117.9580 | 1.0870 | – | – | – |
| 12 | – | – | 3.6959 | 0.1775 | – | 93134848 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
