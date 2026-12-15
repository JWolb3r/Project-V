# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34205 | 0.56786 |
| 2 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 3 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37265 | 0.56451 |
| 4 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 5 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.38041 | 0.56730 |
| 6 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34221 | 0.56828 |
| 7 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33933 | 0.56851 |
| 8 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37313 | 0.56498 |
| 9 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.05682 | -0.01773 |
| 3 | – | 9 | paired | -0.02622 | -0.02108 |
| 5 | – | 2 | paired | -0.01932 | -0.01663 |
| 6 | – | 2 | paired | -0.05752 | -0.01565 |
| 7 | – | 4 | paired | -0.06026 | -0.01688 |
| 8 | – | 4 | paired | -0.02645 | -0.02041 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03526 | -0.01820 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04693 | -0.01793 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.5231 | 0.2188 | – | 93204480 | – |
| 2 | – | – | 100.1996 | 0.6608 | – | – | – |
| 3 | – | – | 45.0503 | 0.6706 | – | 13316096 | – |
| 4 | – | – | 132.5941 | 0.5328 | – | – | – |
| 5 | – | – | 46.1314 | 0.6118 | – | 10506240 | – |
| 6 | – | – | 2.0146 | 0.2209 | – | 95129600 | – |
| 7 | – | – | 3.9372 | 0.1775 | – | 12816384 | – |
| 8 | – | – | 63.0665 | 0.9540 | – | 99938304 | – |
| 9 | – | – | 120.5831 | 0.6499 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
