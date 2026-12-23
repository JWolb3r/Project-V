# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31935 | 0.60226 |
| 3 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 4 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29490 | 0.56719 |
| 5 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35465 | 0.68274 |
| 6 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 7 | forest-cover-type | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27747 | 0.59298 |
| 8 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36116 | 0.67489 |
| 9 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.26963 | 0.54056 |
| 10 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29841 | 0.53493 |
| 11 | forest-cover-type | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33923 | 0.58850 |
| 12 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34344 | 0.67035 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.21728 | -0.12183 |
| 4 | – | 6 | paired | -0.23512 | -0.15918 |
| 5 | – | 6 | paired | -0.17537 | -0.04362 |
| 7 | – | 3 | paired | -0.25774 | -0.13156 |
| 8 | – | 3 | paired | -0.17405 | -0.04965 |
| 9 | – | 3 | paired | -0.26559 | -0.18398 |
| 10 | – | 1 | paired | -0.23821 | -0.18916 |
| 11 | – | 6 | paired | -0.19080 | -0.13787 |
| 12 | – | 1 | paired | -0.19319 | -0.05373 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.19588 | -0.09415 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.23130 | -0.13230 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.22194 | -0.13042 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 50.0959 | 0.8794 | – | – | – |
| 2 | – | – | 15.4500 | 0.6155 | – | 24752128 | – |
| 3 | – | – | 48.6229 | 0.9963 | – | – | – |
| 4 | – | – | 15.7982 | 0.7303 | – | 13934592 | – |
| 5 | – | – | 12.9645 | 0.6805 | – | 12402688 | – |
| 6 | – | – | 41.8490 | 1.0238 | – | – | – |
| 7 | – | – | 16.8160 | 0.7858 | – | 18087936 | – |
| 8 | – | – | 11.1509 | 0.7708 | – | 12820480 | – |
| 9 | – | – | 10.3030 | 0.7684 | – | 12759040 | – |
| 10 | – | – | 13.5093 | 0.8560 | – | 13680640 | – |
| 11 | – | – | 14.2483 | 0.6591 | – | 18673664 | – |
| 12 | – | – | 10.6966 | 0.6444 | – | 25387008 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
