# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85060 | 0.98800 |
| 2 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84638 | 0.98794 |
| 3 | scania-aps-failure | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84928 | 0.98775 |
| 4 | scania-aps-failure | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84437 | 0.98750 |
| 5 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 6 | scania-aps-failure | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85071 | 0.98806 |
| 7 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83210 | 0.98694 |
| 8 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 9 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.02655 | -0.00175 |
| 2 | – | 8 | paired | -0.03842 | -0.00231 |
| 3 | – | 5 | paired | -0.02786 | -0.00200 |
| 4 | – | 8 | paired | -0.04042 | -0.00275 |
| 6 | – | 9 | paired | -0.02784 | -0.00169 |
| 7 | – | 9 | paired | -0.04644 | -0.00281 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03714 | -0.00229 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03204 | -0.00215 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1719 | 0.2146 | – | 4669440 | – |
| 2 | – | – | 1.3500 | 0.2823 | – | 4751360 | – |
| 3 | – | – | 1.3377 | 0.1601 | – | 25587712 | – |
| 4 | – | – | 1.9987 | 0.1553 | – | 23977984 | – |
| 5 | – | – | 4.3429 | 0.4079 | – | – | – |
| 6 | – | – | 1.0152 | 0.3064 | – | 23527424 | – |
| 7 | – | – | 1.5676 | 0.1641 | – | 4726784 | – |
| 8 | – | – | 4.4149 | 0.2195 | – | – | – |
| 9 | – | – | 5.5110 | 0.4427 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
