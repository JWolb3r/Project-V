# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 2 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60763 | 0.89152 |
| 3 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 4 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 5 | bank-marketing | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59795 | 0.89218 |
| 6 | bank-marketing | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54377 | 0.88599 |
| 7 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61498 | 0.89196 |
| 8 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60533 | 0.89185 |
| 9 | bank-marketing | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60218 | 0.89196 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | +0.01742 | +0.00265 |
| 5 | – | 4 | paired | -0.00673 | +0.00133 |
| 6 | – | 3 | paired | -0.04643 | -0.00288 |
| 7 | – | 1 | paired | +0.00868 | +0.00111 |
| 8 | – | 4 | paired | +0.00064 | +0.00100 |
| 9 | – | 1 | paired | -0.00412 | +0.00111 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00892 | +0.00159 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01910 | -0.00015 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2809 | 0.0518 | – | – | – |
| 2 | – | – | 0.1654 | 0.0603 | – | 1048576 | – |
| 3 | – | – | 0.3676 | 0.0645 | – | – | – |
| 4 | – | – | 0.3640 | 0.0730 | – | – | – |
| 5 | – | – | 0.0914 | 0.0571 | – | 6582272 | – |
| 6 | – | – | 0.1517 | 0.0860 | – | 6160384 | – |
| 7 | – | – | 0.2169 | 0.0598 | – | 1097728 | – |
| 8 | – | – | 0.1136 | 0.0545 | – | 733184 | – |
| 9 | – | – | 0.1887 | 0.1133 | – | 6524928 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
