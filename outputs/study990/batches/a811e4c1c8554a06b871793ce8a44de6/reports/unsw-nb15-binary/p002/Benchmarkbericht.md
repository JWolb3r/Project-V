# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 2 | unsw-nb15-binary | logistic | 123 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87330 | 0.88301 |
| 3 | unsw-nb15-binary | logistic | 42 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84741 | 0.86375 |
| 4 | unsw-nb15-binary | logistic | 456 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86017 | 0.87358 |
| 5 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 6 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 7 | unsw-nb15-binary | logistic | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83737 | 0.84819 |
| 8 | unsw-nb15-binary | logistic | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.80314 | 0.81411 |
| 9 | unsw-nb15-binary | logistic | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82524 | 0.84342 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | +0.00571 | +0.00623 |
| 3 | – | 1 | paired | -0.01999 | -0.01289 |
| 4 | – | 5 | paired | -0.00761 | -0.00338 |
| 7 | – | 1 | paired | -0.03002 | -0.02845 |
| 8 | – | 5 | paired | -0.06464 | -0.06285 |
| 9 | – | 6 | paired | -0.04235 | -0.03336 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04567 | -0.04156 |
| logistic | party_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00730 | -0.00335 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.9874 | 1.9012 | – | – | – |
| 2 | – | – | 6.2086 | 1.6113 | – | 3461120 | – |
| 3 | – | – | 3.0774 | 0.8340 | – | 3280896 | – |
| 4 | – | – | 0.6637 | 0.8551 | – | 2867200 | – |
| 5 | – | – | 8.4239 | 2.1775 | – | – | – |
| 6 | – | – | 12.0817 | 2.2051 | – | – | – |
| 7 | – | – | 5.1560 | 1.5240 | – | 26247168 | – |
| 8 | – | – | 5.5797 | 1.6292 | – | 25534464 | – |
| 9 | – | – | 1.2804 | 0.8532 | – | 22380544 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
