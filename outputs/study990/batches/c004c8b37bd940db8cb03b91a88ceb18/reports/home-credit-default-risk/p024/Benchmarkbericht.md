# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91922 |
| 2 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48250 | 0.91908 |
| 4 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 6 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 7 | home-credit-default-risk | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48098 | 0.91929 |
| 10 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 11 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 12 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 13 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 14 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 15 | home-credit-default-risk | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 16 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 17 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 18 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 11 | paired | -0.01133 | +0.00015 |
| 2 | – | 11 | paired | -0.01131 | +0.00020 |
| 3 | – | 11 | paired | -0.00778 | +0.00000 |
| 4 | – | 6 | paired | -0.01123 | -0.00007 |
| 5 | – | 11 | paired | -0.01132 | +0.00018 |
| 7 | – | 6 | paired | -0.01123 | -0.00007 |
| 8 | – | 6 | paired | -0.01123 | -0.00007 |
| 9 | – | 10 | paired | -0.01001 | -0.00010 |
| 12 | – | 11 | paired | -0.01131 | +0.00020 |
| 13 | – | 6 | paired | -0.01123 | -0.00007 |
| 14 | – | 10 | paired | -0.01202 | -0.00011 |
| 15 | – | 10 | paired | -0.01202 | -0.00011 |
| 16 | – | 10 | paired | -0.01202 | -0.00013 |
| 17 | – | 6 | paired | -0.01123 | -0.00007 |
| 18 | – | 10 | paired | -0.01202 | -0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01152 | -0.00001 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01152 | +0.00000 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01085 | +0.00001 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01034 | -0.00007 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 11.8375 | 0.9848 | – | 8237056 | – |
| 2 | – | – | 0.8807 | 0.5076 | – | 6225920 | – |
| 3 | – | – | 0.7037 | 0.4083 | – | 6193152 | – |
| 4 | – | – | 0.7912 | 0.4768 | – | 6467584 | – |
| 5 | – | – | 1.3817 | 0.5494 | – | 25350144 | – |
| 6 | – | – | 13.4711 | 1.3383 | – | – | – |
| 7 | – | – | 3.8766 | 0.7837 | – | 29257728 | – |
| 8 | – | – | 1.1280 | 0.4232 | – | 5701632 | – |
| 9 | – | – | 0.7754 | 0.5098 | – | 6377472 | – |
| 10 | – | – | 22.4723 | 0.9974 | – | – | – |
| 11 | – | – | 23.1029 | 1.0107 | – | – | – |
| 12 | – | – | 0.7301 | 0.3661 | – | 6049792 | – |
| 13 | – | – | 1.1169 | 0.5341 | – | 5701632 | – |
| 14 | – | – | 1.0505 | 0.3912 | – | 7106560 | – |
| 15 | – | – | 13.4551 | 0.8189 | – | 33357824 | – |
| 16 | – | – | 1.1349 | 0.5713 | – | 5701632 | – |
| 17 | – | – | 1.2132 | 0.5241 | – | 5701632 | – |
| 18 | – | – | 0.9217 | 0.4046 | – | 5701632 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
