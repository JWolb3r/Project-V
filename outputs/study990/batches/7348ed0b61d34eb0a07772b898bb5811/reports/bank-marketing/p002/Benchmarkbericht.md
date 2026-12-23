# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60829 | 0.89207 |
| 2 | bank-marketing | logistic | 123 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52892 | 0.87958 |
| 3 | bank-marketing | logistic | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59260 | 0.89152 |
| 4 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 5 | bank-marketing | logistic | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61332 | 0.89229 |
| 6 | bank-marketing | logistic | 456 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.56165 | 0.88510 |
| 7 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 8 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 9 | bank-marketing | logistic | 42 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54290 | 0.88411 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.01809 | +0.00321 |
| 2 | – | 4 | paired | -0.07738 | -0.01128 |
| 3 | – | 8 | paired | -0.01208 | +0.00066 |
| 5 | – | 4 | paired | +0.00702 | +0.00144 |
| 6 | – | 7 | paired | -0.02856 | -0.00376 |
| 9 | – | 8 | paired | -0.06179 | -0.00675 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05591 | -0.00726 |
| logistic | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00434 | +0.00177 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0943 | 0.0379 | – | 5914624 | – |
| 2 | – | – | 0.1091 | 0.0339 | – | 512000 | – |
| 3 | – | – | 0.1020 | 0.0309 | – | 6569984 | – |
| 4 | – | – | 0.3498 | 0.0661 | – | – | – |
| 5 | – | – | 0.1254 | 0.0315 | – | 6103040 | – |
| 6 | – | – | 0.0846 | 0.0307 | – | 131072 | – |
| 7 | – | – | 0.3682 | 0.0606 | – | – | – |
| 8 | – | – | 0.2553 | 0.0515 | – | – | – |
| 9 | – | – | 0.0941 | 0.0324 | – | 909312 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
