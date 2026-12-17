# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47997 | 0.91926 |
| 2 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 3 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47938 | 0.91929 |
| 4 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 5 | home-credit-default-risk | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48295 | 0.91924 |
| 6 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 7 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 8 | home-credit-default-risk | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47937 | 0.91927 |
| 9 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47976 | 0.91924 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.01032 | +0.00018 |
| 2 | – | 4 | paired | -0.01102 | -0.00005 |
| 3 | – | 7 | paired | -0.01091 | +0.00021 |
| 5 | – | 4 | paired | -0.00725 | -0.00010 |
| 8 | – | 6 | paired | -0.01162 | -0.00011 |
| 9 | – | 6 | paired | -0.01122 | -0.00015 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01105 | +0.00001 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00973 | -0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.0294 | 0.8961 | – | 22876160 | – |
| 2 | – | – | 2.8262 | 0.7376 | – | 6762496 | – |
| 3 | – | – | 3.9709 | 1.0016 | – | 5951488 | – |
| 4 | – | – | 14.4285 | 1.0698 | – | – | – |
| 5 | – | – | 6.2038 | 0.8092 | – | 34304000 | – |
| 6 | – | – | 21.3890 | 1.3724 | – | – | – |
| 7 | – | – | 27.7081 | 1.3226 | – | – | – |
| 8 | – | – | 2.4712 | 0.9183 | – | 30683136 | – |
| 9 | – | – | 12.8474 | 0.8079 | – | 5701632 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
