# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 3 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.94154 | 0.94737 |
| 4 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88798 | 0.89474 |
| 7 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87686 | 0.88596 |
| 8 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92382 | 0.92982 |
| 9 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90575 | 0.91228 |
| 10 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.95264 | 0.95614 |
| 11 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.94287 | 0.94737 |
| 12 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.96149 | 0.96491 |
| 13 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92382 | 0.92982 |
| 14 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.97128 | 0.97368 |
| 15 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93221 | 0.93860 |
| 16 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.92297 | 0.92982 |
| 17 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.93435 | 0.93860 |
| 18 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90747 | 0.91228 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.04899 | -0.04386 |
| 4 | – | 5 | paired | -0.05564 | -0.05263 |
| 6 | – | 1 | paired | -0.09317 | -0.08772 |
| 7 | – | 5 | paired | -0.10410 | -0.09649 |
| 8 | – | 5 | paired | -0.05713 | -0.05263 |
| 9 | – | 1 | paired | -0.07540 | -0.07018 |
| 10 | – | 2 | paired | -0.03789 | -0.03509 |
| 11 | – | 2 | paired | -0.04766 | -0.04386 |
| 12 | – | 2 | paired | -0.02904 | -0.02632 |
| 13 | – | 1 | paired | -0.05733 | -0.05263 |
| 14 | – | 2 | paired | -0.01925 | -0.01754 |
| 15 | – | 5 | paired | -0.04875 | -0.04386 |
| 16 | – | 1 | paired | -0.05818 | -0.05263 |
| 17 | – | 1 | paired | -0.04680 | -0.04386 |
| 18 | – | 5 | paired | -0.07349 | -0.07018 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05398 | -0.04971 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.07839 | -0.07310 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05605 | -0.05263 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04153 | -0.03801 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05432 | -0.04971 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0070 | 0.0032 | – | – | – |
| 2 | – | – | 0.0105 | 0.0024 | – | – | – |
| 3 | – | – | 0.0363 | 0.0044 | – | 368640 | – |
| 4 | – | – | 0.0378 | 0.0043 | – | 20480 | – |
| 5 | – | – | 0.0076 | 0.0032 | – | – | – |
| 6 | – | – | 0.0526 | 0.0043 | – | 20480 | – |
| 7 | – | – | 0.0472 | 0.0066 | – | 36864 | – |
| 8 | – | – | 0.0485 | 0.0042 | – | 20480 | – |
| 9 | – | – | 0.0319 | 0.0040 | – | 20480 | – |
| 10 | – | – | 0.0387 | 0.0045 | – | 4096 | – |
| 11 | – | – | 0.0354 | 0.0030 | – | 16384 | – |
| 12 | – | – | 0.0376 | 0.0044 | – | 20480 | – |
| 13 | – | – | 0.0394 | 0.0048 | – | 24576 | – |
| 14 | – | – | 0.0407 | 0.0089 | – | 16384 | – |
| 15 | – | – | 0.0314 | 0.0039 | – | 20480 | – |
| 16 | – | – | 0.0360 | 0.0050 | – | 20480 | – |
| 17 | – | – | 0.0393 | 0.0045 | – | 20480 | – |
| 18 | – | – | 0.0299 | 0.0031 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
