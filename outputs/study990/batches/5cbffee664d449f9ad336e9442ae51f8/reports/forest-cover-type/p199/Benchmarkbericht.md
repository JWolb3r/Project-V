# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 3 | forest-cover-type | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85459 | 0.91493 |
| 3 | forest-cover-type | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85459 | 0.91493 |
| 3 | forest-cover-type | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85459 | 0.91493 |
| 3 | forest-cover-type | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85459 | 0.91493 |
| 3 | forest-cover-type | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83449 | 0.90384 |
| 3 | forest-cover-type | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69501 | 0.83995 |
| 3 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85459 | 0.91493 |
| 3 | forest-cover-type | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85459 | 0.91493 |
| 3 | forest-cover-type | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85565 | 0.91507 |
| 3 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86034 | 0.91650 |
| 3 | forest-cover-type | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85459 | 0.91493 |
| 3 | forest-cover-type | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85459 | 0.91493 |
| 4 | forest-cover-type | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85459 | 0.91493 |
| 5 | forest-cover-type | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84312 | 0.90883 |
| 6 | forest-cover-type | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72616 | 0.80538 |
| 7 | forest-cover-type | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84312 | 0.90883 |
| 7 | forest-cover-type | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84312 | 0.90883 |
| 7 | forest-cover-type | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84312 | 0.90883 |
| 7 | forest-cover-type | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84312 | 0.90883 |
| 7 | forest-cover-type | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.80705 | 0.89017 |
| 7 | forest-cover-type | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.55933 | 0.68516 |
| 7 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84312 | 0.90883 |
| 7 | forest-cover-type | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84312 | 0.90883 |
| 7 | forest-cover-type | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84312 | 0.90883 |
| 7 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84574 | 0.90936 |
| 7 | forest-cover-type | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84312 | 0.90883 |
| 7 | forest-cover-type | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84312 | 0.90883 |
| 8 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 9 | forest-cover-type | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72616 | 0.80538 |
| 9 | forest-cover-type | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72616 | 0.80538 |
| 9 | forest-cover-type | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72616 | 0.80538 |
| 9 | forest-cover-type | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72616 | 0.80538 |
| 9 | forest-cover-type | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70652 | 0.80353 |
| 9 | forest-cover-type | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59877 | 0.76048 |
| 9 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72616 | 0.80538 |
| 9 | forest-cover-type | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72616 | 0.80538 |
| 9 | forest-cover-type | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73106 | 0.80630 |
| 9 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.74344 | 0.81667 |
| 9 | forest-cover-type | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72616 | 0.80538 |
| 9 | forest-cover-type | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72616 | 0.80538 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 1 | paired | -0.01004 | -0.00714 |
| 3 | best_party | 1 | paired | -0.01004 | -0.00714 |
| 3 | cost_aware | 1 | paired | -0.01004 | -0.00714 |
| 3 | diversity_selection | 1 | paired | -0.01004 | -0.00714 |
| 3 | dynamic_selection | 1 | paired | -0.03014 | -0.01824 |
| 3 | equal_weights | 1 | paired | -0.16962 | -0.08212 |
| 3 | exhaustive_selection | 1 | paired | -0.01004 | -0.00714 |
| 3 | forward_selection | 1 | paired | -0.01004 | -0.00714 |
| 3 | learned_weights | 1 | paired | -0.00898 | -0.00700 |
| 3 | stacking | 1 | paired | -0.00429 | -0.00558 |
| 3 | threshold | 1 | paired | -0.01004 | -0.00714 |
| 3 | top_k | 1 | paired | -0.01004 | -0.00714 |
| 4 | – | 1 | paired | -0.01004 | -0.00714 |
| 5 | – | 8 | paired | -0.02320 | -0.01188 |
| 6 | – | 2 | paired | -0.13841 | -0.11483 |
| 7 | backward_elimination | 8 | paired | -0.02320 | -0.01188 |
| 7 | best_party | 8 | paired | -0.02320 | -0.01188 |
| 7 | cost_aware | 8 | paired | -0.02320 | -0.01188 |
| 7 | diversity_selection | 8 | paired | -0.02320 | -0.01188 |
| 7 | dynamic_selection | 8 | paired | -0.05927 | -0.03055 |
| 7 | equal_weights | 8 | paired | -0.30699 | -0.23555 |
| 7 | exhaustive_selection | 8 | paired | -0.02320 | -0.01188 |
| 7 | forward_selection | 8 | paired | -0.02320 | -0.01188 |
| 7 | learned_weights | 8 | paired | -0.02320 | -0.01188 |
| 7 | stacking | 8 | paired | -0.02058 | -0.01136 |
| 7 | threshold | 8 | paired | -0.02320 | -0.01188 |
| 7 | top_k | 8 | paired | -0.02320 | -0.01188 |
| 9 | backward_elimination | 2 | paired | -0.13841 | -0.11483 |
| 9 | best_party | 2 | paired | -0.13841 | -0.11483 |
| 9 | cost_aware | 2 | paired | -0.13841 | -0.11483 |
| 9 | diversity_selection | 2 | paired | -0.13841 | -0.11483 |
| 9 | dynamic_selection | 2 | paired | -0.15805 | -0.11668 |
| 9 | equal_weights | 2 | paired | -0.26580 | -0.15974 |
| 9 | exhaustive_selection | 2 | paired | -0.13841 | -0.11483 |
| 9 | forward_selection | 2 | paired | -0.13841 | -0.11483 |
| 9 | learned_weights | 2 | paired | -0.13351 | -0.11391 |
| 9 | stacking | 2 | paired | -0.12113 | -0.10355 |
| 9 | threshold | 2 | paired | -0.13841 | -0.11483 |
| 9 | top_k | 2 | paired | -0.13841 | -0.11483 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08249 | -0.05516 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05722 | -0.04462 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05722 | -0.04462 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05722 | -0.04462 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05722 | -0.04462 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05722 | -0.04462 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05722 | -0.04462 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.04867 | -0.04016 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05722 | -0.04462 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05722 | -0.04462 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.24747 | -0.15914 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05523 | -0.04427 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05722 | -0.04462 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.6681 | 227.7539 | – | – | – |
| 2 | – | – | 1.5222 | 219.1355 | – | – | – |
| 3 | – | – | 2.8160 | – | backward_elimination 199.5347, best_party 193.3076, cost_aware 189.3975, diversity_selection 186.2108, dynamic_selection 601.3843, equal_weights 570.0952, exhaustive_selection 194.5637, forward_selection 190.8283, learned_weights 586.4827, stacking 570.3839, threshold 189.8016, top_k 201.7244 | 19001344 | – |
| 4 | – | – | 0.2743 | 154.3074 | – | 16334848 | – |
| 5 | – | – | 0.3941 | 149.0142 | – | 12791808 | – |
| 6 | – | – | 0.2890 | 139.9956 | – | 16306176 | – |
| 7 | – | – | 2.7228 | – | backward_elimination 184.5697, best_party 188.4659, cost_aware 192.1827, diversity_selection 194.2264, dynamic_selection 623.0391, equal_weights 607.9050, exhaustive_selection 194.6920, forward_selection 184.8539, learned_weights 601.7112, stacking 613.0532, threshold 177.7600, top_k 196.0025 | 18677760 | – |
| 8 | – | – | 2.8739 | 297.4284 | – | – | – |
| 9 | – | – | 2.4970 | – | backward_elimination 189.5608, best_party 182.0051, cost_aware 197.6458, diversity_selection 187.2640, dynamic_selection 594.0950, equal_weights 578.5924, exhaustive_selection 200.3508, forward_selection 189.9900, learned_weights 590.4928, stacking 579.1913, threshold 183.2822, top_k 194.1002 | 20455424 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
