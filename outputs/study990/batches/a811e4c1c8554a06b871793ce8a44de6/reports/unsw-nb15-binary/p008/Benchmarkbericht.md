# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 2 | unsw-nb15-binary | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77998 | 0.79213 |
| 3 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82289 | 0.83632 |
| 4 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 5 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85850 | 0.86997 |
| 6 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 7 | unsw-nb15-binary | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85633 | 0.86919 |
| 8 | unsw-nb15-binary | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81405 | 0.82924 |
| 9 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82482 | 0.83458 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.08761 | -0.08465 |
| 3 | – | 1 | paired | -0.04450 | -0.04032 |
| 5 | – | 6 | paired | -0.00910 | -0.00680 |
| 7 | – | 1 | paired | -0.01106 | -0.00745 |
| 8 | – | 4 | paired | -0.05373 | -0.04772 |
| 9 | – | 4 | paired | -0.04296 | -0.04238 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05080 | -0.04661 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03219 | -0.02983 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.6038 | 2.6578 | – | – | – |
| 2 | – | – | 6.5450 | 1.3681 | – | 23695360 | – |
| 3 | – | – | 4.2637 | 1.5921 | – | 3444736 | – |
| 4 | – | – | 7.8012 | 2.1904 | – | – | – |
| 5 | – | – | 0.8984 | 0.8482 | – | 3350528 | – |
| 6 | – | – | 12.4672 | 1.7547 | – | – | – |
| 7 | – | – | 0.6695 | 0.7244 | – | 25034752 | – |
| 8 | – | – | 0.6076 | 0.8045 | – | 24272896 | – |
| 9 | – | – | 4.4575 | 1.5536 | – | 3932160 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
