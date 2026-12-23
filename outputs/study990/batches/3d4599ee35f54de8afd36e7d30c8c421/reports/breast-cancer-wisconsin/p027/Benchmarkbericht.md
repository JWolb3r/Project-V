# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 3 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 4 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 5 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92297 | 0.92982 |
| 6 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90747 | 0.91228 |
| 9 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 10 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93221 | 0.93860 |
| 11 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87686 | 0.88596 |
| 12 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94287 | 0.94737 |
| 13 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90575 | 0.91228 |
| 14 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92382 | 0.92982 |
| 15 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 16 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93435 | 0.93860 |
| 17 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.97128 | 0.97368 |
| 18 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88798 | 0.89474 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.05713 | -0.05263 |
| 5 | – | 2 | paired | -0.05818 | -0.05263 |
| 6 | – | 4 | paired | -0.05564 | -0.05263 |
| 7 | – | 3 | paired | -0.04899 | -0.04386 |
| 8 | – | 4 | paired | -0.07349 | -0.07018 |
| 9 | – | 3 | paired | -0.03789 | -0.03509 |
| 10 | – | 4 | paired | -0.04875 | -0.04386 |
| 11 | – | 4 | paired | -0.10410 | -0.09649 |
| 12 | – | 3 | paired | -0.04766 | -0.04386 |
| 13 | – | 2 | paired | -0.07540 | -0.07018 |
| 14 | – | 2 | paired | -0.05733 | -0.05263 |
| 15 | – | 3 | paired | -0.02904 | -0.02632 |
| 16 | – | 2 | paired | -0.04680 | -0.04386 |
| 17 | – | 3 | paired | -0.01925 | -0.01754 |
| 18 | – | 2 | paired | -0.09317 | -0.08772 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05398 | -0.04971 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05432 | -0.04971 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.07839 | -0.07310 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05605 | -0.05263 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04153 | -0.03801 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0238 | 0.0029 | – | 16384 | – |
| 2 | – | – | 0.0045 | 0.0023 | – | – | – |
| 3 | – | – | 0.0056 | 0.0023 | – | – | – |
| 4 | – | – | 0.0049 | 0.0023 | – | – | – |
| 5 | – | – | 0.0288 | 0.0028 | – | 16384 | – |
| 6 | – | – | 0.0329 | 0.0030 | – | 20480 | – |
| 7 | – | – | 0.0292 | 0.0031 | – | 286720 | – |
| 8 | – | – | 0.0304 | 0.0031 | – | 16384 | – |
| 9 | – | – | 0.0355 | 0.0031 | – | 20480 | – |
| 10 | – | – | 0.0257 | 0.0036 | – | 16384 | – |
| 11 | – | – | 0.0300 | 0.0032 | – | 16384 | – |
| 12 | – | – | 0.0428 | 0.0029 | – | 16384 | – |
| 13 | – | – | 0.0304 | 0.0031 | – | 16384 | – |
| 14 | – | – | 0.0262 | 0.0030 | – | 20480 | – |
| 15 | – | – | 0.0420 | 0.0032 | – | 16384 | – |
| 16 | – | – | 0.0418 | 0.0032 | – | 16384 | – |
| 17 | – | – | 0.0290 | 0.0030 | – | 16384 | – |
| 18 | – | – | 0.0370 | 0.0030 | – | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
