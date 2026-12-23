# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84312 | 0.90883 |
| 2 | forest-cover-type | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84312 | 0.90883 |
| 2 | forest-cover-type | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84312 | 0.90883 |
| 2 | forest-cover-type | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84312 | 0.90883 |
| 2 | forest-cover-type | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.80705 | 0.89017 |
| 2 | forest-cover-type | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.55933 | 0.68516 |
| 2 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84312 | 0.90883 |
| 2 | forest-cover-type | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84312 | 0.90883 |
| 2 | forest-cover-type | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84312 | 0.90883 |
| 2 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84574 | 0.90936 |
| 2 | forest-cover-type | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84312 | 0.90883 |
| 2 | forest-cover-type | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84312 | 0.90883 |
| 3 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 4 | forest-cover-type | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72616 | 0.80538 |
| 4 | forest-cover-type | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72616 | 0.80538 |
| 4 | forest-cover-type | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72616 | 0.80538 |
| 4 | forest-cover-type | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72616 | 0.80538 |
| 4 | forest-cover-type | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70652 | 0.80353 |
| 4 | forest-cover-type | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59877 | 0.76048 |
| 4 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72616 | 0.80538 |
| 4 | forest-cover-type | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72616 | 0.80538 |
| 4 | forest-cover-type | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.73106 | 0.80630 |
| 4 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.74344 | 0.81667 |
| 4 | forest-cover-type | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72616 | 0.80538 |
| 4 | forest-cover-type | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72616 | 0.80538 |
| 5 | forest-cover-type | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85459 | 0.91493 |
| 6 | forest-cover-type | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72616 | 0.80538 |
| 7 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 8 | forest-cover-type | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85459 | 0.91493 |
| 8 | forest-cover-type | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85459 | 0.91493 |
| 8 | forest-cover-type | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85459 | 0.91493 |
| 8 | forest-cover-type | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85459 | 0.91493 |
| 8 | forest-cover-type | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83449 | 0.90384 |
| 8 | forest-cover-type | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69501 | 0.83995 |
| 8 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85459 | 0.91493 |
| 8 | forest-cover-type | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85459 | 0.91493 |
| 8 | forest-cover-type | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85565 | 0.91507 |
| 8 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86034 | 0.91650 |
| 8 | forest-cover-type | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85459 | 0.91493 |
| 8 | forest-cover-type | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85459 | 0.91493 |
| 9 | forest-cover-type | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84312 | 0.90883 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.02320 | -0.01188 |
| 2 | best_party | 7 | paired | -0.02320 | -0.01188 |
| 2 | cost_aware | 7 | paired | -0.02320 | -0.01188 |
| 2 | diversity_selection | 7 | paired | -0.02320 | -0.01188 |
| 2 | dynamic_selection | 7 | paired | -0.05927 | -0.03055 |
| 2 | equal_weights | 7 | paired | -0.30699 | -0.23555 |
| 2 | exhaustive_selection | 7 | paired | -0.02320 | -0.01188 |
| 2 | forward_selection | 7 | paired | -0.02320 | -0.01188 |
| 2 | learned_weights | 7 | paired | -0.02320 | -0.01188 |
| 2 | stacking | 7 | paired | -0.02058 | -0.01136 |
| 2 | threshold | 7 | paired | -0.02320 | -0.01188 |
| 2 | top_k | 7 | paired | -0.02320 | -0.01188 |
| 4 | backward_elimination | 3 | paired | -0.13841 | -0.11483 |
| 4 | best_party | 3 | paired | -0.13841 | -0.11483 |
| 4 | cost_aware | 3 | paired | -0.13841 | -0.11483 |
| 4 | diversity_selection | 3 | paired | -0.13841 | -0.11483 |
| 4 | dynamic_selection | 3 | paired | -0.15805 | -0.11668 |
| 4 | equal_weights | 3 | paired | -0.26580 | -0.15974 |
| 4 | exhaustive_selection | 3 | paired | -0.13841 | -0.11483 |
| 4 | forward_selection | 3 | paired | -0.13841 | -0.11483 |
| 4 | learned_weights | 3 | paired | -0.13351 | -0.11391 |
| 4 | stacking | 3 | paired | -0.12113 | -0.10355 |
| 4 | threshold | 3 | paired | -0.13841 | -0.11483 |
| 4 | top_k | 3 | paired | -0.13841 | -0.11483 |
| 5 | – | 1 | paired | -0.01004 | -0.00714 |
| 6 | – | 3 | paired | -0.13841 | -0.11483 |
| 8 | backward_elimination | 1 | paired | -0.01004 | -0.00714 |
| 8 | best_party | 1 | paired | -0.01004 | -0.00714 |
| 8 | cost_aware | 1 | paired | -0.01004 | -0.00714 |
| 8 | diversity_selection | 1 | paired | -0.01004 | -0.00714 |
| 8 | dynamic_selection | 1 | paired | -0.03014 | -0.01824 |
| 8 | equal_weights | 1 | paired | -0.16962 | -0.08212 |
| 8 | exhaustive_selection | 1 | paired | -0.01004 | -0.00714 |
| 8 | forward_selection | 1 | paired | -0.01004 | -0.00714 |
| 8 | learned_weights | 1 | paired | -0.00898 | -0.00700 |
| 8 | stacking | 1 | paired | -0.00429 | -0.00558 |
| 8 | threshold | 1 | paired | -0.01004 | -0.00714 |
| 8 | top_k | 1 | paired | -0.01004 | -0.00714 |
| 9 | – | 7 | paired | -0.02320 | -0.01188 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05722 | -0.04462 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05722 | -0.04462 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04867 | -0.04016 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05722 | -0.04462 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05722 | -0.04462 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05722 | -0.04462 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05722 | -0.04462 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.24747 | -0.15914 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05722 | -0.04462 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05722 | -0.04462 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05523 | -0.04427 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08249 | -0.05516 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05722 | -0.04462 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.6141 | 227.6899 | – | – | – |
| 2 | – | – | 2.7521 | – | backward_elimination 183.4502, best_party 181.6937, cost_aware 178.8154, diversity_selection 184.4065, dynamic_selection 575.8401, equal_weights 607.4254, exhaustive_selection 175.2543, forward_selection 193.2111, learned_weights 586.7769, stacking 590.8278, threshold 173.8437, top_k 177.9459 | 19111936 | – |
| 3 | – | – | 1.5693 | 218.5175 | – | – | – |
| 4 | – | – | 2.5729 | – | backward_elimination 176.0857, best_party 191.9346, cost_aware 183.3778, diversity_selection 175.5393, dynamic_selection 563.2377, equal_weights 544.0867, exhaustive_selection 196.0870, forward_selection 180.6431, learned_weights 559.2099, stacking 559.2976, threshold 195.1885, top_k 183.2560 | 20512768 | – |
| 5 | – | – | 0.3074 | 154.8336 | – | 15544320 | – |
| 6 | – | – | 0.2968 | 140.0105 | – | 16674816 | – |
| 7 | – | – | 2.9613 | 295.5532 | – | – | – |
| 8 | – | – | 2.7698 | – | backward_elimination 166.7218, best_party 185.7647, cost_aware 177.0559, diversity_selection 187.1926, dynamic_selection 538.5021, equal_weights 568.5623, exhaustive_selection 196.1508, forward_selection 181.7643, learned_weights 533.5773, stacking 536.0562, threshold 175.7663, top_k 187.4139 | 18866176 | – |
| 9 | – | – | 0.3880 | 148.0861 | – | 15777792 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
