# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33847 | 0.55950 |
| 2 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32466 | 0.55334 |
| 3 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33470 | 0.55106 |
| 4 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 5 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 6 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34018 | 0.55619 |
| 7 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33156 | 0.55397 |
| 8 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34720 | 0.56646 |
| 9 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32470 | 0.55658 |
| 10 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |
| 11 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35307 | 0.57134 |
| 12 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35512 | 0.57220 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.06125 | -0.02443 |
| 2 | – | 5 | paired | -0.07493 | -0.03205 |
| 3 | – | 10 | paired | -0.06417 | -0.03453 |
| 6 | – | 4 | paired | -0.05955 | -0.02774 |
| 7 | – | 5 | paired | -0.06802 | -0.03142 |
| 8 | – | 4 | paired | -0.05253 | -0.01747 |
| 9 | – | 10 | paired | -0.07417 | -0.02902 |
| 11 | – | 5 | paired | -0.04651 | -0.01404 |
| 12 | – | 10 | paired | -0.04375 | -0.01340 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.06955 | -0.02960 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05768 | -0.02308 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05440 | -0.02202 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.7877 | 0.4825 | – | 26742784 | – |
| 2 | – | – | 13.3612 | 0.6122 | – | 23035904 | – |
| 3 | – | – | 20.8925 | 0.5401 | – | 93863936 | – |
| 4 | – | – | 92.6041 | 0.8711 | – | – | – |
| 5 | – | – | 97.3121 | 0.6804 | – | – | – |
| 6 | – | – | 20.4539 | 0.4731 | – | 24711168 | – |
| 7 | – | – | 15.8996 | 0.4925 | – | 24309760 | – |
| 8 | – | – | 20.8166 | 0.5854 | – | 90210304 | – |
| 9 | – | – | 20.1602 | 0.5016 | – | 26324992 | – |
| 10 | – | – | 105.5684 | 0.7250 | – | – | – |
| 11 | – | – | 21.2311 | 0.5093 | – | 98951168 | – |
| 12 | – | – | 16.5991 | 0.4420 | – | 27250688 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
