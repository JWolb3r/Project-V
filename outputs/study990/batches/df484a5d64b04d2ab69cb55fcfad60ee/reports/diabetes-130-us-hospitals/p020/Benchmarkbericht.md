# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36678 | 0.56614 |
| 2 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 3 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.38372 | 0.57569 |
| 4 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.29634 | 0.55279 |
| 5 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34058 | 0.56733 |
| 6 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 7 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26371 | 0.54062 |
| 8 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35824 | 0.55671 |
| 9 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.30832 | 0.54978 |
| 10 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34601 | 0.57057 |
| 11 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |
| 12 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.27282 | 0.54316 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 11 | paired | -0.03209 | -0.01946 |
| 3 | – | 2 | paired | -0.01600 | -0.00824 |
| 4 | – | 2 | paired | -0.10339 | -0.03114 |
| 5 | – | 6 | paired | -0.05901 | -0.01806 |
| 7 | – | 11 | paired | -0.13516 | -0.04498 |
| 8 | – | 6 | paired | -0.04134 | -0.02867 |
| 9 | – | 2 | paired | -0.09141 | -0.03415 |
| 10 | – | 11 | paired | -0.05286 | -0.01503 |
| 12 | – | 6 | paired | -0.12676 | -0.04223 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.12177 | -0.03945 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02981 | -0.01879 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06776 | -0.02241 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 42.1885 | 0.3230 | – | 95084544 | – |
| 2 | – | – | 98.0573 | 0.7367 | – | – | – |
| 3 | – | – | 34.0760 | 0.5439 | – | 94081024 | – |
| 4 | – | – | 3.1885 | 0.1635 | – | 12165120 | – |
| 5 | – | – | 3.2722 | 0.2394 | – | 12734464 | – |
| 6 | – | – | 101.7007 | 0.8066 | – | – | – |
| 7 | – | – | 4.2324 | 0.1773 | – | 12218368 | – |
| 8 | – | – | 39.8075 | 0.5460 | – | 97947648 | – |
| 9 | – | – | 6.0279 | 0.2091 | – | 11841536 | – |
| 10 | – | – | 4.7763 | 0.1929 | – | 14184448 | – |
| 11 | – | – | 106.0484 | 0.8148 | – | – | – |
| 12 | – | – | 4.6754 | 0.1692 | – | 13152256 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
