# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47937 | 0.91927 |
| 3 | home-credit-default-risk | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 6 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 7 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 9 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 10 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 11 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48037 | 0.91926 |
| 12 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 13 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 14 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 15 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 16 | home-credit-default-risk | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 17 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 18 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.01131 | +0.00020 |
| 2 | – | 5 | paired | -0.01083 | -0.00007 |
| 3 | – | 5 | paired | -0.01123 | -0.00007 |
| 4 | – | 5 | paired | -0.01123 | -0.00007 |
| 7 | – | 8 | paired | -0.01131 | +0.00020 |
| 9 | – | 6 | paired | -0.01202 | -0.00011 |
| 10 | – | 5 | paired | -0.01123 | -0.00007 |
| 11 | – | 6 | paired | -0.01062 | -0.00013 |
| 12 | – | 8 | paired | -0.01131 | +0.00020 |
| 13 | – | 8 | paired | -0.01111 | +0.00021 |
| 14 | – | 5 | paired | -0.01123 | -0.00007 |
| 15 | – | 6 | paired | -0.01202 | -0.00011 |
| 16 | – | 6 | paired | -0.01202 | -0.00011 |
| 17 | – | 8 | paired | -0.01131 | +0.00020 |
| 18 | – | 6 | paired | -0.01202 | -0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01152 | +0.00001 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01139 | +0.00001 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01152 | +0.00001 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01152 | +0.00001 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01099 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.9356 | 0.5141 | – | 25313280 | – |
| 2 | – | – | 1.8831 | 0.5377 | – | 5701632 | – |
| 3 | – | – | 0.7733 | 0.5735 | – | 29331456 | – |
| 4 | – | – | 1.1697 | 0.5409 | – | 5701632 | – |
| 5 | – | – | 14.2452 | 1.5571 | – | – | – |
| 6 | – | – | 20.8857 | 1.4137 | – | – | – |
| 7 | – | – | 1.2320 | 0.5402 | – | 6991872 | – |
| 8 | – | – | 23.6750 | 1.1076 | – | – | – |
| 9 | – | – | 1.2278 | 0.4489 | – | 6295552 | – |
| 10 | – | – | 2.1927 | 0.5240 | – | 5701632 | – |
| 11 | – | – | 0.7040 | 0.5397 | – | 6070272 | – |
| 12 | – | – | 1.4083 | 0.7196 | – | 8089600 | – |
| 13 | – | – | 0.8029 | 0.5323 | – | 7299072 | – |
| 14 | – | – | 1.8937 | 0.5284 | – | 8658944 | – |
| 15 | – | – | 1.4777 | 0.5629 | – | 5701632 | – |
| 16 | – | – | 4.6999 | 0.6658 | – | 33411072 | – |
| 17 | – | – | 3.0247 | 0.5850 | – | 7274496 | – |
| 18 | – | – | 1.3213 | 0.6670 | – | 5754880 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
