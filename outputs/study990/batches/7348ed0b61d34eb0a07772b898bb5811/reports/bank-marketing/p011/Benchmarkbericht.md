# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50604 | 0.88245 |
| 2 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 3 | bank-marketing | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.60602 | 0.89152 |
| 4 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 5 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 6 | bank-marketing | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48212 | 0.88389 |
| 7 | bank-marketing | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51193 | 0.88300 |
| 8 | bank-marketing | logistic | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49898 | 0.88455 |
| 9 | bank-marketing | logistic | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.59813 | 0.89185 |
| 10 | bank-marketing | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50154 | 0.88311 |
| 11 | bank-marketing | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.60976 | 0.89196 |
| 12 | bank-marketing | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.60289 | 0.89163 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.09865 | -0.00840 |
| 3 | – | 4 | paired | +0.01581 | +0.00265 |
| 6 | – | 4 | paired | -0.10809 | -0.00498 |
| 7 | – | 2 | paired | -0.09437 | -0.00785 |
| 8 | – | 4 | paired | -0.09122 | -0.00431 |
| 9 | – | 2 | paired | -0.00816 | +0.00100 |
| 10 | – | 5 | paired | -0.10314 | -0.00774 |
| 11 | – | 2 | paired | +0.00346 | +0.00111 |
| 12 | – | 5 | paired | -0.00180 | +0.00077 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02679 | -0.00147 |
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06926 | -0.00387 |
| logistic | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06601 | -0.00391 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1497 | 0.0406 | – | 5529600 | – |
| 2 | – | – | 0.3254 | 0.1317 | – | – | – |
| 3 | – | – | 0.0756 | 0.0476 | – | 1163264 | – |
| 4 | – | – | 0.3778 | 0.0762 | – | – | – |
| 5 | – | – | 0.3781 | 0.0537 | – | – | – |
| 6 | – | – | 0.1640 | 0.1240 | – | 1708032 | – |
| 7 | – | – | 0.1241 | 0.0361 | – | 696320 | – |
| 8 | – | – | 0.1733 | 0.0644 | – | 6758400 | – |
| 9 | – | – | 0.1802 | 0.0737 | – | 5488640 | – |
| 10 | – | – | 0.1335 | 0.0657 | – | 1359872 | – |
| 11 | – | – | 0.1550 | 0.0577 | – | 143360 | – |
| 12 | – | – | 0.0931 | 0.0455 | – | 696320 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
