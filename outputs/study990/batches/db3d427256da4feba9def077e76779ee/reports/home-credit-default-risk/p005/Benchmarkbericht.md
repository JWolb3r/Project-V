# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 2 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 3 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47956 | 0.91922 |
| 4 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 5 | home-credit-default-risk | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47995 | 0.91921 |
| 6 | home-credit-default-risk | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48016 | 0.91922 |
| 7 | home-credit-default-risk | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48117 | 0.91927 |
| 8 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47957 | 0.91927 |
| 9 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48079 | 0.91934 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.01143 | -0.00016 |
| 5 | – | 4 | paired | -0.01033 | +0.00013 |
| 6 | – | 1 | paired | -0.01004 | -0.00011 |
| 7 | – | 2 | paired | -0.00982 | -0.00011 |
| 8 | – | 1 | paired | -0.01063 | -0.00007 |
| 9 | – | 4 | paired | -0.00949 | +0.00026 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01052 | +0.00001 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01006 | -0.00003 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.7831 | 1.3183 | – | – | – |
| 2 | – | – | 26.7797 | 1.4978 | – | – | – |
| 3 | – | – | 5.2264 | 1.2743 | – | 5791744 | – |
| 4 | – | – | 27.5283 | 1.2889 | – | – | – |
| 5 | – | – | 5.1479 | 1.2594 | – | 23781376 | – |
| 6 | – | – | 4.3186 | 1.0438 | – | 33185792 | – |
| 7 | – | – | 4.1283 | 0.9488 | – | 35844096 | – |
| 8 | – | – | 3.2440 | 0.7123 | – | 6627328 | – |
| 9 | – | – | 11.4078 | 1.2114 | – | 6258688 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
