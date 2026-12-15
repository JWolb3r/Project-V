# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 2 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.73209 | 0.99907 |
| 3 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77845 | 0.99905 |
| 4 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.66640 | 0.99895 |
| 5 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81015 | 0.99923 |
| 6 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59609 | 0.99882 |
| 7 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68453 | 0.99898 |
| 8 | credit-card-fraud | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.75940 | 0.99912 |
| 9 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 10 | credit-card-fraud | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78777 | 0.99907 |
| 11 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |
| 12 | credit-card-fraud | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55032 | 0.99875 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 11 | paired | -0.08831 | -0.00011 |
| 3 | – | 9 | paired | -0.04195 | -0.00012 |
| 4 | – | 1 | paired | -0.15400 | -0.00023 |
| 5 | – | 11 | paired | -0.01025 | +0.00005 |
| 6 | – | 1 | paired | -0.22431 | -0.00035 |
| 7 | – | 9 | paired | -0.13588 | -0.00019 |
| 8 | – | 9 | paired | -0.06101 | -0.00005 |
| 10 | – | 1 | paired | -0.03264 | -0.00011 |
| 12 | – | 11 | paired | -0.27008 | -0.00042 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.12606 | -0.00018 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.09217 | -0.00014 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.12124 | -0.00019 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2481 | 0.2613 | – | – | – |
| 2 | – | – | 0.4135 | 0.1812 | – | 5591040 | – |
| 3 | – | – | 0.5216 | 0.1991 | – | 7622656 | – |
| 4 | – | – | 0.5999 | 0.3022 | – | 7196672 | – |
| 5 | – | – | 0.5139 | 0.1838 | – | 5595136 | – |
| 6 | – | – | 0.4549 | 0.1925 | – | 6520832 | – |
| 7 | – | – | 0.4759 | 0.3471 | – | 8126464 | – |
| 8 | – | – | 0.5584 | 0.2280 | – | 9465856 | – |
| 9 | – | – | 1.1348 | 0.2511 | – | – | – |
| 10 | – | – | 0.4767 | 0.2283 | – | 10924032 | – |
| 11 | – | – | 1.0063 | 0.2572 | – | – | – |
| 12 | – | – | 0.5908 | 0.2315 | – | 8196096 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
