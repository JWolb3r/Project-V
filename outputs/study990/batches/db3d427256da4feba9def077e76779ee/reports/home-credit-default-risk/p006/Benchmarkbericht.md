# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48851 | 0.91945 |
| 2 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 4 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 5 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 6 | home-credit-default-risk | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48056 | 0.91922 |
| 7 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 8 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48802 | 0.91919 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.00169 | +0.00011 |
| 2 | – | 5 | paired | -0.01131 | +0.00020 |
| 6 | – | 4 | paired | -0.01043 | -0.00016 |
| 7 | – | 4 | paired | -0.01181 | -0.00010 |
| 8 | – | 3 | paired | -0.01123 | -0.00007 |
| 9 | – | 5 | paired | -0.00227 | +0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01145 | +0.00001 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00480 | +0.00002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.5693 | 0.8467 | – | 32829440 | – |
| 2 | – | – | 4.1797 | 0.9074 | – | 7544832 | – |
| 3 | – | – | 16.0287 | 1.1103 | – | – | – |
| 4 | – | – | 24.6280 | 1.4115 | – | – | – |
| 5 | – | – | 29.2003 | 1.2337 | – | – | – |
| 6 | – | – | 3.7860 | 0.8151 | – | 36675584 | – |
| 7 | – | – | 5.4461 | 0.7643 | – | 6012928 | – |
| 8 | – | – | 3.5997 | 0.8043 | – | 5701632 | – |
| 9 | – | – | 5.4928 | 0.8803 | – | 26357760 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
