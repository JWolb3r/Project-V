# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52598 | 0.67397 |
| 3 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.39928 | 0.55947 |
| 4 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.39343 | 0.55705 |
| 5 | otto-group | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53343 | 0.67865 |
| 6 | otto-group | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53617 | 0.67744 |
| 7 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.41496 | 0.57482 |
| 8 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36602 | 0.52174 |
| 9 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 10 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35801 | 0.54226 |
| 11 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36715 | 0.53539 |
| 12 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.17388 | -0.09308 |
| 3 | – | 12 | paired | -0.29601 | -0.20507 |
| 4 | – | 9 | paired | -0.30628 | -0.20774 |
| 5 | – | 9 | paired | -0.16628 | -0.08613 |
| 6 | – | 12 | paired | -0.15912 | -0.08710 |
| 7 | – | 1 | paired | -0.28490 | -0.19223 |
| 8 | – | 9 | paired | -0.33369 | -0.24305 |
| 10 | – | 12 | paired | -0.33728 | -0.22229 |
| 11 | – | 1 | paired | -0.33271 | -0.23166 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.32081 | -0.22659 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.30949 | -0.20742 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.16642 | -0.08877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.9986 | 0.2249 | – | – | – |
| 2 | – | – | 3.5507 | 0.1233 | – | 12267520 | – |
| 3 | – | – | 2.2970 | 0.1254 | – | 1216512 | – |
| 4 | – | – | 1.6576 | 0.1041 | – | 3457024 | – |
| 5 | – | – | 2.7628 | 0.0963 | – | 14135296 | – |
| 6 | – | – | 2.4001 | 0.1764 | – | 11935744 | – |
| 7 | – | – | 2.0487 | 0.1635 | – | 2699264 | – |
| 8 | – | – | 2.1108 | 0.1408 | – | 3346432 | – |
| 9 | – | – | 6.1819 | 0.1789 | – | – | – |
| 10 | – | – | 1.5453 | 0.1139 | – | 1396736 | – |
| 11 | – | – | 1.6717 | 0.0724 | – | 3248128 | – |
| 12 | – | – | 6.4788 | 0.2569 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
