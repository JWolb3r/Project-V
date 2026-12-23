# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 2 | credit-card-fraud | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.64553 | 0.99881 |
| 3 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.80687 | 0.99914 |
| 4 | credit-card-fraud | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.79342 | 0.99909 |
| 5 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.81560 | 0.99926 |
| 6 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.79578 | 0.99910 |
| 7 | credit-card-fraud | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60856 | 0.99861 |
| 8 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 9 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.17487 | -0.00037 |
| 3 | – | 9 | paired | -0.01353 | -0.00004 |
| 4 | – | 8 | paired | -0.02698 | -0.00009 |
| 5 | – | 8 | paired | -0.00480 | +0.00009 |
| 6 | – | 1 | paired | -0.02463 | -0.00007 |
| 7 | – | 1 | paired | -0.21184 | -0.00056 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13790 | -0.00034 |
| logistic | party_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01432 | -0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3784 | 0.4082 | – | – | – |
| 2 | – | – | 0.7313 | 0.2921 | – | 10895360 | – |
| 3 | – | – | 0.4981 | 0.2746 | – | 8581120 | – |
| 4 | – | – | 0.4587 | 0.2286 | – | 10674176 | – |
| 5 | – | – | 0.4723 | 0.2407 | – | 10715136 | – |
| 6 | – | – | 0.5931 | 0.2641 | – | 8155136 | – |
| 7 | – | – | 0.9790 | 0.2721 | – | 9666560 | – |
| 8 | – | – | 1.2734 | 0.2979 | – | – | – |
| 9 | – | – | 1.2751 | 0.3598 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
