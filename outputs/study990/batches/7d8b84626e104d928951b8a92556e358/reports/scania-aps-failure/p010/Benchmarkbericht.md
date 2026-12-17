# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.79327 | 0.98456 |
| 2 | scania-aps-failure | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84918 | 0.98769 |
| 3 | scania-aps-failure | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84529 | 0.98750 |
| 4 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 5 | scania-aps-failure | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86256 | 0.98850 |
| 6 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 7 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 8 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83595 | 0.98738 |
| 9 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83891 | 0.98731 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.08527 | -0.00519 |
| 2 | – | 4 | paired | -0.02797 | -0.00206 |
| 3 | – | 6 | paired | -0.03950 | -0.00275 |
| 5 | – | 7 | paired | -0.01598 | -0.00125 |
| 8 | – | 4 | paired | -0.04119 | -0.00238 |
| 9 | – | 6 | paired | -0.04588 | -0.00294 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.05745 | -0.00350 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02782 | -0.00202 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7809 | 0.1453 | – | 4464640 | – |
| 2 | – | – | 2.0082 | 0.1811 | – | 25169920 | – |
| 3 | – | – | 2.0547 | 0.1493 | – | 24514560 | – |
| 4 | – | – | 6.5044 | 0.2238 | – | – | – |
| 5 | – | – | 1.9100 | 0.2438 | – | 23568384 | – |
| 6 | – | – | 5.0870 | 0.3126 | – | – | – |
| 7 | – | – | 4.3476 | 0.3901 | – | – | – |
| 8 | – | – | 1.5843 | 0.3272 | – | 4239360 | – |
| 9 | – | – | 1.3978 | 0.2659 | – | 5079040 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
