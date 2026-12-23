# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47917 | 0.91926 |
| 4 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 8 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 9 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 10 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47938 | 0.91929 |
| 11 | home-credit-default-risk | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 12 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47896 | 0.91926 |
| 13 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 14 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 15 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 16 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47938 | 0.91929 |
| 17 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47917 | 0.91929 |
| 18 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.01202 | -0.00011 |
| 2 | – | 8 | paired | -0.01202 | -0.00011 |
| 3 | – | 9 | paired | -0.01112 | +0.00018 |
| 4 | – | 7 | paired | -0.01123 | -0.00007 |
| 5 | – | 8 | paired | -0.01202 | -0.00011 |
| 6 | – | 9 | paired | -0.01131 | +0.00020 |
| 10 | – | 8 | paired | -0.01161 | -0.00010 |
| 11 | – | 7 | paired | -0.01123 | -0.00007 |
| 12 | – | 8 | paired | -0.01202 | -0.00013 |
| 13 | – | 9 | paired | -0.01131 | +0.00020 |
| 14 | – | 9 | paired | -0.01131 | +0.00020 |
| 15 | – | 7 | paired | -0.01123 | -0.00007 |
| 16 | – | 7 | paired | -0.01082 | -0.00005 |
| 17 | – | 7 | paired | -0.01102 | -0.00005 |
| 18 | – | 9 | paired | -0.01131 | +0.00020 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01138 | +0.00001 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01152 | +0.00001 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01145 | +0.00001 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01132 | +0.00000 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01152 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.3041 | 0.8398 | – | 35676160 | – |
| 2 | – | – | 2.1835 | 1.3717 | – | 5885952 | – |
| 3 | – | – | 1.9999 | 0.7958 | – | 8454144 | – |
| 4 | – | – | 2.4137 | 0.7507 | – | 5795840 | – |
| 5 | – | – | 2.7248 | 0.7435 | – | 5701632 | – |
| 6 | – | – | 2.6762 | 0.7771 | – | 22786048 | – |
| 7 | – | – | 12.8348 | 1.2081 | – | – | – |
| 8 | – | – | 22.0395 | 1.1637 | – | – | – |
| 9 | – | – | 22.6696 | 1.1036 | – | – | – |
| 10 | – | – | 3.7235 | 0.7996 | – | 5758976 | – |
| 11 | – | – | 2.2722 | 0.7755 | – | 28954624 | – |
| 12 | – | – | 1.7960 | 1.1497 | – | 7442432 | – |
| 13 | – | – | 2.0544 | 0.7729 | – | 6356992 | – |
| 14 | – | – | 2.0227 | 0.9714 | – | 6438912 | – |
| 15 | – | – | 1.9532 | 1.0596 | – | 8470528 | – |
| 16 | – | – | 4.2417 | 0.9113 | – | 10731520 | – |
| 17 | – | – | 2.0600 | 0.8715 | – | 8327168 | – |
| 18 | – | – | 3.0251 | 0.7800 | – | 7462912 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
