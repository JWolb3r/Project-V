# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47068 | 0.88256 |
| 2 | bank-marketing | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47260 | 0.88278 |
| 3 | bank-marketing | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.59718 | 0.89152 |
| 4 | bank-marketing | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 6 | bank-marketing | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 8 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 9 | bank-marketing | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 10 | bank-marketing | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61384 | 0.89229 |
| 11 | bank-marketing | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.60322 | 0.89052 |
| 12 | bank-marketing | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47081 | 0.88300 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.13562 | -0.00829 |
| 2 | – | 7 | paired | -0.11760 | -0.00608 |
| 3 | – | 8 | paired | -0.00750 | +0.00066 |
| 4 | – | 5 | paired | -0.13736 | -0.00785 |
| 6 | – | 8 | paired | -0.13575 | -0.00785 |
| 9 | – | 7 | paired | -0.12127 | -0.00586 |
| 10 | – | 5 | paired | +0.00754 | +0.00144 |
| 11 | – | 7 | paired | +0.01301 | +0.00166 |
| 12 | – | 8 | paired | -0.13388 | -0.00785 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08254 | -0.00409 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08691 | -0.00457 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08670 | -0.00468 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0658 | 0.0235 | – | 7016448 | – |
| 2 | – | – | 0.1418 | 0.0450 | – | 6471680 | – |
| 3 | – | – | 0.0964 | 0.0281 | – | 5885952 | – |
| 4 | – | – | 0.0926 | 0.0299 | – | 61440 | – |
| 5 | – | – | 0.3454 | 0.0791 | – | – | – |
| 6 | – | – | 0.1053 | 0.0288 | – | 290816 | – |
| 7 | – | – | 0.4441 | 0.0638 | – | – | – |
| 8 | – | – | 0.3436 | 0.0541 | – | – | – |
| 9 | – | – | 0.1003 | 0.0394 | – | 1953792 | – |
| 10 | – | – | 0.0806 | 0.0335 | – | 425984 | – |
| 11 | – | – | 0.1229 | 0.0348 | – | 1630208 | – |
| 12 | – | – | 0.0593 | 0.0279 | – | 217088 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
