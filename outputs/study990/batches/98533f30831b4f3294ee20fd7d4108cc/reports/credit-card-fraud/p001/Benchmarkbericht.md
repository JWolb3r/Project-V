# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 2 | credit-card-fraud | logistic | 42 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83589 | 0.99930 |
| 3 | credit-card-fraud | logistic | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78310 | 0.99909 |
| 4 | credit-card-fraud | logistic | 456 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78432 | 0.99907 |
| 5 | credit-card-fraud | logistic | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.80986 | 0.99914 |
| 6 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 7 | credit-card-fraud | logistic | 123 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.75220 | 0.99910 |
| 8 | credit-card-fraud | logistic | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.53373 | 0.99856 |
| 9 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | +0.01549 | +0.00012 |
| 3 | – | 6 | paired | -0.03730 | -0.00009 |
| 4 | – | 9 | paired | -0.03608 | -0.00011 |
| 5 | – | 1 | paired | -0.01054 | -0.00004 |
| 7 | – | 1 | paired | -0.06820 | -0.00007 |
| 8 | – | 9 | paired | -0.28667 | -0.00061 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02960 | -0.00002 |
| logistic | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11150 | -0.00025 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1719 | 0.2333 | – | – | – |
| 2 | – | – | 0.4752 | 0.2057 | – | 10059776 | – |
| 3 | – | – | 0.5407 | 0.2518 | – | 10276864 | – |
| 4 | – | – | 0.5498 | 0.2228 | – | 7331840 | – |
| 5 | – | – | 0.5121 | 0.2041 | – | 11567104 | – |
| 6 | – | – | 1.3733 | 0.4319 | – | – | – |
| 7 | – | – | 0.4395 | 0.2532 | – | 9658368 | – |
| 8 | – | – | 0.6023 | 0.2899 | – | 9732096 | – |
| 9 | – | – | 1.2487 | 0.4420 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
