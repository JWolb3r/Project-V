# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47956 | 0.91924 |
| 2 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 3 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 4 | home-credit-default-risk | logistic | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48690 | 0.91930 |
| 5 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 6 | home-credit-default-risk | logistic | 456 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | logistic | 42 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48017 | 0.91927 |
| 8 | home-credit-default-risk | logistic | 123 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48369 | 0.91911 |
| 9 | home-credit-default-risk | logistic | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.01072 | +0.00016 |
| 4 | – | 2 | paired | -0.00330 | -0.00003 |
| 6 | – | 2 | paired | -0.01123 | -0.00007 |
| 7 | – | 5 | paired | -0.01011 | +0.00020 |
| 8 | – | 3 | paired | -0.00729 | -0.00028 |
| 9 | – | 3 | paired | -0.01202 | -0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00868 | +0.00001 |
| logistic | party_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00954 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.5275 | 0.9321 | – | 24338432 | – |
| 2 | – | – | 17.0973 | 1.0675 | – | – | – |
| 3 | – | – | 23.3337 | 1.3343 | – | – | – |
| 4 | – | – | 6.4980 | 0.7983 | – | 33935360 | – |
| 5 | – | – | 27.1849 | 1.2509 | – | – | – |
| 6 | – | – | 2.6558 | 0.7556 | – | 6135808 | – |
| 7 | – | – | 4.6766 | 1.0205 | – | 7917568 | – |
| 8 | – | – | 8.5522 | 0.7508 | – | 5808128 | – |
| 9 | – | – | 3.1589 | 0.8697 | – | 37416960 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
