# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.93298 | 0.93860 |
| 3 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.94399 | 0.94737 |
| 4 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 5 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 7 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.97158 | 0.97368 |
| 10 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.95213 | 0.95614 |
| 11 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.96266 | 0.96491 |
| 12 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.99053 | 0.99123 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.04797 | -0.04386 |
| 3 | – | 1 | paired | -0.03716 | -0.03509 |
| 6 | – | 4 | paired | -0.03789 | -0.03509 |
| 7 | – | 5 | paired | -0.02883 | -0.02632 |
| 8 | – | 5 | paired | -0.06621 | -0.06140 |
| 9 | – | 4 | paired | -0.01894 | -0.01754 |
| 10 | – | 1 | paired | -0.02902 | -0.02632 |
| 11 | – | 1 | paired | -0.01849 | -0.01754 |
| 12 | – | 4 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02840 | -0.02632 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02838 | -0.02632 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03806 | -0.03509 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0045 | 0.0022 | – | – | – |
| 2 | – | – | 0.0379 | 0.0031 | – | 16384 | – |
| 3 | – | – | 0.0310 | 0.0031 | – | 16384 | – |
| 4 | – | – | 0.0054 | 0.0022 | – | – | – |
| 5 | – | – | 0.0046 | 0.0023 | – | – | – |
| 6 | – | – | 0.0294 | 0.0032 | – | 20480 | – |
| 7 | – | – | 0.0331 | 0.0030 | – | 16384 | – |
| 8 | – | – | 0.0505 | 0.0030 | – | 20480 | – |
| 9 | – | – | 0.0336 | 0.0030 | – | 294912 | – |
| 10 | – | – | 0.0307 | 0.0030 | – | 24576 | – |
| 11 | – | – | 0.0295 | 0.0031 | – | 16384 | – |
| 12 | – | – | 0.0345 | 0.0030 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
