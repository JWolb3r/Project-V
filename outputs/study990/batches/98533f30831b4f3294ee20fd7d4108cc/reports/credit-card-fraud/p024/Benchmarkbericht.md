# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 2 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79894 | 0.99917 |
| 3 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49955 | 0.99821 |
| 4 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51126 | 0.99853 |
| 5 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.65528 | 0.99891 |
| 6 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68254 | 0.99896 |
| 7 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71625 | 0.99903 |
| 8 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49962 | 0.99847 |
| 9 | credit-card-fraud | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70809 | 0.99902 |
| 10 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62763 | 0.99888 |
| 11 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.65528 | 0.99891 |
| 12 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77845 | 0.99905 |
| 13 | credit-card-fraud | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.80231 | 0.99917 |
| 14 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 15 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49955 | 0.99821 |
| 16 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.63608 | 0.99888 |
| 17 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |
| 18 | credit-card-fraud | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99867 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.02147 | +0.00000 |
| 3 | – | 14 | paired | -0.32085 | -0.00097 |
| 4 | – | 17 | paired | -0.30915 | -0.00065 |
| 5 | – | 14 | paired | -0.16512 | -0.00026 |
| 6 | – | 14 | paired | -0.13787 | -0.00021 |
| 7 | – | 17 | paired | -0.10415 | -0.00014 |
| 8 | – | 1 | paired | -0.32079 | -0.00070 |
| 9 | – | 1 | paired | -0.11232 | -0.00016 |
| 10 | – | 14 | paired | -0.19278 | -0.00030 |
| 11 | – | 17 | paired | -0.16512 | -0.00026 |
| 12 | – | 17 | paired | -0.04195 | -0.00012 |
| 13 | – | 14 | paired | -0.01809 | +0.00000 |
| 15 | – | 1 | paired | -0.32085 | -0.00097 |
| 16 | – | 1 | paired | -0.18432 | -0.00030 |
| 18 | – | 17 | paired | -0.32074 | -0.00051 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17152 | -0.00028 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.22786 | -0.00060 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08783 | -0.00012 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15038 | -0.00022 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.27426 | -0.00064 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0619 | 0.2700 | – | – | – |
| 2 | – | – | 0.4639 | 0.2145 | – | 7090176 | – |
| 3 | – | – | 0.4754 | 0.2531 | – | 10162176 | – |
| 4 | – | – | 0.4479 | 0.2028 | – | 10997760 | – |
| 5 | – | – | 0.4457 | 0.2100 | – | 6766592 | – |
| 6 | – | – | 0.4533 | 0.1833 | – | 7794688 | – |
| 7 | – | – | 0.4466 | 0.2830 | – | 6356992 | – |
| 8 | – | – | 0.4161 | 0.2438 | – | 9900032 | – |
| 9 | – | – | 0.4091 | 0.2194 | – | 11395072 | – |
| 10 | – | – | 0.4655 | 0.2405 | – | 10174464 | – |
| 11 | – | – | 0.3421 | 0.2371 | – | 9240576 | – |
| 12 | – | – | 0.4149 | 0.2123 | – | 6283264 | – |
| 13 | – | – | 0.3685 | 0.1773 | – | 10575872 | – |
| 14 | – | – | 1.0487 | 0.1768 | – | – | – |
| 15 | – | – | 0.5495 | 0.2469 | – | 8691712 | – |
| 16 | – | – | 0.4175 | 0.2334 | – | 9015296 | – |
| 17 | – | – | 1.0781 | 0.2633 | – | – | – |
| 18 | – | – | 0.4300 | 0.2208 | – | 8654848 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
