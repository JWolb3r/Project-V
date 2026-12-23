# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48056 | 0.91924 |
| 2 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 5 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 6 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 8 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48053 | 0.91911 |
| 9 | home-credit-default-risk | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48015 | 0.91921 |
| 10 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 11 | home-credit-default-risk | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 12 | home-credit-default-risk | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.00972 | +0.00016 |
| 2 | – | 4 | paired | -0.01123 | -0.00007 |
| 3 | – | 7 | paired | -0.01131 | +0.00020 |
| 6 | – | 4 | paired | -0.01123 | -0.00007 |
| 8 | – | 5 | paired | -0.01046 | -0.00028 |
| 9 | – | 4 | paired | -0.01004 | -0.00013 |
| 10 | – | 5 | paired | -0.01202 | -0.00011 |
| 11 | – | 7 | paired | -0.01132 | +0.00018 |
| 12 | – | 5 | paired | -0.01202 | -0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01100 | -0.00005 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01099 | -0.00001 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01113 | -0.00002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.0190 | 0.8409 | – | 9654272 | – |
| 2 | – | – | 2.9980 | 1.0315 | – | 5701632 | – |
| 3 | – | – | 3.1803 | 1.0182 | – | 10743808 | – |
| 4 | – | – | 13.2235 | 1.1365 | – | – | – |
| 5 | – | – | 26.2223 | 1.4822 | – | – | – |
| 6 | – | – | 2.0557 | 0.9911 | – | 5701632 | – |
| 7 | – | – | 28.2378 | 1.1361 | – | – | – |
| 8 | – | – | 5.4918 | 0.9677 | – | 6291456 | – |
| 9 | – | – | 3.7485 | 0.7410 | – | 35606528 | – |
| 10 | – | – | 3.7935 | 0.7727 | – | 6144000 | – |
| 11 | – | – | 3.6248 | 1.1255 | – | 24682496 | – |
| 12 | – | – | 3.1386 | 0.7856 | – | 37515264 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
