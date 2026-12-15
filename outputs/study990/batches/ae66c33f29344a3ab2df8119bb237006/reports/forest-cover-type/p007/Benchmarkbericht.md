# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40195 | 0.60728 |
| 3 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 4 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 5 | forest-cover-type | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.41073 | 0.69640 |
| 6 | forest-cover-type | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.42068 | 0.70084 |
| 7 | forest-cover-type | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.44945 | 0.70640 |
| 8 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38484 | 0.59821 |
| 9 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38842 | 0.58749 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.12807 | -0.11908 |
| 5 | – | 1 | paired | -0.12590 | -0.02768 |
| 6 | – | 3 | paired | -0.11453 | -0.02370 |
| 7 | – | 4 | paired | -0.08057 | -0.01997 |
| 8 | – | 3 | paired | -0.15037 | -0.12633 |
| 9 | – | 1 | paired | -0.14820 | -0.13660 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.14222 | -0.12734 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.10700 | -0.02378 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 48.6127 | 0.9358 | – | – | – |
| 2 | – | – | 12.9913 | 0.8819 | – | 12451840 | – |
| 3 | – | – | 50.7992 | 0.9841 | – | – | – |
| 4 | – | – | 44.8720 | 0.8965 | – | – | – |
| 5 | – | – | 21.2560 | 0.7922 | – | 25546752 | – |
| 6 | – | – | 15.2652 | 0.5669 | – | 18563072 | – |
| 7 | – | – | 23.0543 | 0.8562 | – | 21250048 | – |
| 8 | – | – | 14.7315 | 0.8587 | – | 12189696 | – |
| 9 | – | – | 20.7251 | 0.9685 | – | 18812928 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
