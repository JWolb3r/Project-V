# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 2 | unsw-nb15-binary | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61299 | 0.63674 |
| 3 | unsw-nb15-binary | logistic | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.73048 | 0.74551 |
| 4 | unsw-nb15-binary | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67732 | 0.70252 |
| 5 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 6 | unsw-nb15-binary | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79622 | 0.81016 |
| 7 | unsw-nb15-binary | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83420 | 0.85080 |
| 8 | unsw-nb15-binary | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70028 | 0.70305 |
| 9 | unsw-nb15-binary | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.74466 | 0.77666 |
| 10 | unsw-nb15-binary | logistic | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70775 | 0.72728 |
| 11 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 12 | unsw-nb15-binary | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80127 | 0.81597 |
| 13 | unsw-nb15-binary | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60473 | 0.60872 |
| 14 | unsw-nb15-binary | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85118 | 0.86468 |
| 15 | unsw-nb15-binary | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72782 | 0.73634 |
| 16 | unsw-nb15-binary | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69590 | 0.72565 |
| 17 | unsw-nb15-binary | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.64331 | 0.66388 |
| 18 | unsw-nb15-binary | logistic | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69455 | 0.72452 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 11 | paired | -0.25460 | -0.24004 |
| 3 | – | 11 | paired | -0.13711 | -0.13127 |
| 4 | – | 5 | paired | -0.19046 | -0.17444 |
| 6 | – | 11 | paired | -0.07137 | -0.06662 |
| 7 | – | 11 | paired | -0.03339 | -0.02598 |
| 8 | – | 5 | paired | -0.16750 | -0.17391 |
| 9 | – | 5 | paired | -0.12312 | -0.10030 |
| 10 | – | 1 | paired | -0.15964 | -0.14936 |
| 12 | – | 1 | paired | -0.06612 | -0.06067 |
| 13 | – | 1 | paired | -0.26266 | -0.26792 |
| 14 | – | 5 | paired | -0.01660 | -0.01228 |
| 15 | – | 1 | paired | -0.13958 | -0.14030 |
| 16 | – | 11 | paired | -0.17169 | -0.15112 |
| 17 | – | 1 | paired | -0.22409 | -0.21276 |
| 18 | – | 5 | paired | -0.17323 | -0.15244 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15238 | -0.14494 |
| logistic | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15666 | -0.14436 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13510 | -0.12857 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09136 | -0.08368 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19488 | -0.18492 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.0468 | 1.6595 | – | – | – |
| 2 | – | – | 0.6751 | 1.4840 | – | 4276224 | – |
| 3 | – | – | 0.6707 | 1.4080 | – | 24174592 | – |
| 4 | – | – | 1.1360 | 1.5797 | – | 5525504 | – |
| 5 | – | – | 7.7575 | 1.8642 | – | – | – |
| 6 | – | – | 1.0566 | 1.3078 | – | 4292608 | – |
| 7 | – | – | 0.8964 | 1.5167 | – | 3530752 | – |
| 8 | – | – | 1.0976 | 1.6699 | – | 4636672 | – |
| 9 | – | – | 0.5183 | 1.4559 | – | 3911680 | – |
| 10 | – | – | 0.4025 | 1.0778 | – | 25800704 | – |
| 11 | – | – | 11.6816 | 1.9825 | – | – | – |
| 12 | – | – | 0.6515 | 1.5242 | – | 4096000 | – |
| 13 | – | – | 1.5424 | 1.3875 | – | 3772416 | – |
| 14 | – | – | 1.3102 | 1.3208 | – | 3923968 | – |
| 15 | – | – | 1.1947 | 1.3539 | – | 3006464 | – |
| 16 | – | – | 0.2947 | 1.1223 | – | 2981888 | – |
| 17 | – | – | 0.3833 | 1.3475 | – | 3284992 | – |
| 18 | – | – | 0.7412 | 1.3775 | – | 24412160 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
