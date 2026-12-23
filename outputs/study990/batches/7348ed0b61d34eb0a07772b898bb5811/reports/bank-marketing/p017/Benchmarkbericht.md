# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49065 | 0.88322 |
| 2 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50697 | 0.88544 |
| 3 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.51609 | 0.88223 |
| 4 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 5 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60088 | 0.89085 |
| 6 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 7 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 8 | bank-marketing | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59982 | 0.89185 |
| 9 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49918 | 0.88334 |
| 10 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60749 | 0.89185 |
| 11 | bank-marketing | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50604 | 0.88245 |
| 12 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50969 | 0.88322 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.09956 | -0.00564 |
| 2 | – | 6 | paired | -0.08324 | -0.00343 |
| 3 | – | 7 | paired | -0.08860 | -0.00863 |
| 5 | – | 6 | paired | +0.01067 | +0.00199 |
| 8 | – | 7 | paired | -0.00487 | +0.00100 |
| 9 | – | 7 | paired | -0.10551 | -0.00752 |
| 10 | – | 4 | paired | +0.00119 | +0.00100 |
| 11 | – | 4 | paired | -0.10025 | -0.00840 |
| 12 | – | 4 | paired | -0.09660 | -0.00763 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05688 | -0.00369 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.06823 | -0.00435 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.06381 | -0.00439 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1403 | 0.0590 | – | 5472256 | – |
| 2 | – | – | 0.1222 | 0.1013 | – | 1814528 | – |
| 3 | – | – | 0.0879 | 0.0366 | – | 1056768 | – |
| 4 | – | – | 0.3452 | 0.0619 | – | – | – |
| 5 | – | – | 0.1346 | 0.0770 | – | 1175552 | – |
| 6 | – | – | 0.2753 | 0.1128 | – | – | – |
| 7 | – | – | 0.3095 | 0.0554 | – | – | – |
| 8 | – | – | 0.1205 | 0.0505 | – | 5693440 | – |
| 9 | – | – | 0.1019 | 0.0369 | – | 1167360 | – |
| 10 | – | – | 0.1507 | 0.0452 | – | 1961984 | – |
| 11 | – | – | 0.1694 | 0.0483 | – | 6230016 | – |
| 12 | – | – | 0.1759 | 0.0758 | – | 581632 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
