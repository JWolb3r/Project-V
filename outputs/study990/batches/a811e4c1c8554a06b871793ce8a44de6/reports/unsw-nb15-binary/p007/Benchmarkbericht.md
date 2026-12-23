# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85901 | 0.86872 |
| 2 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 3 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82564 | 0.83648 |
| 4 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 5 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 6 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81221 | 0.82292 |
| 7 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84534 | 0.85649 |
| 8 | unsw-nb15-binary | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86604 | 0.87722 |
| 9 | unsw-nb15-binary | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87781 | 0.88898 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.00839 | -0.00792 |
| 3 | – | 5 | paired | -0.04195 | -0.04029 |
| 6 | – | 2 | paired | -0.05519 | -0.05372 |
| 7 | – | 4 | paired | -0.02244 | -0.02047 |
| 8 | – | 4 | paired | -0.00174 | +0.00026 |
| 9 | – | 5 | paired | +0.01022 | +0.01220 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00003 | +0.00151 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03986 | -0.03816 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.4857 | 1.8442 | – | 26271744 | – |
| 2 | – | – | 14.8531 | 1.9041 | – | – | – |
| 3 | – | – | 2.6146 | 1.7278 | – | 4100096 | – |
| 4 | – | – | 9.7662 | 1.7872 | – | – | – |
| 5 | – | – | 11.9597 | 2.0654 | – | – | – |
| 6 | – | – | 5.6159 | 2.2627 | – | 3579904 | – |
| 7 | – | – | 3.1590 | 1.5150 | – | 3002368 | – |
| 8 | – | – | 2.7392 | 2.1325 | – | 26202112 | – |
| 9 | – | – | 4.5859 | 1.8887 | – | 24158208 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
