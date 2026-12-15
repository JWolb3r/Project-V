# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26591 | 0.54069 |
| 3 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20606 | 0.52693 |
| 4 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20829 | 0.53783 |
| 5 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 6 | forest-cover-type | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20292 | 0.53235 |
| 7 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.24621 | 0.55042 |
| 8 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.23497 | 0.54568 |
| 9 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32729 | 0.66862 |
| 10 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.22265 | 0.52579 |
| 11 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.29899 | 0.56049 |
| 12 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 13 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.17941 | 0.50205 |
| 14 | forest-cover-type | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20616 | 0.52236 |
| 15 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20771 | 0.52031 |
| 16 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26536 | 0.56982 |
| 17 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32965 | 0.67082 |
| 18 | forest-cover-type | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33217 | 0.66941 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 12 | paired | -0.26412 | -0.18568 |
| 3 | – | 5 | paired | -0.32915 | -0.19761 |
| 4 | – | 5 | paired | -0.32692 | -0.18672 |
| 6 | – | 12 | paired | -0.32710 | -0.19401 |
| 7 | – | 5 | paired | -0.28900 | -0.17413 |
| 8 | – | 1 | paired | -0.30166 | -0.17840 |
| 9 | – | 1 | paired | -0.20933 | -0.05546 |
| 10 | – | 1 | paired | -0.31398 | -0.19830 |
| 11 | – | 1 | paired | -0.23764 | -0.16359 |
| 13 | – | 12 | paired | -0.35062 | -0.22431 |
| 14 | – | 1 | paired | -0.33047 | -0.20172 |
| 15 | – | 5 | paired | -0.32751 | -0.20423 |
| 16 | – | 12 | paired | -0.26466 | -0.15655 |
| 17 | – | 12 | paired | -0.20037 | -0.05555 |
| 18 | – | 5 | paired | -0.20304 | -0.05513 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.29776 | -0.18944 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.26779 | -0.14266 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.26772 | -0.13654 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.30506 | -0.19154 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.28687 | -0.15029 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 47.3122 | 1.0040 | – | – | – |
| 2 | – | – | 8.0358 | 0.5443 | – | 12779520 | – |
| 3 | – | – | 7.9836 | 0.7156 | – | 11206656 | – |
| 4 | – | – | 9.8604 | 0.7850 | – | 11206656 | – |
| 5 | – | – | 50.6858 | 0.8876 | – | – | – |
| 6 | – | – | 6.6000 | 0.7771 | – | 18149376 | – |
| 7 | – | – | 9.6303 | 0.5986 | – | 11206656 | – |
| 8 | – | – | 9.8915 | 0.5072 | – | 18956288 | – |
| 9 | – | – | 9.9477 | 0.6964 | – | 14684160 | – |
| 10 | – | – | 12.4257 | 0.7945 | – | 14073856 | – |
| 11 | – | – | 11.5369 | 0.8570 | – | 13635584 | – |
| 12 | – | – | 41.9982 | 0.8418 | – | – | – |
| 13 | – | – | 11.5640 | 0.5895 | – | 11665408 | – |
| 14 | – | – | 7.8533 | 0.7668 | – | 25038848 | – |
| 15 | – | – | 9.1075 | 0.8451 | – | 11206656 | – |
| 16 | – | – | 11.3336 | 0.6485 | – | 11730944 | – |
| 17 | – | – | 7.8080 | 0.7619 | – | 12730368 | – |
| 18 | – | – | 5.7508 | 0.6940 | – | 16097280 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
