# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83722 | 0.98706 |
| 2 | scania-aps-failure | logistic | 42 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86774 | 0.98925 |
| 3 | scania-aps-failure | logistic | 123 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86834 | 0.98906 |
| 4 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 5 | scania-aps-failure | logistic | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84296 | 0.98750 |
| 6 | scania-aps-failure | logistic | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84575 | 0.98750 |
| 7 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 8 | scania-aps-failure | logistic | 456 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83484 | 0.98725 |
| 9 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.03992 | -0.00269 |
| 2 | – | 4 | paired | -0.00941 | -0.00050 |
| 3 | – | 9 | paired | -0.01020 | -0.00069 |
| 5 | – | 9 | paired | -0.03558 | -0.00225 |
| 6 | – | 7 | paired | -0.03904 | -0.00275 |
| 8 | – | 7 | paired | -0.04995 | -0.00300 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03818 | -0.00256 |
| logistic | party_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02319 | -0.00140 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.9249 | 0.2513 | – | 25223168 | – |
| 2 | – | – | 1.5425 | 0.3218 | – | 4034560 | – |
| 3 | – | – | 1.4149 | 0.2567 | – | 4747264 | – |
| 4 | – | – | 4.6817 | 0.3066 | – | – | – |
| 5 | – | – | 2.5892 | 0.1647 | – | 23248896 | – |
| 6 | – | – | 1.2217 | 0.2135 | – | 24195072 | – |
| 7 | – | – | 4.8682 | 0.4003 | – | – | – |
| 8 | – | – | 1.6214 | 0.1971 | – | 4644864 | – |
| 9 | – | – | 5.5392 | 0.3895 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
