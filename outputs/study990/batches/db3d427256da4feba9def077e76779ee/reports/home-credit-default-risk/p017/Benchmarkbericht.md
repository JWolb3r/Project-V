# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47937 | 0.91927 |
| 3 | home-credit-default-risk | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47896 | 0.91926 |
| 4 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47937 | 0.91926 |
| 5 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 6 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 7 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 8 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47938 | 0.91930 |
| 9 | home-credit-default-risk | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 10 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47917 | 0.91929 |
| 11 | home-credit-default-risk | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 12 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.01131 | +0.00020 |
| 2 | – | 6 | paired | -0.01162 | -0.00011 |
| 3 | – | 6 | paired | -0.01202 | -0.00013 |
| 4 | – | 5 | paired | -0.01083 | -0.00008 |
| 8 | – | 5 | paired | -0.01082 | -0.00003 |
| 9 | – | 5 | paired | -0.01123 | -0.00007 |
| 10 | – | 7 | paired | -0.01111 | +0.00021 |
| 11 | – | 7 | paired | -0.01131 | +0.00020 |
| 12 | – | 6 | paired | -0.01202 | -0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01118 | +0.00002 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01139 | +0.00000 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01152 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.0945 | 0.8371 | – | 9199616 | – |
| 2 | – | – | 3.6341 | 0.8079 | – | 6197248 | – |
| 3 | – | – | 4.9371 | 0.9248 | – | 34578432 | – |
| 4 | – | – | 4.4561 | 0.8537 | – | 5697536 | – |
| 5 | – | – | 12.9187 | 1.2316 | – | – | – |
| 6 | – | – | 20.9040 | 1.2142 | – | – | – |
| 7 | – | – | 22.2487 | 1.2256 | – | – | – |
| 8 | – | – | 2.7965 | 1.0543 | – | 8851456 | – |
| 9 | – | – | 4.3528 | 1.0080 | – | 35643392 | – |
| 10 | – | – | 3.6266 | 1.0639 | – | 8232960 | – |
| 11 | – | – | 2.7539 | 1.0035 | – | 22900736 | – |
| 12 | – | – | 2.5176 | 1.2947 | – | 6299648 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
