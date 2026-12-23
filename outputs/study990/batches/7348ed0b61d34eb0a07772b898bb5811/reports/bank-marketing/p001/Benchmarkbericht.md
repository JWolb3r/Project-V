# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48518 | 0.88267 |
| 2 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 3 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 4 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 5 | bank-marketing | logistic | 123 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61550 | 0.89196 |
| 6 | bank-marketing | logistic | 456 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60896 | 0.89174 |
| 7 | bank-marketing | logistic | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50066 | 0.88455 |
| 8 | bank-marketing | logistic | 42 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51886 | 0.88411 |
| 9 | bank-marketing | logistic | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60948 | 0.89130 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.12111 | -0.00818 |
| 5 | – | 2 | paired | +0.00920 | +0.00111 |
| 6 | – | 3 | paired | +0.01875 | +0.00288 |
| 7 | – | 3 | paired | -0.08954 | -0.00431 |
| 8 | – | 4 | paired | -0.08583 | -0.00675 |
| 9 | – | 4 | paired | +0.00479 | +0.00044 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01929 | -0.00092 |
| logistic | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06862 | -0.00402 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1270 | 0.0422 | – | 6098944 | – |
| 2 | – | – | 0.3175 | 0.0584 | – | – | – |
| 3 | – | – | 0.2308 | 0.0466 | – | – | – |
| 4 | – | – | 0.2578 | 0.0517 | – | – | – |
| 5 | – | – | 0.1382 | 0.0427 | – | 778240 | – |
| 6 | – | – | 0.0997 | 0.0467 | – | 864256 | – |
| 7 | – | – | 0.1090 | 0.0394 | – | 6873088 | – |
| 8 | – | – | 0.0888 | 0.0508 | – | 888832 | – |
| 9 | – | – | 0.1022 | 0.0497 | – | 5734400 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
