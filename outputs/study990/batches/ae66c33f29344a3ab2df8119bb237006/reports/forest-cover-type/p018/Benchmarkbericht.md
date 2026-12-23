# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34344 | 0.67035 |
| 3 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 4 | forest-cover-type | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.27747 | 0.59298 |
| 5 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36116 | 0.67489 |
| 6 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29490 | 0.56719 |
| 7 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26963 | 0.54056 |
| 8 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35465 | 0.68274 |
| 9 | forest-cover-type | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33923 | 0.58850 |
| 10 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 11 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29841 | 0.53493 |
| 12 | forest-cover-type | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31935 | 0.60226 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.19319 | -0.05373 |
| 4 | – | 3 | paired | -0.25774 | -0.13156 |
| 5 | – | 3 | paired | -0.17405 | -0.04965 |
| 6 | – | 10 | paired | -0.23512 | -0.15918 |
| 7 | – | 3 | paired | -0.26559 | -0.18398 |
| 8 | – | 10 | paired | -0.17537 | -0.04362 |
| 9 | – | 10 | paired | -0.19080 | -0.13787 |
| 11 | – | 1 | paired | -0.23821 | -0.18916 |
| 12 | – | 1 | paired | -0.21728 | -0.12183 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.23130 | -0.13230 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.22194 | -0.13042 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.19588 | -0.09415 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 50.2718 | 0.8957 | – | – | – |
| 2 | – | – | 10.6052 | 0.9394 | – | 18669568 | – |
| 3 | – | – | 50.0157 | 0.9012 | – | – | – |
| 4 | – | – | 16.8532 | 0.9115 | – | 18063360 | – |
| 5 | – | – | 11.8435 | 0.7126 | – | 12754944 | – |
| 6 | – | – | 15.8620 | 0.6988 | – | 14336000 | – |
| 7 | – | – | 10.4336 | 0.7898 | – | 12750848 | – |
| 8 | – | – | 12.9938 | 0.7568 | – | 14028800 | – |
| 9 | – | – | 14.5827 | 0.9551 | – | 17924096 | – |
| 10 | – | – | 43.5579 | 1.1146 | – | – | – |
| 11 | – | – | 13.7275 | 0.7052 | – | 14077952 | – |
| 12 | – | – | 16.3119 | 0.7039 | – | 25001984 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
