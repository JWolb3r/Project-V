# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 2 | unsw-nb15-binary | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71330 | 0.73080 |
| 3 | unsw-nb15-binary | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86131 | 0.87186 |
| 4 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 5 | unsw-nb15-binary | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84453 | 0.85973 |
| 6 | unsw-nb15-binary | logistic | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.75517 | 0.77268 |
| 7 | unsw-nb15-binary | logistic | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.76446 | 0.77097 |
| 8 | unsw-nb15-binary | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85275 | 0.86580 |
| 9 | unsw-nb15-binary | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.82328 | 0.83807 |
| 10 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 11 | unsw-nb15-binary | logistic | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83777 | 0.85152 |
| 12 | unsw-nb15-binary | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.79087 | 0.80131 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.15409 | -0.14584 |
| 3 | – | 10 | paired | -0.00628 | -0.00492 |
| 5 | – | 4 | paired | -0.02325 | -0.01723 |
| 6 | – | 10 | paired | -0.11242 | -0.10409 |
| 7 | – | 1 | paired | -0.10294 | -0.10567 |
| 8 | – | 10 | paired | -0.01485 | -0.01097 |
| 9 | – | 1 | paired | -0.04411 | -0.03857 |
| 11 | – | 4 | paired | -0.03001 | -0.02544 |
| 12 | – | 4 | paired | -0.07691 | -0.07565 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06121 | -0.05600 |
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04529 | -0.04173 |
| logistic | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08179 | -0.07840 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.3524 | 2.2053 | – | – | – |
| 2 | – | – | 1.5446 | 1.2773 | – | 3977216 | – |
| 3 | – | – | 2.6364 | 1.3400 | – | 3600384 | – |
| 4 | – | – | 10.8139 | 2.0288 | – | – | – |
| 5 | – | – | 1.4807 | 1.4673 | – | 3633152 | – |
| 6 | – | – | 1.3980 | 1.1176 | – | 23748608 | – |
| 7 | – | – | 1.6896 | 1.7991 | – | 25952256 | – |
| 8 | – | – | 1.1602 | 1.2340 | – | 3493888 | – |
| 9 | – | – | 1.8025 | 1.6438 | – | 3760128 | – |
| 10 | – | – | 13.2258 | 1.9681 | – | – | – |
| 11 | – | – | 3.3555 | 1.5858 | – | 23990272 | – |
| 12 | – | – | 1.4200 | 1.2238 | – | 5091328 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
