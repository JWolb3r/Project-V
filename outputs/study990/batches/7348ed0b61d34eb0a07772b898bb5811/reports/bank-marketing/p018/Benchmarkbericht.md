# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60451 | 0.89207 |
| 2 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 3 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46872 | 0.88223 |
| 4 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61241 | 0.89240 |
| 5 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 6 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 7 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53511 | 0.88311 |
| 8 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52889 | 0.88245 |
| 9 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50617 | 0.88267 |
| 10 | bank-marketing | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47174 | 0.88300 |
| 11 | bank-marketing | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61171 | 0.89141 |
| 12 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47274 | 0.88322 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.00018 | +0.00122 |
| 3 | – | 6 | paired | -0.13597 | -0.00863 |
| 4 | – | 2 | paired | +0.00611 | +0.00155 |
| 7 | – | 6 | paired | -0.06957 | -0.00774 |
| 8 | – | 2 | paired | -0.07741 | -0.00840 |
| 9 | – | 5 | paired | -0.08403 | -0.00619 |
| 10 | – | 2 | paired | -0.13456 | -0.00785 |
| 11 | – | 5 | paired | +0.02151 | +0.00254 |
| 12 | – | 5 | paired | -0.11746 | -0.00564 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03774 | -0.00136 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06031 | -0.00394 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09914 | -0.00774 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0731 | 0.0322 | – | 5734400 | – |
| 2 | – | – | 0.4123 | 0.0676 | – | – | – |
| 3 | – | – | 0.1098 | 0.0415 | – | 1335296 | – |
| 4 | – | – | 0.0901 | 0.0327 | – | 184320 | – |
| 5 | – | – | 0.2777 | 0.0827 | – | – | – |
| 6 | – | – | 0.3468 | 0.0690 | – | – | – |
| 7 | – | – | 0.1531 | 0.0369 | – | 290816 | – |
| 8 | – | – | 0.2225 | 0.0482 | – | 294912 | – |
| 9 | – | – | 0.1830 | 0.0639 | – | 983040 | – |
| 10 | – | – | 0.1266 | 0.0331 | – | 5894144 | – |
| 11 | – | – | 0.1020 | 0.0464 | – | 6795264 | – |
| 12 | – | – | 0.0753 | 0.0701 | – | 1536000 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
