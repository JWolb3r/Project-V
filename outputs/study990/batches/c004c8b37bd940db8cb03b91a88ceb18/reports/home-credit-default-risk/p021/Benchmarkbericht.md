# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48238 | 0.91932 |
| 2 | home-credit-default-risk | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47935 | 0.91921 |
| 3 | home-credit-default-risk | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 5 | home-credit-default-risk | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 8 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 9 | home-credit-default-risk | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 10 | home-credit-default-risk | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48134 | 0.91916 |
| 11 | home-credit-default-risk | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 12 | home-credit-default-risk | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 13 | home-credit-default-risk | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 14 | home-credit-default-risk | logistic | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 15 | home-credit-default-risk | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 16 | home-credit-default-risk | logistic | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 17 | home-credit-default-risk | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 18 | home-credit-default-risk | logistic | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.00861 | -0.00007 |
| 2 | – | 4 | paired | -0.01085 | -0.00013 |
| 3 | – | 7 | paired | -0.01202 | -0.00011 |
| 5 | – | 8 | paired | -0.01131 | +0.00020 |
| 6 | – | 7 | paired | -0.01202 | -0.00011 |
| 9 | – | 8 | paired | -0.01131 | +0.00020 |
| 10 | – | 8 | paired | -0.00895 | +0.00008 |
| 11 | – | 4 | paired | -0.01123 | -0.00007 |
| 12 | – | 4 | paired | -0.01123 | -0.00007 |
| 13 | – | 8 | paired | -0.01131 | +0.00020 |
| 14 | – | 8 | paired | -0.01131 | +0.00020 |
| 15 | – | 7 | paired | -0.01202 | -0.00011 |
| 16 | – | 7 | paired | -0.01202 | -0.00011 |
| 17 | – | 4 | paired | -0.01123 | -0.00007 |
| 18 | – | 4 | paired | -0.01123 | -0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |
| logistic | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01026 | +0.00000 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01073 | -0.00003 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.5133 | 0.9478 | – | 5701632 | – |
| 2 | – | – | 2.2225 | 1.0930 | – | 5767168 | – |
| 3 | – | – | 2.2518 | 0.8125 | – | 5701632 | – |
| 4 | – | – | 15.2378 | 1.2654 | – | – | – |
| 5 | – | – | 2.5428 | 0.9437 | – | 7065600 | – |
| 6 | – | – | 2.1048 | 0.9379 | – | 5701632 | – |
| 7 | – | – | 19.3621 | 1.2725 | – | – | – |
| 8 | – | – | 25.1697 | 1.2616 | – | – | – |
| 9 | – | – | 1.5064 | 1.0565 | – | 5914624 | – |
| 10 | – | – | 2.5606 | 0.9795 | – | 7524352 | – |
| 11 | – | – | 2.0579 | 0.8398 | – | 6049792 | – |
| 12 | – | – | 1.9566 | 0.9741 | – | 6553600 | – |
| 13 | – | – | 1.9022 | 1.0303 | – | 6848512 | – |
| 14 | – | – | 2.6211 | 0.8125 | – | 26230784 | – |
| 15 | – | – | 1.3610 | 0.8224 | – | 6295552 | – |
| 16 | – | – | 2.5125 | 0.8763 | – | 33116160 | – |
| 17 | – | – | 2.5669 | 0.8954 | – | 5701632 | – |
| 18 | – | – | 1.8951 | 0.7348 | – | 29798400 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
