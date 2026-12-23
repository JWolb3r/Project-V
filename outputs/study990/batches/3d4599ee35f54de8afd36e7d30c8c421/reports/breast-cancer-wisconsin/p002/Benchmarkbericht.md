# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 3 | breast-cancer-wisconsin | logistic | 456 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.97186 | 0.97368 |
| 4 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 5 | breast-cancer-wisconsin | logistic | 42 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 7 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.95311 | 0.95614 |
| 8 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 9 | breast-cancer-wisconsin | logistic | 123 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 1 | paired | -0.00929 | -0.00877 |
| 5 | – | 2 | paired | -0.00957 | -0.00877 |
| 6 | – | 2 | paired | -0.00957 | -0.00877 |
| 7 | – | 4 | paired | -0.02785 | -0.02632 |
| 8 | – | 1 | paired | -0.00957 | -0.00877 |
| 9 | – | 4 | paired | -0.02883 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01566 | -0.01462 |
| logistic | party_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01590 | -0.01462 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0089 | 0.0030 | – | – | – |
| 2 | – | – | 0.0093 | 0.0032 | – | – | – |
| 3 | – | – | 0.0524 | 0.0052 | – | 16384 | – |
| 4 | – | – | 0.0071 | 0.0030 | – | – | – |
| 5 | – | – | 0.0595 | 0.0045 | – | 20480 | – |
| 6 | – | – | 0.0413 | 0.0046 | – | 393216 | – |
| 7 | – | – | 0.0331 | 0.0046 | – | 16384 | – |
| 8 | – | – | 0.0393 | 0.0088 | – | 24576 | – |
| 9 | – | – | 0.0347 | 0.0032 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
