# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 2 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 4 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 5 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 6 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 10 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 11 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 12 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 13 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 14 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 15 | home-credit-default-risk | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 16 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 17 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 18 | home-credit-default-risk | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.01111 | +0.00021 |
| 2 | – | 4 | paired | -0.01202 | -0.00011 |
| 6 | – | 3 | paired | -0.01123 | -0.00007 |
| 7 | – | 4 | paired | -0.01202 | -0.00011 |
| 8 | – | 5 | paired | -0.01131 | +0.00020 |
| 9 | – | 5 | paired | -0.01131 | +0.00020 |
| 10 | – | 4 | paired | -0.01202 | -0.00011 |
| 11 | – | 5 | paired | -0.01131 | +0.00020 |
| 12 | – | 4 | paired | -0.01202 | -0.00011 |
| 13 | – | 4 | paired | -0.01202 | -0.00011 |
| 14 | – | 3 | paired | -0.01123 | -0.00007 |
| 15 | – | 5 | paired | -0.01131 | +0.00020 |
| 16 | – | 3 | paired | -0.01123 | -0.00007 |
| 17 | – | 3 | paired | -0.01123 | -0.00007 |
| 18 | – | 3 | paired | -0.01123 | -0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01145 | +0.00001 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.1986 | 0.9439 | – | 9584640 | – |
| 2 | – | – | 2.0741 | 1.0862 | – | 6803456 | – |
| 3 | – | – | 15.2528 | 1.1253 | – | – | – |
| 4 | – | – | 24.6288 | 1.3535 | – | – | – |
| 5 | – | – | 22.2401 | 1.2074 | – | – | – |
| 6 | – | – | 1.6022 | 1.0321 | – | 9089024 | – |
| 7 | – | – | 1.9878 | 0.7646 | – | 33988608 | – |
| 8 | – | – | 2.5453 | 1.0239 | – | 6881280 | – |
| 9 | – | – | 1.7850 | 0.9744 | – | 6918144 | – |
| 10 | – | – | 2.1910 | 1.2616 | – | 5906432 | – |
| 11 | – | – | 2.0050 | 1.0596 | – | 7172096 | – |
| 12 | – | – | 1.9726 | 1.0057 | – | 9179136 | – |
| 13 | – | – | 2.6769 | 0.8454 | – | 5722112 | – |
| 14 | – | – | 1.9994 | 0.9079 | – | 6717440 | – |
| 15 | – | – | 2.6324 | 1.2157 | – | 21676032 | – |
| 16 | – | – | 2.3217 | 1.2091 | – | 10694656 | – |
| 17 | – | – | 2.2877 | 0.9518 | – | 5861376 | – |
| 18 | – | – | 1.9977 | 1.0285 | – | 28946432 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
