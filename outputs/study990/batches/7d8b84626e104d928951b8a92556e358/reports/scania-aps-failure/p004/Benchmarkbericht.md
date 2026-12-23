# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86585 | 0.98900 |
| 2 | scania-aps-failure | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86794 | 0.98919 |
| 3 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 4 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.79244 | 0.98487 |
| 5 | scania-aps-failure | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.76887 | 0.98419 |
| 6 | scania-aps-failure | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.78805 | 0.98494 |
| 7 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 8 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 9 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85655 | 0.98838 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.01269 | -0.00075 |
| 2 | – | 7 | paired | -0.01685 | -0.00106 |
| 4 | – | 7 | paired | -0.09235 | -0.00538 |
| 5 | – | 8 | paired | -0.10967 | -0.00556 |
| 6 | – | 3 | paired | -0.08910 | -0.00481 |
| 9 | – | 3 | paired | -0.02060 | -0.00138 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07187 | -0.00381 |
| logistic | party_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04188 | -0.00250 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.4800 | 0.1282 | – | 5537792 | – |
| 2 | – | – | 1.7332 | 0.1454 | – | 24797184 | – |
| 3 | – | – | 5.6656 | 0.2903 | – | – | – |
| 4 | – | – | 1.2376 | 0.1218 | – | 5218304 | – |
| 5 | – | – | 1.7835 | 0.2081 | – | 23638016 | – |
| 6 | – | – | 0.7654 | 0.1259 | – | 24555520 | – |
| 7 | – | – | 4.0716 | 0.2800 | – | – | – |
| 8 | – | – | 3.7564 | 0.3672 | – | – | – |
| 9 | – | – | 1.6479 | 0.1791 | – | 4997120 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
