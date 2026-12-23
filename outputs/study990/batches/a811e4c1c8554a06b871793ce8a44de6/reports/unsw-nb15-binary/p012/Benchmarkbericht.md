# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85398 | 0.86863 |
| 2 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 3 | unsw-nb15-binary | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62102 | 0.64060 |
| 4 | unsw-nb15-binary | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.74174 | 0.74770 |
| 5 | unsw-nb15-binary | logistic | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68180 | 0.68995 |
| 6 | unsw-nb15-binary | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80960 | 0.82920 |
| 7 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 8 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 9 | unsw-nb15-binary | logistic | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80840 | 0.81903 |
| 10 | unsw-nb15-binary | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81937 | 0.83087 |
| 11 | unsw-nb15-binary | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84695 | 0.85911 |
| 12 | unsw-nb15-binary | logistic | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72244 | 0.74234 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.01380 | -0.00833 |
| 3 | – | 2 | paired | -0.24637 | -0.23604 |
| 4 | – | 7 | paired | -0.12604 | -0.12926 |
| 5 | – | 8 | paired | -0.18579 | -0.18682 |
| 6 | – | 8 | paired | -0.05799 | -0.04758 |
| 9 | – | 2 | paired | -0.05900 | -0.05761 |
| 10 | – | 8 | paired | -0.04822 | -0.04590 |
| 11 | – | 2 | paired | -0.02045 | -0.01753 |
| 12 | – | 7 | paired | -0.14534 | -0.13462 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13004 | -0.12635 |
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06490 | -0.06423 |
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10605 | -0.09732 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.3767 | 1.5678 | – | 3956736 | – |
| 2 | – | – | 15.0501 | 2.2527 | – | – | – |
| 3 | – | – | 0.5077 | 0.5958 | – | 4620288 | – |
| 4 | – | – | 0.4073 | 0.4883 | – | 5107712 | – |
| 5 | – | – | 0.4338 | 0.4544 | – | 24281088 | – |
| 6 | – | – | 3.9730 | 1.6204 | – | 3358720 | – |
| 7 | – | – | 8.3547 | 1.7886 | – | – | – |
| 8 | – | – | 15.7646 | 1.9350 | – | – | – |
| 9 | – | – | 0.4604 | 0.4242 | – | 25665536 | – |
| 10 | – | – | 1.0730 | 0.6706 | – | 2781184 | – |
| 11 | – | – | 2.5115 | 1.6797 | – | 3006464 | – |
| 12 | – | – | 0.7526 | 0.5376 | – | 23138304 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
