# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 2 | bank-marketing | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 3 | bank-marketing | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50537 | 0.88267 |
| 4 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 5 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 6 | bank-marketing | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46984 | 0.88289 |
| 7 | bank-marketing | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58691 | 0.89008 |
| 8 | bank-marketing | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47088 | 0.88322 |
| 9 | bank-marketing | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.53783 | 0.88212 |
| 10 | bank-marketing | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 11 | bank-marketing | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46890 | 0.88289 |
| 12 | bank-marketing | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 13 | bank-marketing | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 14 | bank-marketing | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 15 | bank-marketing | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46987 | 0.88300 |
| 16 | bank-marketing | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 17 | bank-marketing | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 18 | bank-marketing | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.12127 | -0.00586 |
| 3 | – | 5 | paired | -0.09932 | -0.00818 |
| 6 | – | 5 | paired | -0.13485 | -0.00796 |
| 7 | – | 4 | paired | -0.00329 | +0.00122 |
| 8 | – | 4 | paired | -0.11933 | -0.00564 |
| 9 | – | 1 | paired | -0.06847 | -0.00874 |
| 10 | – | 5 | paired | -0.13575 | -0.00785 |
| 11 | – | 1 | paired | -0.13739 | -0.00796 |
| 12 | – | 5 | paired | -0.00031 | +0.00111 |
| 13 | – | 1 | paired | -0.13736 | -0.00785 |
| 14 | – | 1 | paired | -0.13736 | -0.00785 |
| 15 | – | 4 | paired | -0.12033 | -0.00586 |
| 16 | – | 4 | paired | -0.12127 | -0.00586 |
| 17 | – | 5 | paired | -0.13575 | -0.00785 |
| 18 | – | 1 | paired | +0.00688 | +0.00133 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08567 | -0.00413 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11933 | -0.00734 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09214 | -0.00483 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08308 | -0.00417 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10818 | -0.00748 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3592 | 0.0811 | – | – | – |
| 2 | – | – | 0.1308 | 0.0308 | – | 6787072 | – |
| 3 | – | – | 0.1006 | 0.0286 | – | 249856 | – |
| 4 | – | – | 0.3765 | 0.0604 | – | – | – |
| 5 | – | – | 0.3253 | 0.0507 | – | – | – |
| 6 | – | – | 0.0639 | 0.0251 | – | 5505024 | – |
| 7 | – | – | 0.0884 | 0.0677 | – | 81920 | – |
| 8 | – | – | 0.0610 | 0.0238 | – | 1482752 | – |
| 9 | – | – | 0.1012 | 0.0307 | – | 1011712 | – |
| 10 | – | – | 0.0959 | 0.0300 | – | 151552 | – |
| 11 | – | – | 0.0705 | 0.0293 | – | 1282048 | – |
| 12 | – | – | 0.0656 | 0.0238 | – | 163840 | – |
| 13 | – | – | 0.0600 | 0.0245 | – | 466944 | – |
| 14 | – | – | 0.0716 | 0.0311 | – | 225280 | – |
| 15 | – | – | 0.1028 | 0.0327 | – | 184320 | – |
| 16 | – | – | 0.0621 | 0.0272 | – | 1392640 | – |
| 17 | – | – | 0.0777 | 0.0263 | – | 90112 | – |
| 18 | – | – | 0.0634 | 0.0276 | – | 6385664 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
