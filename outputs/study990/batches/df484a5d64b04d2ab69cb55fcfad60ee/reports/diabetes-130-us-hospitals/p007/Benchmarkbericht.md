# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37580 | 0.57913 |
| 2 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 3 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37374 | 0.57292 |
| 4 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 5 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34453 | 0.55877 |
| 6 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37403 | 0.57466 |
| 7 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34902 | 0.55963 |
| 8 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |
| 9 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35694 | 0.56424 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.02379 | -0.00626 |
| 3 | – | 2 | paired | -0.02598 | -0.01101 |
| 5 | – | 4 | paired | -0.05506 | -0.02662 |
| 6 | – | 8 | paired | -0.02484 | -0.01094 |
| 7 | – | 8 | paired | -0.04985 | -0.02596 |
| 9 | – | 2 | paired | -0.04278 | -0.01969 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02487 | -0.00940 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04923 | -0.02409 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 35.5031 | 0.4718 | – | 25792512 | – |
| 2 | – | – | 101.7917 | 0.7884 | – | – | – |
| 3 | – | – | 37.4401 | 0.7511 | – | 25260032 | – |
| 4 | – | – | 134.2078 | 0.5719 | – | – | – |
| 5 | – | – | 42.3187 | 1.2475 | – | 101388288 | – |
| 6 | – | – | 28.6282 | 0.5148 | – | 26681344 | – |
| 7 | – | – | 33.0055 | 0.4864 | – | 89714688 | – |
| 8 | – | – | 112.1654 | 0.7413 | – | – | – |
| 9 | – | – | 33.8695 | 0.7714 | – | 93364224 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
