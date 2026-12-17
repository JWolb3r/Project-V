# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81425 | 0.98638 |
| 2 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 3 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66898 | 0.97988 |
| 4 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84869 | 0.98794 |
| 5 | scania-aps-failure | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81414 | 0.98587 |
| 6 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83313 | 0.98694 |
| 7 | scania-aps-failure | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83114 | 0.98719 |
| 8 | scania-aps-failure | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72742 | 0.98181 |
| 9 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83149 | 0.98669 |
| 10 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70855 | 0.98119 |
| 11 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 12 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 11 | paired | -0.07054 | -0.00387 |
| 3 | – | 2 | paired | -0.20817 | -0.00987 |
| 4 | – | 2 | paired | -0.02846 | -0.00181 |
| 5 | – | 2 | paired | -0.06301 | -0.00388 |
| 6 | – | 12 | paired | -0.04541 | -0.00281 |
| 7 | – | 12 | paired | -0.04740 | -0.00256 |
| 8 | – | 11 | paired | -0.15737 | -0.00844 |
| 9 | – | 11 | paired | -0.05330 | -0.00356 |
| 10 | – | 12 | paired | -0.16999 | -0.00856 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04814 | -0.00283 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14382 | -0.00733 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08926 | -0.00496 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8959 | 0.2688 | – | 4419584 | – |
| 2 | – | – | 5.3687 | 0.2551 | – | – | – |
| 3 | – | – | 0.5502 | 0.1955 | – | 4382720 | – |
| 4 | – | – | 1.7455 | 0.1168 | – | 4050944 | – |
| 5 | – | – | 0.6605 | 0.1413 | – | 25284608 | – |
| 6 | – | – | 1.2949 | 0.1706 | – | 5697536 | – |
| 7 | – | – | 1.0028 | 0.1902 | – | 22691840 | – |
| 8 | – | – | 0.8251 | 0.1816 | – | 23404544 | – |
| 9 | – | – | 1.2328 | 0.1662 | – | 4853760 | – |
| 10 | – | – | 0.7298 | 0.2324 | – | 5709824 | – |
| 11 | – | – | 4.5509 | 0.2401 | – | – | – |
| 12 | – | – | 4.8639 | 0.2906 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
