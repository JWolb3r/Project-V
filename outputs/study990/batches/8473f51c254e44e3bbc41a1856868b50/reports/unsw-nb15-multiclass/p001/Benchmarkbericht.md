# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.27216 | 0.66484 |
| 2 | unsw-nb15-multiclass | logistic | 42 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31388 | 0.69450 |
| 3 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 4 | unsw-nb15-multiclass | logistic | 456 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31810 | 0.68585 |
| 5 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 6 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.27759 | 0.66114 |
| 7 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30133 | 0.66001 |
| 8 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 9 | unsw-nb15-multiclass | logistic | 123 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31029 | 0.67454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.07728 | -0.05281 |
| 2 | – | 8 | paired | -0.03483 | -0.02544 |
| 4 | – | 5 | paired | -0.03134 | -0.03180 |
| 6 | – | 3 | paired | -0.07024 | -0.05620 |
| 7 | – | 8 | paired | -0.04737 | -0.05993 |
| 9 | – | 3 | paired | -0.03753 | -0.04280 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03457 | -0.03335 |
| logistic | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06496 | -0.05632 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 17.0349 | 1.9997 | – | 24530944 | – |
| 2 | – | – | 20.3335 | 1.4385 | – | 3149824 | – |
| 3 | – | – | 41.7361 | 2.0768 | – | – | – |
| 4 | – | – | 18.6423 | 1.4189 | – | 4345856 | – |
| 5 | – | – | 51.0760 | 2.2689 | – | – | – |
| 6 | – | – | 16.1425 | 1.8842 | – | 24702976 | – |
| 7 | – | – | 22.6622 | 1.6330 | – | 25636864 | – |
| 8 | – | – | 52.5659 | 1.6048 | – | – | – |
| 9 | – | – | 20.3225 | 1.9128 | – | 3244032 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
