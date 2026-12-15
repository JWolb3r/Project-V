# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 2 | home-credit-default-risk | logistic | 123 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47936 | 0.91924 |
| 3 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 4 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 5 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 6 | home-credit-default-risk | logistic | 42 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48056 | 0.91924 |
| 7 | home-credit-default-risk | logistic | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47978 | 0.91929 |
| 8 | home-credit-default-risk | logistic | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47996 | 0.91924 |
| 9 | home-credit-default-risk | logistic | 456 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47975 | 0.91919 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.01091 | +0.00020 |
| 2 | – | 4 | paired | -0.01162 | -0.00015 |
| 6 | – | 5 | paired | -0.00972 | +0.00016 |
| 7 | – | 3 | paired | -0.01042 | -0.00005 |
| 8 | – | 4 | paired | -0.01102 | -0.00015 |
| 9 | – | 3 | paired | -0.01045 | -0.00015 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01060 | -0.00004 |
| logistic | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01079 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.8321 | 0.9103 | – | 23085056 | – |
| 2 | – | – | 8.2951 | 1.3899 | – | 5947392 | – |
| 3 | – | – | 16.5869 | 1.4821 | – | – | – |
| 4 | – | – | 29.2895 | 1.4144 | – | – | – |
| 5 | – | – | 32.4223 | 1.1593 | – | – | – |
| 6 | – | – | 10.1936 | 0.8989 | – | 6098944 | – |
| 7 | – | – | 5.9741 | 1.2505 | – | 34127872 | – |
| 8 | – | – | 8.1385 | 1.1445 | – | 33239040 | – |
| 9 | – | – | 5.3272 | 1.2355 | – | 5701632 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
