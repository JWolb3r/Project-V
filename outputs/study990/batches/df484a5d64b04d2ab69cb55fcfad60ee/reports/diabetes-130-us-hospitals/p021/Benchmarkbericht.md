# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28789 | 0.54590 |
| 2 | diabetes-130-us-hospitals | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.34690 | 0.56865 |
| 3 | diabetes-130-us-hospitals | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35581 | 0.57259 |
| 4 | diabetes-130-us-hospitals | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.26379 | 0.54061 |
| 5 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.27172 | 0.54558 |
| 6 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 7 | diabetes-130-us-hospitals | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35144 | 0.56804 |
| 8 | diabetes-130-us-hospitals | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30120 | 0.55348 |
| 9 | diabetes-130-us-hospitals | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.27895 | 0.54505 |
| 10 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 11 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30529 | 0.54771 |
| 12 | diabetes-130-us-hospitals | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30336 | 0.54796 |
| 13 | diabetes-130-us-hospitals | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29727 | 0.54346 |
| 14 | diabetes-130-us-hospitals | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32344 | 0.55437 |
| 15 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |
| 16 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30766 | 0.55412 |
| 17 | diabetes-130-us-hospitals | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29284 | 0.54456 |
| 18 | diabetes-130-us-hospitals | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29436 | 0.54321 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 10 | paired | -0.11170 | -0.03949 |
| 2 | – | 10 | paired | -0.05268 | -0.01674 |
| 3 | – | 15 | paired | -0.04306 | -0.01301 |
| 4 | – | 10 | paired | -0.13579 | -0.04477 |
| 5 | – | 6 | paired | -0.12801 | -0.03835 |
| 7 | – | 6 | paired | -0.04829 | -0.01589 |
| 8 | – | 6 | paired | -0.09853 | -0.03045 |
| 9 | – | 15 | paired | -0.11992 | -0.04054 |
| 11 | – | 10 | paired | -0.09430 | -0.03768 |
| 12 | – | 15 | paired | -0.09551 | -0.03764 |
| 13 | – | 6 | paired | -0.10246 | -0.04047 |
| 14 | – | 6 | paired | -0.07628 | -0.02956 |
| 16 | – | 15 | paired | -0.09121 | -0.03148 |
| 17 | – | 15 | paired | -0.10603 | -0.04104 |
| 18 | – | 10 | paired | -0.10523 | -0.04218 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08224 | -0.02828 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08504 | -0.02911 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09115 | -0.03287 |
| logistic | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10451 | -0.03584 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10673 | -0.04033 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.5806 | 0.4689 | – | 12009472 | – |
| 2 | – | – | 11.8361 | 0.4968 | – | 14704640 | – |
| 3 | – | – | 8.1260 | 0.5858 | – | 12996608 | – |
| 4 | – | – | 8.6548 | 0.4516 | – | 13496320 | – |
| 5 | – | – | 9.4084 | 0.3894 | – | 92295168 | – |
| 6 | – | – | 104.2921 | 0.7262 | – | – | – |
| 7 | – | – | 5.3267 | 0.5841 | – | 13639680 | – |
| 8 | – | – | 5.8491 | 0.5726 | – | 13479936 | – |
| 9 | – | – | 7.8197 | 0.5054 | – | 14811136 | – |
| 10 | – | – | 103.4745 | 0.7631 | – | – | – |
| 11 | – | – | 7.2353 | 0.4219 | – | 101629952 | – |
| 12 | – | – | 7.7030 | 0.4067 | – | 14692352 | – |
| 13 | – | – | 10.1039 | 0.4963 | – | 12091392 | – |
| 14 | – | – | 9.9320 | 0.7087 | – | 13082624 | – |
| 15 | – | – | 112.0176 | 0.6212 | – | – | – |
| 16 | – | – | 11.4561 | 0.4431 | – | 96092160 | – |
| 17 | – | – | 8.2266 | 0.8655 | – | 14688256 | – |
| 18 | – | – | 7.1732 | 0.5688 | – | 12419072 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
