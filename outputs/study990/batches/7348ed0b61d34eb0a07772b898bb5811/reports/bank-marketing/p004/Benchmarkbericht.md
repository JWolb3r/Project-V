# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 2 | bank-marketing | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.53945 | 0.88157 |
| 3 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 4 | bank-marketing | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 6 | bank-marketing | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46987 | 0.88300 |
| 7 | bank-marketing | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60505 | 0.89207 |
| 8 | bank-marketing | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.59510 | 0.89019 |
| 9 | bank-marketing | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61608 | 0.89285 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.06524 | -0.00929 |
| 4 | – | 1 | paired | -0.13736 | -0.00785 |
| 6 | – | 3 | paired | -0.12033 | -0.00586 |
| 7 | – | 5 | paired | +0.00036 | +0.00122 |
| 8 | – | 3 | paired | +0.00489 | +0.00133 |
| 9 | – | 1 | paired | +0.00978 | +0.00199 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00501 | +0.00151 |
| logistic | party_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10764 | -0.00767 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3154 | 0.0783 | – | – | – |
| 2 | – | – | 0.1946 | 0.0474 | – | 86016 | – |
| 3 | – | – | 0.3449 | 0.1035 | – | – | – |
| 4 | – | – | 0.1255 | 0.0352 | – | 77824 | – |
| 5 | – | – | 0.3829 | 0.0630 | – | – | – |
| 6 | – | – | 0.1089 | 0.0367 | – | 962560 | – |
| 7 | – | – | 0.1403 | 0.0292 | – | 5758976 | – |
| 8 | – | – | 0.2007 | 0.0605 | – | 7233536 | – |
| 9 | – | – | 0.1404 | 0.0322 | – | 5468160 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
