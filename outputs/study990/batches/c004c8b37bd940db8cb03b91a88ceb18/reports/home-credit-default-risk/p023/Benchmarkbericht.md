# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 6 | home-credit-default-risk | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 10 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 11 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 12 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 13 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 14 | home-credit-default-risk | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 15 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47917 | 0.91927 |
| 16 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47995 | 0.91919 |
| 17 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 18 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.01123 | -0.00007 |
| 2 | – | 13 | paired | -0.01131 | +0.00020 |
| 3 | – | 9 | paired | -0.01123 | -0.00007 |
| 4 | – | 12 | paired | -0.01202 | -0.00011 |
| 5 | – | 13 | paired | -0.01132 | +0.00018 |
| 6 | – | 12 | paired | -0.01202 | -0.00011 |
| 7 | – | 13 | paired | -0.01131 | +0.00020 |
| 8 | – | 9 | paired | -0.01123 | -0.00007 |
| 10 | – | 12 | paired | -0.01202 | -0.00011 |
| 11 | – | 9 | paired | -0.01102 | -0.00005 |
| 14 | – | 9 | paired | -0.01123 | -0.00007 |
| 15 | – | 13 | paired | -0.01111 | +0.00020 |
| 16 | – | 12 | paired | -0.01104 | -0.00020 |
| 17 | – | 13 | paired | -0.01131 | +0.00020 |
| 18 | – | 12 | paired | -0.01202 | -0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01113 | -0.00002 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01145 | +0.00001 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.0987 | 1.0042 | – | 5701632 | – |
| 2 | – | – | 2.9029 | 1.0471 | – | 8032256 | – |
| 3 | – | – | 1.7472 | 0.8208 | – | 5861376 | – |
| 4 | – | – | 1.6590 | 0.8363 | – | 5709824 | – |
| 5 | – | – | 2.3716 | 0.7748 | – | 8257536 | – |
| 6 | – | – | 2.2291 | 0.8654 | – | 31105024 | – |
| 7 | – | – | 2.2545 | 0.7663 | – | 25423872 | – |
| 8 | – | – | 0.1149 | 0.7522 | – | 9232384 | – |
| 9 | – | – | 14.4568 | 1.3516 | – | – | – |
| 10 | – | – | 1.5122 | 0.8205 | – | 6492160 | – |
| 11 | – | – | 5.5806 | 0.7087 | – | 6660096 | – |
| 12 | – | – | 22.5677 | 1.1148 | – | – | – |
| 13 | – | – | 21.3270 | 1.1245 | – | – | – |
| 14 | – | – | 1.5891 | 1.0089 | – | 29863936 | – |
| 15 | – | – | 1.6952 | 0.6390 | – | 8011776 | – |
| 16 | – | – | 2.0779 | 0.7581 | – | 6746112 | – |
| 17 | – | – | 2.2012 | 0.8130 | – | 5943296 | – |
| 18 | – | – | 1.5964 | 0.6164 | – | 6295552 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
