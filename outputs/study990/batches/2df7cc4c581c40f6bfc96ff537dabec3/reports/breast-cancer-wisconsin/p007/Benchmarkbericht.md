# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95311 | 0.95614 |
| 3 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 4 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 5 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.98096 | 0.98246 |
| 7 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.99053 | 0.99123 |
| 8 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94287 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.02805 | -0.02632 |
| 5 | – | 4 | paired | -0.01947 | -0.01754 |
| 6 | – | 3 | paired | -0.00957 | -0.00877 |
| 7 | – | 1 | paired | +0.00938 | +0.00877 |
| 8 | – | 3 | paired | -0.02862 | -0.02632 |
| 9 | – | 4 | paired | -0.03809 | -0.03509 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00655 | -0.00585 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03158 | -0.02924 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0041 | 0.0022 | – | – | – |
| 2 | – | – | 0.0679 | 0.0039 | – | 110592 | – |
| 3 | – | – | 0.0066 | 0.0019 | – | – | – |
| 4 | – | – | 0.0057 | 0.0032 | – | – | – |
| 5 | – | – | 0.0265 | 0.0028 | – | 16384 | – |
| 6 | – | – | 0.0251 | 0.0026 | – | 20480 | – |
| 7 | – | – | 0.0255 | 0.0026 | – | 16384 | – |
| 8 | – | – | 0.0261 | 0.0032 | – | 299008 | – |
| 9 | – | – | 0.0263 | 0.0030 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
