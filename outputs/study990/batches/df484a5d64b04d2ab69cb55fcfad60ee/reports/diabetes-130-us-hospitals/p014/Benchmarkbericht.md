# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.25835 | 0.54165 |
| 2 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36492 | 0.55945 |
| 3 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37930 | 0.56656 |
| 4 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 5 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.24561 | 0.54003 |
| 6 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 7 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.34050 | 0.56809 |
| 8 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.24674 | 0.54227 |
| 9 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33970 | 0.56767 |
| 10 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.32663 | 0.56648 |
| 11 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36783 | 0.56087 |
| 12 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 12 | paired | -0.14052 | -0.04394 |
| 2 | – | 6 | paired | -0.03467 | -0.02593 |
| 3 | – | 4 | paired | -0.02043 | -0.01737 |
| 5 | – | 6 | paired | -0.15398 | -0.04536 |
| 7 | – | 4 | paired | -0.05922 | -0.01584 |
| 8 | – | 4 | paired | -0.15299 | -0.04166 |
| 9 | – | 6 | paired | -0.05989 | -0.01771 |
| 10 | – | 12 | paired | -0.07224 | -0.01911 |
| 11 | – | 12 | paired | -0.03104 | -0.02473 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09504 | -0.02616 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08141 | -0.02864 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06520 | -0.02908 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.1555 | 0.1342 | – | 14901248 | – |
| 2 | – | – | 49.6653 | 0.6700 | – | 12349440 | – |
| 3 | – | – | 41.1381 | 0.5021 | – | 15839232 | – |
| 4 | – | – | 105.1494 | 0.6043 | – | – | – |
| 5 | – | – | 4.8766 | 0.1997 | – | 100151296 | – |
| 6 | – | – | 130.2660 | 0.6692 | – | – | – |
| 7 | – | – | 0.5764 | 0.2100 | – | 94134272 | – |
| 8 | – | – | 3.2029 | 0.2278 | – | 12316672 | – |
| 9 | – | – | 0.7325 | 0.3230 | – | 11563008 | – |
| 10 | – | – | 0.4141 | 0.1691 | – | 13905920 | – |
| 11 | – | – | 39.3096 | 0.4935 | – | 96329728 | – |
| 12 | – | – | 106.1769 | 0.8059 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
