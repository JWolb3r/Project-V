# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91922 |
| 3 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 4 | home-credit-default-risk | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47956 | 0.91924 |
| 5 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 6 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 7 | home-credit-default-risk | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | logistic | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47978 | 0.91930 |
| 10 | home-credit-default-risk | logistic | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 11 | home-credit-default-risk | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91927 |
| 12 | home-credit-default-risk | logistic | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.01202 | -0.00011 |
| 2 | – | 6 | paired | -0.01133 | +0.00015 |
| 4 | – | 5 | paired | -0.01142 | -0.00015 |
| 7 | – | 3 | paired | -0.01123 | -0.00007 |
| 8 | – | 3 | paired | -0.01123 | -0.00007 |
| 9 | – | 3 | paired | -0.01042 | -0.00003 |
| 10 | – | 5 | paired | -0.01202 | -0.00011 |
| 11 | – | 6 | paired | -0.01111 | +0.00020 |
| 12 | – | 6 | paired | -0.01132 | +0.00018 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01126 | -0.00001 |
| logistic | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01125 | +0.00001 |
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01152 | -0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.6292 | 0.9458 | – | 5701632 | – |
| 2 | – | – | 5.6089 | 0.9219 | – | 6619136 | – |
| 3 | – | – | 11.8284 | 1.2640 | – | – | – |
| 4 | – | – | 2.5901 | 0.7858 | – | 5754880 | – |
| 5 | – | – | 23.9929 | 1.2670 | – | – | – |
| 6 | – | – | 29.3970 | 1.0394 | – | – | – |
| 7 | – | – | 3.0575 | 0.8297 | – | 6365184 | – |
| 8 | – | – | 4.3706 | 1.0172 | – | 5701632 | – |
| 9 | – | – | 2.7952 | 1.0849 | – | 29470720 | – |
| 10 | – | – | 2.7717 | 0.6950 | – | 33705984 | – |
| 11 | – | – | 2.8559 | 0.8127 | – | 7626752 | – |
| 12 | – | – | 6.5407 | 0.7782 | – | 24838144 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
