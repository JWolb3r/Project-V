# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 4 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 5 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 8 | breast-cancer-wisconsin | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 10 | breast-cancer-wisconsin | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 11 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 12 | breast-cancer-wisconsin | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.01925 | -0.01754 |
| 3 | – | 4 | paired | -0.00957 | -0.00877 |
| 6 | – | 5 | paired | -0.04726 | -0.04386 |
| 7 | – | 1 | paired | -0.00957 | -0.00877 |
| 8 | – | 4 | paired | -0.03895 | -0.03509 |
| 9 | – | 5 | paired | -0.03697 | -0.03509 |
| 10 | – | 1 | paired | -0.00929 | -0.00877 |
| 11 | – | 5 | paired | -0.04875 | -0.04386 |
| 12 | – | 1 | paired | -0.03828 | -0.03509 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02263 | -0.02047 |
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02840 | -0.02632 |
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03493 | -0.03216 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0046 | 0.0025 | – | – | – |
| 2 | – | – | 0.0294 | 0.0030 | – | 20480 | – |
| 3 | – | – | 0.0325 | 0.0031 | – | 266240 | – |
| 4 | – | – | 0.0055 | 0.0024 | – | – | – |
| 5 | – | – | 0.0049 | 0.0024 | – | – | – |
| 6 | – | – | 0.0385 | 0.0030 | – | 0 | – |
| 7 | – | – | 0.0274 | 0.0033 | – | 16384 | – |
| 8 | – | – | 0.0963 | 0.0032 | – | 16384 | – |
| 9 | – | – | 0.0268 | 0.0030 | – | 16384 | – |
| 10 | – | – | 0.0480 | 0.0031 | – | 16384 | – |
| 11 | – | – | 0.0313 | 0.0031 | – | 20480 | – |
| 12 | – | – | 0.0322 | 0.0032 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
