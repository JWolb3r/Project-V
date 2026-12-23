# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 2 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87119 | 0.87995 |
| 2 | unsw-nb15-binary | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86419 | 0.87466 |
| 2 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86419 | 0.87466 |
| 2 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87119 | 0.87995 |
| 2 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88771 | 0.89726 |
| 2 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87119 | 0.87995 |
| 2 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87119 | 0.87995 |
| 2 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87119 | 0.87995 |
| 2 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87790 | 0.88731 |
| 2 | unsw-nb15-binary | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88771 | 0.89726 |
| 2 | unsw-nb15-binary | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87119 | 0.87995 |
| 2 | unsw-nb15-binary | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87119 | 0.87995 |
| 3 | unsw-nb15-binary | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85584 | 0.86514 |
| 4 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 5 | unsw-nb15-binary | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86419 | 0.87466 |
| 6 | unsw-nb15-binary | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87341 | 0.88366 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87015 | 0.87867 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85584 | 0.86514 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85584 | 0.86514 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87015 | 0.87867 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89236 | 0.90162 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87015 | 0.87867 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87015 | 0.87867 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87015 | 0.87867 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88168 | 0.89053 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89236 | 0.90162 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87015 | 0.87867 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87015 | 0.87867 |
| 8 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83790 | 0.84616 |
| 8 | unsw-nb15-binary | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81416 | 0.82228 |
| 8 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81416 | 0.82228 |
| 8 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83790 | 0.84616 |
| 8 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88602 | 0.89543 |
| 8 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83790 | 0.84616 |
| 8 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83790 | 0.84616 |
| 8 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83790 | 0.84616 |
| 8 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82852 | 0.83702 |
| 8 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84813 | 0.85733 |
| 8 | unsw-nb15-binary | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83790 | 0.84616 |
| 8 | unsw-nb15-binary | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83790 | 0.84616 |
| 9 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00610 | +0.00574 |
| 2 | best_party | 1 | paired | -0.00091 | +0.00044 |
| 2 | cost_aware | 1 | paired | -0.00091 | +0.00044 |
| 2 | diversity_selection | 1 | paired | +0.00610 | +0.00574 |
| 2 | dynamic_selection | 1 | paired | +0.02261 | +0.02305 |
| 2 | equal_weights | 1 | paired | +0.00610 | +0.00574 |
| 2 | exhaustive_selection | 1 | paired | +0.00610 | +0.00574 |
| 2 | forward_selection | 1 | paired | +0.00610 | +0.00574 |
| 2 | learned_weights | 1 | paired | +0.01280 | +0.01310 |
| 2 | stacking | 1 | paired | +0.02261 | +0.02305 |
| 2 | threshold | 1 | paired | +0.00610 | +0.00574 |
| 2 | top_k | 1 | paired | +0.00610 | +0.00574 |
| 3 | – | 4 | paired | -0.00982 | -0.00963 |
| 5 | – | 1 | paired | -0.00091 | +0.00044 |
| 6 | – | 9 | paired | +0.00752 | +0.00867 |
| 7 | backward_elimination | 4 | paired | +0.00450 | +0.00390 |
| 7 | best_party | 4 | paired | -0.00982 | -0.00963 |
| 7 | cost_aware | 4 | paired | -0.00982 | -0.00963 |
| 7 | diversity_selection | 4 | paired | +0.00450 | +0.00390 |
| 7 | dynamic_selection | 4 | paired | +0.02670 | +0.02684 |
| 7 | equal_weights | 4 | paired | +0.00450 | +0.00390 |
| 7 | exhaustive_selection | 4 | paired | +0.00450 | +0.00390 |
| 7 | forward_selection | 4 | paired | +0.00450 | +0.00390 |
| 7 | learned_weights | 4 | paired | +0.01602 | +0.01575 |
| 7 | stacking | 4 | paired | +0.02670 | +0.02684 |
| 7 | threshold | 4 | paired | +0.00450 | +0.00390 |
| 7 | top_k | 4 | paired | +0.00450 | +0.00390 |
| 8 | backward_elimination | 9 | paired | -0.02799 | -0.02883 |
| 8 | best_party | 9 | paired | -0.05174 | -0.05271 |
| 8 | cost_aware | 9 | paired | -0.05174 | -0.05271 |
| 8 | diversity_selection | 9 | paired | -0.02799 | -0.02883 |
| 8 | dynamic_selection | 9 | paired | +0.02013 | +0.02045 |
| 8 | equal_weights | 9 | paired | -0.02799 | -0.02883 |
| 8 | exhaustive_selection | 9 | paired | -0.02799 | -0.02883 |
| 8 | forward_selection | 9 | paired | -0.02799 | -0.02883 |
| 8 | learned_weights | 9 | paired | -0.03737 | -0.03797 |
| 8 | stacking | 9 | paired | -0.01776 | -0.01766 |
| 8 | threshold | 9 | paired | -0.02799 | -0.02883 |
| 8 | top_k | 9 | paired | -0.02799 | -0.02883 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01052 | +0.01075 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02082 | -0.02063 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00580 | -0.00640 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00580 | -0.00640 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02315 | +0.02345 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00107 | -0.00017 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00580 | -0.00640 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00580 | -0.00640 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02082 | -0.02063 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00285 | -0.00304 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00580 | -0.00640 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00580 | -0.00640 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00580 | -0.00640 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6161 | 204.4583 | – | – | – |
| 2 | – | – | 1.2295 | – | backward_elimination 250.5471, best_party 60.0609, cost_aware 64.7182, diversity_selection 245.6357, dynamic_selection 241.7876, equal_weights 241.1970, exhaustive_selection 249.9156, forward_selection 249.2899, learned_weights 247.7322, stacking 246.7105, threshold 249.1679, top_k 231.1502 | 23859200 | – |
| 3 | – | – | 0.0951 | 62.1808 | – | 3399680 | – |
| 4 | – | – | 0.5485 | 210.8460 | – | – | – |
| 5 | – | – | 0.1497 | 57.4869 | – | 2576384 | – |
| 6 | – | – | 0.2901 | 178.9586 | – | 3764224 | – |
| 7 | – | – | 1.1985 | – | backward_elimination 254.5897, best_party 57.9489, cost_aware 61.3968, diversity_selection 248.2277, dynamic_selection 249.3896, equal_weights 256.6343, exhaustive_selection 257.0995, forward_selection 247.4490, learned_weights 245.2319, stacking 245.3325, threshold 249.2945, top_k 238.2275 | 26611712 | – |
| 8 | – | – | 1.1153 | – | backward_elimination 248.7269, best_party 66.3829, cost_aware 62.7790, diversity_selection 245.2184, dynamic_selection 248.9667, equal_weights 235.9219, exhaustive_selection 247.2622, forward_selection 252.8127, learned_weights 244.1595, stacking 251.1511, threshold 254.5182, top_k 252.7583 | 24887296 | – |
| 9 | – | – | 0.5987 | 205.9397 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
