# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78538 | 0.98444 |
| 2 | scania-aps-failure | logistic | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77725 | 0.98406 |
| 3 | scania-aps-failure | logistic | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77309 | 0.98344 |
| 4 | scania-aps-failure | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83623 | 0.98706 |
| 5 | scania-aps-failure | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.75874 | 0.98300 |
| 6 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 7 | scania-aps-failure | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79854 | 0.98513 |
| 8 | scania-aps-failure | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78450 | 0.98406 |
| 9 | scania-aps-failure | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80076 | 0.98562 |
| 10 | scania-aps-failure | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79278 | 0.98475 |
| 11 | scania-aps-failure | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77034 | 0.98337 |
| 12 | scania-aps-failure | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.76171 | 0.98275 |
| 13 | scania-aps-failure | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79278 | 0.98475 |
| 14 | scania-aps-failure | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83208 | 0.98687 |
| 15 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 16 | scania-aps-failure | logistic | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79684 | 0.98500 |
| 17 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 18 | scania-aps-failure | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79381 | 0.98487 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 17 | paired | -0.09316 | -0.00531 |
| 2 | – | 15 | paired | -0.10755 | -0.00619 |
| 3 | – | 17 | paired | -0.10545 | -0.00631 |
| 4 | – | 6 | paired | -0.04091 | -0.00269 |
| 5 | – | 15 | paired | -0.12605 | -0.00725 |
| 7 | – | 17 | paired | -0.08000 | -0.00462 |
| 8 | – | 17 | paired | -0.09404 | -0.00569 |
| 9 | – | 6 | paired | -0.07639 | -0.00413 |
| 10 | – | 15 | paired | -0.09201 | -0.00550 |
| 11 | – | 6 | paired | -0.10681 | -0.00638 |
| 12 | – | 17 | paired | -0.11683 | -0.00700 |
| 13 | – | 15 | paired | -0.09201 | -0.00550 |
| 14 | – | 15 | paired | -0.05272 | -0.00338 |
| 16 | – | 6 | paired | -0.08030 | -0.00475 |
| 18 | – | 6 | paired | -0.08334 | -0.00488 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08700 | -0.00521 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07202 | -0.00429 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10522 | -0.00629 |
| logistic | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09777 | -0.00575 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08719 | -0.00498 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3799 | 0.1392 | – | 4157440 | – |
| 2 | – | – | 0.4354 | 0.1027 | – | 21557248 | – |
| 3 | – | – | 0.4429 | 0.1054 | – | 24035328 | – |
| 4 | – | – | 0.4392 | 0.0991 | – | 4231168 | – |
| 5 | – | – | 0.4442 | 0.0893 | – | 3547136 | – |
| 6 | – | – | 4.9794 | 0.2268 | – | – | – |
| 7 | – | – | 0.4707 | 0.1081 | – | 3510272 | – |
| 8 | – | – | 0.3212 | 0.0779 | – | 5406720 | – |
| 9 | – | – | 0.5675 | 0.1424 | – | 3911680 | – |
| 10 | – | – | 0.3553 | 0.0832 | – | 2760704 | – |
| 11 | – | – | 0.4181 | 0.0904 | – | 3858432 | – |
| 12 | – | – | 0.5516 | 0.1399 | – | 4026368 | – |
| 13 | – | – | 0.5865 | 0.1148 | – | 4591616 | – |
| 14 | – | – | 0.3520 | 0.0950 | – | 3731456 | – |
| 15 | – | – | 4.2141 | 0.2453 | – | – | – |
| 16 | – | – | 0.4145 | 0.1377 | – | 24043520 | – |
| 17 | – | – | 4.5745 | 0.2452 | – | – | – |
| 18 | – | – | 0.4169 | 0.0869 | – | 4149248 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
