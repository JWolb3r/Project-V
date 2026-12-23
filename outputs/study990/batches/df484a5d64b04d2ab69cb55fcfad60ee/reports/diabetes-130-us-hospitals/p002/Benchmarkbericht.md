# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 123 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37071 | 0.57741 |
| 2 | diabetes-130-us-hospitals | logistic | 456 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35744 | 0.57451 |
| 3 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 4 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 5 | diabetes-130-us-hospitals | logistic | 42 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36469 | 0.57311 |
| 6 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34814 | 0.56004 |
| 7 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.36710 | 0.56367 |
| 8 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.35540 | 0.56281 |
| 9 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.02902 | -0.00651 |
| 2 | – | 9 | paired | -0.04143 | -0.01108 |
| 5 | – | 4 | paired | -0.03490 | -0.01228 |
| 6 | – | 4 | paired | -0.05145 | -0.02535 |
| 7 | – | 9 | paired | -0.03177 | -0.02192 |
| 8 | – | 3 | paired | -0.04433 | -0.02112 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04252 | -0.02280 |
| logistic | party_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03512 | -0.00996 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 21.5827 | 0.5679 | – | 13860864 | – |
| 2 | – | – | 25.2313 | 0.3333 | – | 12902400 | – |
| 3 | – | – | 105.4144 | 0.8978 | – | – | – |
| 4 | – | – | 134.3872 | 0.6654 | – | – | – |
| 5 | – | – | 26.4874 | 0.4166 | – | 14032896 | – |
| 6 | – | – | 46.7626 | 0.6223 | – | 100253696 | – |
| 7 | – | – | 37.0094 | 0.4020 | – | 95862784 | – |
| 8 | – | – | 50.4532 | 0.6279 | – | 93700096 | – |
| 9 | – | – | 120.8459 | 0.6922 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
