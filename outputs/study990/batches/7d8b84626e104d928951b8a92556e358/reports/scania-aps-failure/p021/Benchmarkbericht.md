# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.76171 | 0.98275 |
| 2 | scania-aps-failure | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80076 | 0.98562 |
| 3 | scania-aps-failure | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83623 | 0.98706 |
| 4 | scania-aps-failure | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79278 | 0.98475 |
| 5 | scania-aps-failure | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78538 | 0.98444 |
| 6 | scania-aps-failure | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79278 | 0.98475 |
| 7 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 8 | scania-aps-failure | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77034 | 0.98337 |
| 9 | scania-aps-failure | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.75874 | 0.98300 |
| 10 | scania-aps-failure | logistic | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77309 | 0.98344 |
| 11 | scania-aps-failure | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79854 | 0.98513 |
| 12 | scania-aps-failure | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79381 | 0.98487 |
| 13 | scania-aps-failure | logistic | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79684 | 0.98500 |
| 14 | scania-aps-failure | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83208 | 0.98687 |
| 15 | scania-aps-failure | logistic | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77725 | 0.98406 |
| 16 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 17 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 18 | scania-aps-failure | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78450 | 0.98406 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 17 | paired | -0.11683 | -0.00700 |
| 2 | – | 7 | paired | -0.07639 | -0.00413 |
| 3 | – | 7 | paired | -0.04091 | -0.00269 |
| 4 | – | 16 | paired | -0.09201 | -0.00550 |
| 5 | – | 17 | paired | -0.09316 | -0.00531 |
| 6 | – | 16 | paired | -0.09201 | -0.00550 |
| 8 | – | 7 | paired | -0.10681 | -0.00638 |
| 9 | – | 16 | paired | -0.12605 | -0.00725 |
| 10 | – | 17 | paired | -0.10545 | -0.00631 |
| 11 | – | 17 | paired | -0.08000 | -0.00462 |
| 12 | – | 7 | paired | -0.08334 | -0.00488 |
| 13 | – | 7 | paired | -0.08030 | -0.00475 |
| 14 | – | 16 | paired | -0.05272 | -0.00338 |
| 15 | – | 16 | paired | -0.10755 | -0.00619 |
| 18 | – | 17 | paired | -0.09404 | -0.00569 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08700 | -0.00521 |
| logistic | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09777 | -0.00575 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08719 | -0.00498 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10522 | -0.00629 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07202 | -0.00429 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4163 | 0.1429 | – | 5050368 | – |
| 2 | – | – | 0.2871 | 0.1524 | – | 3735552 | – |
| 3 | – | – | 0.4173 | 0.1144 | – | 3899392 | – |
| 4 | – | – | 0.3646 | 0.0814 | – | 3039232 | – |
| 5 | – | – | 0.3725 | 0.0976 | – | 4739072 | – |
| 6 | – | – | 0.5582 | 0.1044 | – | 2691072 | – |
| 7 | – | – | 4.9792 | 0.2776 | – | – | – |
| 8 | – | – | 0.4458 | 0.0788 | – | 3919872 | – |
| 9 | – | – | 0.3692 | 0.1319 | – | 3559424 | – |
| 10 | – | – | 0.4194 | 0.1570 | – | 22687744 | – |
| 11 | – | – | 0.6446 | 0.1120 | – | 3551232 | – |
| 12 | – | – | 0.4931 | 0.1605 | – | 3678208 | – |
| 13 | – | – | 0.5113 | 0.1131 | – | 23228416 | – |
| 14 | – | – | 0.4182 | 0.1429 | – | 4005888 | – |
| 15 | – | – | 0.4706 | 0.0924 | – | 23732224 | – |
| 16 | – | – | 3.4544 | 0.2358 | – | – | – |
| 17 | – | – | 4.0590 | 0.3616 | – | – | – |
| 18 | – | – | 0.3286 | 0.1068 | – | 5439488 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
