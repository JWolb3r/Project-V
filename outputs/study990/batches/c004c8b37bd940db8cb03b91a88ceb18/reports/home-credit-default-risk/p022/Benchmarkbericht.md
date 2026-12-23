# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 5 | home-credit-default-risk | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 8 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 9 | home-credit-default-risk | logistic | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48356 | 0.91929 |
| 10 | home-credit-default-risk | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 11 | home-credit-default-risk | logistic | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 12 | home-credit-default-risk | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 13 | home-credit-default-risk | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 14 | home-credit-default-risk | logistic | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 15 | home-credit-default-risk | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 16 | home-credit-default-risk | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 17 | home-credit-default-risk | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 18 | home-credit-default-risk | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.01131 | +0.00020 |
| 2 | – | 8 | paired | -0.01131 | +0.00020 |
| 3 | – | 8 | paired | -0.01131 | +0.00020 |
| 5 | – | 4 | paired | -0.01123 | -0.00007 |
| 6 | – | 4 | paired | -0.01123 | -0.00007 |
| 9 | – | 4 | paired | -0.00664 | -0.00005 |
| 10 | – | 4 | paired | -0.01123 | -0.00007 |
| 11 | – | 7 | paired | -0.01202 | -0.00011 |
| 12 | – | 7 | paired | -0.01202 | -0.00011 |
| 13 | – | 7 | paired | -0.01202 | -0.00011 |
| 14 | – | 8 | paired | -0.01131 | +0.00020 |
| 15 | – | 7 | paired | -0.01202 | -0.00011 |
| 16 | – | 4 | paired | -0.01123 | -0.00007 |
| 17 | – | 7 | paired | -0.01202 | -0.00011 |
| 18 | – | 8 | paired | -0.01131 | +0.00020 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |
| logistic | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00999 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2737 | 0.6277 | – | 7319552 | – |
| 2 | – | – | 2.2725 | 0.6618 | – | 5750784 | – |
| 3 | – | – | 0.8798 | 0.5296 | – | 5873664 | – |
| 4 | – | – | 13.2640 | 1.2544 | – | – | – |
| 5 | – | – | 0.7082 | 0.3731 | – | 5701632 | – |
| 6 | – | – | 1.3208 | 0.4813 | – | 5840896 | – |
| 7 | – | – | 21.2071 | 1.1623 | – | – | – |
| 8 | – | – | 20.8833 | 1.0011 | – | – | – |
| 9 | – | – | 2.8068 | 0.7636 | – | 29204480 | – |
| 10 | – | – | 1.7555 | 0.7167 | – | 5898240 | – |
| 11 | – | – | 0.9180 | 0.6011 | – | 33095680 | – |
| 12 | – | – | 1.4633 | 0.6119 | – | 6529024 | – |
| 13 | – | – | 2.7285 | 0.6386 | – | 5754880 | – |
| 14 | – | – | 1.2807 | 0.4751 | – | 27938816 | – |
| 15 | – | – | 0.8938 | 0.5094 | – | 5701632 | – |
| 16 | – | – | 1.4546 | 0.5524 | – | 5898240 | – |
| 17 | – | – | 2.1384 | 0.5730 | – | 5701632 | – |
| 18 | – | – | 1.9675 | 0.5412 | – | 6266880 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
