# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 3 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90575 | 0.91228 |
| 4 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 5 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90478 | 0.91228 |
| 7 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.00957 | -0.00877 |
| 3 | – | 4 | paired | -0.08477 | -0.07895 |
| 6 | – | 2 | paired | -0.07637 | -0.07018 |
| 7 | – | 5 | paired | -0.01947 | -0.01754 |
| 8 | – | 5 | paired | -0.04726 | -0.04386 |
| 9 | – | 2 | paired | -0.00957 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06021 | -0.05556 |
| logistic | party_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02213 | -0.02047 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0219 | 0.0029 | – | 20480 | – |
| 2 | – | – | 0.0058 | 0.0025 | – | – | – |
| 3 | – | – | 0.0227 | 0.0027 | – | 290816 | – |
| 4 | – | – | 0.0050 | 0.0019 | – | – | – |
| 5 | – | – | 0.0041 | 0.0018 | – | – | – |
| 6 | – | – | 0.0354 | 0.0038 | – | 24576 | – |
| 7 | – | – | 0.0328 | 0.0043 | – | 20480 | – |
| 8 | – | – | 0.0249 | 0.0032 | – | 16384 | – |
| 9 | – | – | 0.0263 | 0.0037 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
