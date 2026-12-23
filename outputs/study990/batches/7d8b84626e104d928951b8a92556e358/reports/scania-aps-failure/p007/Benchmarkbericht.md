# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84437 | 0.98750 |
| 2 | scania-aps-failure | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84928 | 0.98775 |
| 3 | scania-aps-failure | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85071 | 0.98806 |
| 4 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83210 | 0.98694 |
| 5 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 6 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85060 | 0.98800 |
| 7 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 8 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 9 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84638 | 0.98794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.04042 | -0.00275 |
| 2 | – | 5 | paired | -0.02786 | -0.00200 |
| 3 | – | 8 | paired | -0.02784 | -0.00169 |
| 4 | – | 8 | paired | -0.04644 | -0.00281 |
| 6 | – | 5 | paired | -0.02655 | -0.00175 |
| 9 | – | 7 | paired | -0.03842 | -0.00231 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03714 | -0.00229 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03204 | -0.00215 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.0559 | 0.1318 | – | 25108480 | – |
| 2 | – | – | 1.1787 | 0.1992 | – | 24379392 | – |
| 3 | – | – | 1.1633 | 0.1503 | – | 22069248 | – |
| 4 | – | – | 1.8264 | 0.1628 | – | 4849664 | – |
| 5 | – | – | 5.9096 | 0.2272 | – | – | – |
| 6 | – | – | 0.9813 | 0.1141 | – | 5160960 | – |
| 7 | – | – | 4.8494 | 0.2564 | – | – | – |
| 8 | – | – | 3.3533 | 0.3125 | – | – | – |
| 9 | – | – | 1.1001 | 0.1198 | – | 5496832 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
