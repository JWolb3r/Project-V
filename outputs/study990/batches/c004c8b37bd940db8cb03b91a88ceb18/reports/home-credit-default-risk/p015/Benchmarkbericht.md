# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 2 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47978 | 0.91930 |
| 4 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47936 | 0.91924 |
| 6 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 7 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 8 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 9 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 10 | home-credit-default-risk | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 11 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48038 | 0.91929 |
| 12 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.01091 | +0.00020 |
| 2 | – | 6 | paired | -0.01123 | -0.00007 |
| 3 | – | 8 | paired | -0.01050 | +0.00023 |
| 4 | – | 8 | paired | -0.01131 | +0.00020 |
| 5 | – | 7 | paired | -0.01162 | -0.00015 |
| 9 | – | 7 | paired | -0.01202 | -0.00011 |
| 10 | – | 6 | paired | -0.01123 | -0.00007 |
| 11 | – | 6 | paired | -0.00982 | -0.00005 |
| 12 | – | 7 | paired | -0.01202 | -0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01126 | -0.00001 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01078 | +0.00002 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.5319 | 0.8404 | – | 27639808 | – |
| 2 | – | – | 7.0104 | 0.8676 | – | 6590464 | – |
| 3 | – | – | 3.1053 | 1.0064 | – | 8638464 | – |
| 4 | – | – | 3.0072 | 0.9198 | – | 7180288 | – |
| 5 | – | – | 3.6358 | 1.1853 | – | 32186368 | – |
| 6 | – | – | 13.6621 | 1.6169 | – | – | – |
| 7 | – | – | 22.5737 | 1.2414 | – | – | – |
| 8 | – | – | 25.6125 | 1.1724 | – | – | – |
| 9 | – | – | 4.0492 | 1.0603 | – | 5926912 | – |
| 10 | – | – | 4.3405 | 1.0992 | – | 29679616 | – |
| 11 | – | – | 2.9379 | 0.8756 | – | 5701632 | – |
| 12 | – | – | 2.3114 | 0.9350 | – | 5939200 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
