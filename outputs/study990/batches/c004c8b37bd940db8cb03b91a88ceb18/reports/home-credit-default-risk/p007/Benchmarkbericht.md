# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48096 | 0.91924 |
| 2 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 3 | home-credit-default-risk | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47896 | 0.91926 |
| 4 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47938 | 0.91930 |
| 5 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 6 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 7 | home-credit-default-risk | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47938 | 0.91930 |
| 8 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48056 | 0.91924 |
| 9 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48057 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.01002 | -0.00015 |
| 3 | – | 6 | paired | -0.01132 | +0.00018 |
| 4 | – | 5 | paired | -0.01161 | -0.00008 |
| 7 | – | 2 | paired | -0.01082 | -0.00003 |
| 8 | – | 2 | paired | -0.00964 | -0.00010 |
| 9 | – | 6 | paired | -0.00971 | +0.00020 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01032 | +0.00001 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01072 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.9818 | 1.4897 | – | 15683584 | – |
| 2 | – | – | 13.6964 | 1.3623 | – | – | – |
| 3 | – | – | 4.9272 | 0.9350 | – | 24924160 | – |
| 4 | – | – | 8.7122 | 1.4050 | – | 8843264 | – |
| 5 | – | – | 26.2601 | 1.5693 | – | – | – |
| 6 | – | – | 32.6259 | 1.2154 | – | – | – |
| 7 | – | – | 4.2659 | 0.9644 | – | 34299904 | – |
| 8 | – | – | 4.3092 | 0.9921 | – | 6299648 | – |
| 9 | – | – | 12.1499 | 0.9091 | – | 7344128 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
