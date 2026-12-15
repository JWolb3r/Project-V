# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91926 |
| 2 | home-credit-default-risk | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91922 |
| 3 | home-credit-default-risk | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48198 | 0.91932 |
| 4 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48112 | 0.91909 |
| 5 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 6 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 7 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 8 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48116 | 0.91924 |
| 9 | home-credit-default-risk | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 10 | home-credit-default-risk | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 11 | home-credit-default-risk | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 12 | home-credit-default-risk | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.01112 | +0.00018 |
| 2 | – | 7 | paired | -0.01133 | +0.00015 |
| 3 | – | 7 | paired | -0.00830 | +0.00024 |
| 4 | – | 6 | paired | -0.00987 | -0.00029 |
| 8 | – | 5 | paired | -0.00904 | -0.00010 |
| 9 | – | 5 | paired | -0.01123 | -0.00007 |
| 10 | – | 6 | paired | -0.01202 | -0.00011 |
| 11 | – | 6 | paired | -0.01202 | -0.00011 |
| 12 | – | 5 | paired | -0.01123 | -0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01052 | +0.00002 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01145 | +0.00000 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01008 | -0.00008 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.7831 | 0.7107 | – | 6451200 | – |
| 2 | – | – | 16.9820 | 0.9900 | – | 6725632 | – |
| 3 | – | – | 1.2856 | 0.8587 | – | 22327296 | – |
| 4 | – | – | 12.0584 | 1.0720 | – | 7127040 | – |
| 5 | – | – | 12.0278 | 1.1700 | – | – | – |
| 6 | – | – | 24.6878 | 1.4346 | – | – | – |
| 7 | – | – | 25.6376 | 1.1901 | – | – | – |
| 8 | – | – | 4.1402 | 0.8822 | – | 5701632 | – |
| 9 | – | – | 1.1503 | 0.4935 | – | 5844992 | – |
| 10 | – | – | 1.0106 | 0.4939 | – | 7569408 | – |
| 11 | – | – | 1.5182 | 0.5648 | – | 34451456 | – |
| 12 | – | – | 1.6298 | 0.5001 | – | 29192192 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
