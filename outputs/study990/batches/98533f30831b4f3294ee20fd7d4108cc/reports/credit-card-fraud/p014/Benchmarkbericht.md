# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 2 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.80813 | 0.99919 |
| 3 | credit-card-fraud | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.80231 | 0.99917 |
| 4 | credit-card-fraud | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.76645 | 0.99914 |
| 5 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69562 | 0.99896 |
| 6 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58874 | 0.99854 |
| 7 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58874 | 0.99854 |
| 8 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71028 | 0.99903 |
| 9 | credit-card-fraud | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.80813 | 0.99919 |
| 10 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 11 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |
| 12 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62615 | 0.99886 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 10 | paired | -0.01227 | +0.00002 |
| 3 | – | 11 | paired | -0.01809 | +0.00000 |
| 4 | – | 10 | paired | -0.05395 | -0.00004 |
| 5 | – | 1 | paired | -0.12479 | -0.00021 |
| 6 | – | 10 | paired | -0.23166 | -0.00063 |
| 7 | – | 1 | paired | -0.23166 | -0.00063 |
| 8 | – | 11 | paired | -0.11012 | -0.00014 |
| 9 | – | 1 | paired | -0.01227 | +0.00002 |
| 12 | – | 11 | paired | -0.19425 | -0.00032 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21919 | -0.00053 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08239 | -0.00011 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02811 | -0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9345 | 0.2061 | – | – | – |
| 2 | – | – | 0.5149 | 0.2545 | – | 7651328 | – |
| 3 | – | – | 0.4978 | 0.2427 | – | 11988992 | – |
| 4 | – | – | 0.5522 | 0.2437 | – | 8613888 | – |
| 5 | – | – | 0.4543 | 0.2339 | – | 8548352 | – |
| 6 | – | – | 0.6183 | 0.2107 | – | 6905856 | – |
| 7 | – | – | 0.7929 | 0.1987 | – | 10739712 | – |
| 8 | – | – | 0.4712 | 0.2321 | – | 9723904 | – |
| 9 | – | – | 0.6367 | 0.2561 | – | 11517952 | – |
| 10 | – | – | 1.1557 | 0.2525 | – | – | – |
| 11 | – | – | 1.1221 | 0.2123 | – | – | – |
| 12 | – | – | 0.3869 | 0.1944 | – | 8896512 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
