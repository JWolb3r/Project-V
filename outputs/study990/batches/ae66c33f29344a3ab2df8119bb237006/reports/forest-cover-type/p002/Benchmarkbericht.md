# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.46323 | 0.70208 |
| 3 | forest-cover-type | logistic | 123 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32050 | 0.59969 |
| 4 | forest-cover-type | logistic | 42 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34392 | 0.58737 |
| 5 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 6 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 7 | forest-cover-type | logistic | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.46319 | 0.70573 |
| 8 | forest-cover-type | logistic | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.41930 | 0.62535 |
| 9 | forest-cover-type | logistic | 456 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.44586 | 0.68983 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.07340 | -0.02200 |
| 3 | – | 6 | paired | -0.20953 | -0.12667 |
| 4 | – | 1 | paired | -0.19270 | -0.13672 |
| 7 | – | 6 | paired | -0.06683 | -0.02064 |
| 8 | – | 5 | paired | -0.11591 | -0.09920 |
| 9 | – | 5 | paired | -0.08935 | -0.03472 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16386 | -0.09937 |
| logistic | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08538 | -0.04728 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 50.5360 | 0.8891 | – | – | – |
| 2 | – | – | 22.3728 | 0.9323 | – | 24166400 | – |
| 3 | – | – | 28.3110 | 0.7894 | – | 11755520 | – |
| 4 | – | – | 20.2990 | 0.7344 | – | 18214912 | – |
| 5 | – | – | 50.1752 | 0.9994 | – | – | – |
| 6 | – | – | 43.5980 | 1.0723 | – | – | – |
| 7 | – | – | 23.3821 | 0.8058 | – | 19853312 | – |
| 8 | – | – | 24.2378 | 0.8568 | – | 19947520 | – |
| 9 | – | – | 17.4497 | 0.7999 | – | 12107776 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
