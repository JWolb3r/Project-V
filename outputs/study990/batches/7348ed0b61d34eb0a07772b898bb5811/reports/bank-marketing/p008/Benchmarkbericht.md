# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53322 | 0.88157 |
| 2 | bank-marketing | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60988 | 0.89163 |
| 3 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 4 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59909 | 0.89218 |
| 5 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 6 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 7 | bank-marketing | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53634 | 0.88378 |
| 8 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60383 | 0.89196 |
| 9 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54039 | 0.88444 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.07308 | -0.00929 |
| 2 | – | 5 | paired | +0.01968 | +0.00276 |
| 4 | – | 3 | paired | -0.00721 | +0.00133 |
| 7 | – | 6 | paired | -0.06835 | -0.00708 |
| 8 | – | 6 | paired | -0.00086 | +0.00111 |
| 9 | – | 5 | paired | -0.04981 | -0.00442 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01929 | -0.00066 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04058 | -0.00453 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1303 | 0.0322 | – | 5246976 | – |
| 2 | – | – | 0.1021 | 0.0327 | – | 5931008 | – |
| 3 | – | – | 0.3431 | 0.0834 | – | – | – |
| 4 | – | – | 0.0792 | 0.0384 | – | 61440 | – |
| 5 | – | – | 0.3462 | 0.0755 | – | – | – |
| 6 | – | – | 0.3489 | 0.0604 | – | – | – |
| 7 | – | – | 0.1289 | 0.0324 | – | 5419008 | – |
| 8 | – | – | 0.1158 | 0.0312 | – | 794624 | – |
| 9 | – | – | 0.1049 | 0.0306 | – | 643072 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
