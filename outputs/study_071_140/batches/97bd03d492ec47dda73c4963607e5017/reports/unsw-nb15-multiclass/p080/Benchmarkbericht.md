# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40975 | 0.75155 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40975 | 0.75155 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40975 | 0.75155 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40975 | 0.75155 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31867 | 0.68536 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33606 | 0.70113 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40975 | 0.75155 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40975 | 0.75155 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40975 | 0.75155 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.43265 | 0.76310 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35227 | 0.71944 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40975 | 0.75155 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40975 | 0.75155 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.38949 | 0.74696 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.39032 | 0.74560 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37335 | 0.73936 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.38949 | 0.74696 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.38949 | 0.74696 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.38949 | 0.74696 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34496 | 0.71436 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32154 | 0.69193 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33665 | 0.70319 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.38949 | 0.74696 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.38949 | 0.74696 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.38949 | 0.74696 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.39776 | 0.75337 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34496 | 0.71436 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.38949 | 0.74696 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37543 | 0.74472 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38605 | 0.74375 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34899 | 0.71493 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31210 | 0.67491 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31210 | 0.67491 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34899 | 0.71493 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31645 | 0.68552 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33599 | 0.70124 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34899 | 0.71493 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34899 | 0.71493 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36579 | 0.73751 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.38134 | 0.75928 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34899 | 0.71493 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34899 | 0.71493 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.01943 | +0.00595 |
| 1 | best_party | 4 | paired | +0.01943 | +0.00595 |
| 1 | cost_aware | 4 | paired | +0.01943 | +0.00595 |
| 1 | diversity_selection | 4 | paired | +0.01943 | +0.00595 |
| 1 | dynamic_selection | 4 | paired | -0.07166 | -0.06024 |
| 1 | equal_weights | 4 | paired | -0.05426 | -0.04447 |
| 1 | exhaustive_selection | 4 | paired | +0.01943 | +0.00595 |
| 1 | forward_selection | 4 | paired | +0.01943 | +0.00595 |
| 1 | learned_weights | 4 | paired | +0.01943 | +0.00595 |
| 1 | stacking | 4 | paired | +0.04233 | +0.01750 |
| 1 | threshold | 4 | paired | -0.03805 | -0.02616 |
| 1 | top_k | 4 | paired | +0.01943 | +0.00595 |
| 2 | – | 4 | paired | +0.01943 | +0.00595 |
| 3 | – | 7 | paired | +0.01406 | +0.00224 |
| 5 | – | 8 | paired | -0.01270 | -0.00439 |
| 6 | backward_elimination | 7 | paired | +0.01406 | +0.00224 |
| 6 | best_party | 7 | paired | +0.01406 | +0.00224 |
| 6 | cost_aware | 7 | paired | +0.01406 | +0.00224 |
| 6 | diversity_selection | 7 | paired | -0.03047 | -0.03036 |
| 6 | dynamic_selection | 7 | paired | -0.05389 | -0.05279 |
| 6 | equal_weights | 7 | paired | -0.03878 | -0.04153 |
| 6 | exhaustive_selection | 7 | paired | +0.01406 | +0.00224 |
| 6 | forward_selection | 7 | paired | +0.01406 | +0.00224 |
| 6 | learned_weights | 7 | paired | +0.01406 | +0.00224 |
| 6 | stacking | 7 | paired | +0.02233 | +0.00865 |
| 6 | threshold | 7 | paired | -0.03047 | -0.03036 |
| 6 | top_k | 7 | paired | +0.01406 | +0.00224 |
| 9 | backward_elimination | 8 | paired | -0.03707 | -0.02881 |
| 9 | best_party | 8 | paired | -0.07395 | -0.06884 |
| 9 | cost_aware | 8 | paired | -0.07395 | -0.06884 |
| 9 | diversity_selection | 8 | paired | -0.03707 | -0.02881 |
| 9 | dynamic_selection | 8 | paired | -0.06960 | -0.05823 |
| 9 | equal_weights | 8 | paired | -0.05006 | -0.04251 |
| 9 | exhaustive_selection | 8 | paired | -0.03707 | -0.02881 |
| 9 | forward_selection | 8 | paired | -0.03707 | -0.02881 |
| 9 | learned_weights | 8 | paired | -0.02026 | -0.00623 |
| 9 | stacking | 8 | paired | -0.00471 | +0.01554 |
| 9 | threshold | 8 | paired | -0.03707 | -0.02881 |
| 9 | top_k | 8 | paired | -0.03707 | -0.02881 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00693 | +0.00127 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00119 | -0.00688 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01998 | +0.01389 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00119 | -0.00688 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01349 | -0.02022 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00119 | -0.00688 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04770 | -0.04284 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06505 | -0.05709 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01349 | -0.02022 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03520 | -0.02844 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00441 | +0.00065 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00119 | -0.00688 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01604 | -0.01774 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 12.6685 | – | backward_elimination 1.0984, best_party 0.9317, cost_aware 0.9367, diversity_selection 0.9039, dynamic_selection 3.1042, equal_weights 3.0160, exhaustive_selection 0.9570, forward_selection 0.9366, learned_weights 2.9343, stacking 3.0007, threshold 2.0958, top_k 0.9365 | – | – |
| 2 | – | – | 0.0339 | 1.0142 | – | – | – |
| 3 | – | – | 0.0390 | 1.1020 | – | – | – |
| 4 | – | – | 5.5017 | 1.1541 | – | – | – |
| 5 | – | – | 0.0482 | 1.0401 | – | – | – |
| 6 | – | – | 13.3420 | – | backward_elimination 0.9755, best_party 0.9176, cost_aware 0.9179, diversity_selection 2.0068, dynamic_selection 3.1780, equal_weights 3.0483, exhaustive_selection 0.9285, forward_selection 0.9285, learned_weights 3.0119, stacking 3.1115, threshold 2.1035, top_k 0.9420 | – | – |
| 7 | – | – | 5.5473 | 1.1122 | – | – | – |
| 8 | – | – | 5.2798 | 1.1091 | – | – | – |
| 9 | – | – | 12.5650 | – | backward_elimination 2.0937, best_party 1.0122, cost_aware 1.0953, diversity_selection 1.9843, dynamic_selection 3.0107, equal_weights 3.0058, exhaustive_selection 1.9796, forward_selection 1.9943, learned_weights 2.9754, stacking 3.0348, threshold 1.9635, top_k 1.9349 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
