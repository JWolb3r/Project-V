# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 7 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 8 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 10 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 11 | home-credit-default-risk | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 12 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 13 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91926 |
| 14 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 15 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 16 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 17 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 18 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.01202 | -0.00011 |
| 2 | – | 7 | paired | -0.01123 | -0.00007 |
| 3 | – | 9 | paired | -0.01202 | -0.00011 |
| 4 | – | 10 | paired | -0.01131 | +0.00020 |
| 5 | – | 10 | paired | -0.01131 | +0.00020 |
| 6 | – | 7 | paired | -0.01123 | -0.00008 |
| 8 | – | 10 | paired | -0.01131 | +0.00020 |
| 11 | – | 7 | paired | -0.01123 | -0.00007 |
| 12 | – | 10 | paired | -0.01131 | +0.00020 |
| 13 | – | 9 | paired | -0.01182 | -0.00013 |
| 14 | – | 10 | paired | -0.01131 | +0.00020 |
| 15 | – | 9 | paired | -0.01202 | -0.00011 |
| 16 | – | 7 | paired | -0.01123 | -0.00007 |
| 17 | – | 9 | paired | -0.01202 | -0.00011 |
| 18 | – | 7 | paired | -0.01123 | -0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01152 | +0.00000 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01145 | +0.00000 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01152 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.7786 | 0.7094 | – | 5701632 | – |
| 2 | – | – | 1.5947 | 0.5490 | – | 8007680 | – |
| 3 | – | – | 2.1005 | 0.5761 | – | 31985664 | – |
| 4 | – | – | 1.1313 | 0.5459 | – | 7090176 | – |
| 5 | – | – | 1.8097 | 0.6245 | – | 19058688 | – |
| 6 | – | – | 2.1592 | 0.6093 | – | 5939200 | – |
| 7 | – | – | 13.4759 | 1.7850 | – | – | – |
| 8 | – | – | 2.6890 | 0.8414 | – | 6111232 | – |
| 9 | – | – | 21.2442 | 1.5467 | – | – | – |
| 10 | – | – | 21.5594 | 1.5159 | – | – | – |
| 11 | – | – | 2.0761 | 0.5399 | – | 29687808 | – |
| 12 | – | – | 1.3952 | 0.5009 | – | 5791744 | – |
| 13 | – | – | 1.5080 | 0.7311 | – | 5701632 | – |
| 14 | – | – | 1.7871 | 0.7270 | – | 6287360 | – |
| 15 | – | – | 1.2272 | 0.7151 | – | 5701632 | – |
| 16 | – | – | 1.5941 | 0.6451 | – | 5701632 | – |
| 17 | – | – | 1.9749 | 0.8384 | – | 6598656 | – |
| 18 | – | – | 1.7996 | 0.7988 | – | 7434240 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
