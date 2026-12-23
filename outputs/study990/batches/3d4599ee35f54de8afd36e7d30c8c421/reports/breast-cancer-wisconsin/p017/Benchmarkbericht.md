# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 3 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 4 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.93298 | 0.93860 |
| 5 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.94399 | 0.94737 |
| 6 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.97158 | 0.97368 |
| 7 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.96266 | 0.96491 |
| 8 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.99053 | 0.99123 |
| 9 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |
| 10 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.91475 | 0.92105 |
| 11 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 12 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.95213 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | – | 3 | paired | -0.04797 | -0.04386 |
| 5 | – | 1 | paired | -0.03716 | -0.03509 |
| 6 | – | 2 | paired | -0.01894 | -0.01754 |
| 7 | – | 1 | paired | -0.01849 | -0.01754 |
| 8 | – | 2 | paired | +0.00000 | +0.00000 |
| 9 | – | 1 | paired | -0.02902 | -0.02632 |
| 10 | – | 3 | paired | -0.06621 | -0.06140 |
| 11 | – | 2 | paired | -0.03789 | -0.03509 |
| 12 | – | 3 | paired | -0.02883 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02840 | -0.02632 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02838 | -0.02632 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03806 | -0.03509 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0088 | 0.0025 | – | – | – |
| 2 | – | – | 0.0086 | 0.0059 | – | – | – |
| 3 | – | – | 0.0070 | 0.0036 | – | – | – |
| 4 | – | – | 0.0408 | 0.0031 | – | 20480 | – |
| 5 | – | – | 0.0518 | 0.0029 | – | 16384 | – |
| 6 | – | – | 0.0383 | 0.0043 | – | 286720 | – |
| 7 | – | – | 0.0389 | 0.0036 | – | 20480 | – |
| 8 | – | – | 0.0377 | 0.0045 | – | 0 | – |
| 9 | – | – | 0.0414 | 0.0031 | – | 24576 | – |
| 10 | – | – | 0.0393 | 0.0048 | – | 20480 | – |
| 11 | – | – | 0.0372 | 0.0037 | – | 20480 | – |
| 12 | – | – | 0.0361 | 0.0033 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
