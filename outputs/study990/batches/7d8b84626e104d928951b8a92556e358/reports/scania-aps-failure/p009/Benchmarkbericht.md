# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83595 | 0.98738 |
| 2 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.79327 | 0.98456 |
| 3 | scania-aps-failure | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86256 | 0.98850 |
| 4 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83891 | 0.98731 |
| 5 | scania-aps-failure | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84918 | 0.98769 |
| 6 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 7 | scania-aps-failure | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84529 | 0.98750 |
| 8 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 9 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.04119 | -0.00238 |
| 2 | – | 9 | paired | -0.08527 | -0.00519 |
| 3 | – | 9 | paired | -0.01598 | -0.00125 |
| 4 | – | 8 | paired | -0.04588 | -0.00294 |
| 5 | – | 6 | paired | -0.02797 | -0.00206 |
| 7 | – | 8 | paired | -0.03950 | -0.00275 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02782 | -0.00202 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05745 | -0.00350 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3112 | 0.2651 | – | 4616192 | – |
| 2 | – | – | 0.9905 | 0.2168 | – | 5443584 | – |
| 3 | – | – | 1.7538 | 0.1568 | – | 22867968 | – |
| 4 | – | – | 1.0988 | 0.3317 | – | 5378048 | – |
| 5 | – | – | 1.2514 | 0.2331 | – | 23789568 | – |
| 6 | – | – | 5.5162 | 0.3748 | – | – | – |
| 7 | – | – | 1.7518 | 0.1889 | – | 24338432 | – |
| 8 | – | – | 4.8115 | 0.2868 | – | – | – |
| 9 | – | – | 4.9681 | 0.4470 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
