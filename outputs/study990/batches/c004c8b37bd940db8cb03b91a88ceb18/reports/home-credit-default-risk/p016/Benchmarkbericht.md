# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 2 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47936 | 0.91924 |
| 4 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 5 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 6 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 8 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 9 | home-credit-default-risk | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47976 | 0.91922 |
| 10 | home-credit-default-risk | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91927 |
| 11 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48038 | 0.91930 |
| 12 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.01123 | -0.00008 |
| 2 | – | 5 | paired | -0.01202 | -0.00011 |
| 3 | – | 5 | paired | -0.01162 | -0.00015 |
| 6 | – | 7 | paired | -0.01131 | +0.00020 |
| 8 | – | 7 | paired | -0.01111 | +0.00021 |
| 9 | – | 4 | paired | -0.01044 | -0.00011 |
| 10 | – | 7 | paired | -0.01111 | +0.00020 |
| 11 | – | 5 | paired | -0.01060 | -0.00008 |
| 12 | – | 4 | paired | -0.01123 | -0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01105 | +0.00002 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01106 | -0.00002 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01145 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.5089 | 0.6845 | – | 5734400 | – |
| 2 | – | – | 3.5341 | 0.7935 | – | 6754304 | – |
| 3 | – | – | 4.7708 | 0.7355 | – | 33902592 | – |
| 4 | – | – | 13.5668 | 0.9844 | – | – | – |
| 5 | – | – | 23.8747 | 1.0168 | – | – | – |
| 6 | – | – | 3.4120 | 0.5446 | – | 7516160 | – |
| 7 | – | – | 23.7845 | 1.1882 | – | – | – |
| 8 | – | – | 2.5012 | 0.6768 | – | 8482816 | – |
| 9 | – | – | 1.9224 | 0.6937 | – | 32333824 | – |
| 10 | – | – | 2.2172 | 0.6143 | – | 22331392 | – |
| 11 | – | – | 2.2518 | 0.7575 | – | 5824512 | – |
| 12 | – | – | 3.3960 | 0.7296 | – | 5857280 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
