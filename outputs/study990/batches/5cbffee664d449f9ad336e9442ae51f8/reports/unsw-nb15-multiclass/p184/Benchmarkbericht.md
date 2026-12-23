# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37363 | 0.71963 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.38708 | 0.71153 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.38708 | 0.71153 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37363 | 0.71963 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34863 | 0.71548 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37363 | 0.71963 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37363 | 0.71963 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37363 | 0.71963 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37289 | 0.72163 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.38287 | 0.73668 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37363 | 0.71963 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37363 | 0.71963 |
| 2 | unsw-nb15-multiclass | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.38708 | 0.71153 |
| 3 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.45396 | 0.74820 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.45396 | 0.74820 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.45396 | 0.74820 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.45396 | 0.74820 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.39477 | 0.72942 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.40198 | 0.73536 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.45396 | 0.74820 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.45396 | 0.74820 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.43974 | 0.74871 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.40367 | 0.74832 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.45396 | 0.74820 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.45396 | 0.74820 |
| 5 | unsw-nb15-multiclass | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.43704 | 0.74568 |
| 6 | unsw-nb15-multiclass | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33377 | 0.69243 |
| 7 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 8 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.43704 | 0.74568 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.43704 | 0.74568 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.43704 | 0.74568 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.43704 | 0.74568 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37615 | 0.73185 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.38800 | 0.73770 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.43704 | 0.74568 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.43704 | 0.74568 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41371 | 0.74670 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.39621 | 0.75061 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.43704 | 0.74568 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.43704 | 0.74568 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.01766 | +0.00083 |
| 1 | best_party | 3 | paired | -0.00421 | -0.00727 |
| 1 | cost_aware | 3 | paired | -0.00421 | -0.00727 |
| 1 | diversity_selection | 3 | paired | -0.01766 | +0.00083 |
| 1 | dynamic_selection | 3 | paired | -0.04266 | -0.00332 |
| 1 | equal_weights | 3 | paired | -0.01766 | +0.00083 |
| 1 | exhaustive_selection | 3 | paired | -0.01766 | +0.00083 |
| 1 | forward_selection | 3 | paired | -0.01766 | +0.00083 |
| 1 | learned_weights | 3 | paired | -0.01840 | +0.00283 |
| 1 | stacking | 3 | paired | -0.00842 | +0.01788 |
| 1 | threshold | 3 | paired | -0.01766 | +0.00083 |
| 1 | top_k | 3 | paired | -0.01766 | +0.00083 |
| 2 | – | 3 | paired | -0.00421 | -0.00727 |
| 4 | backward_elimination | 8 | paired | +0.06941 | +0.02994 |
| 4 | best_party | 8 | paired | +0.06941 | +0.02994 |
| 4 | cost_aware | 8 | paired | +0.06941 | +0.02994 |
| 4 | diversity_selection | 8 | paired | +0.06941 | +0.02994 |
| 4 | dynamic_selection | 8 | paired | +0.01022 | +0.01116 |
| 4 | equal_weights | 8 | paired | +0.01743 | +0.01709 |
| 4 | exhaustive_selection | 8 | paired | +0.06941 | +0.02994 |
| 4 | forward_selection | 8 | paired | +0.06941 | +0.02994 |
| 4 | learned_weights | 8 | paired | +0.05519 | +0.03045 |
| 4 | stacking | 8 | paired | +0.01912 | +0.03006 |
| 4 | threshold | 8 | paired | +0.06941 | +0.02994 |
| 4 | top_k | 8 | paired | +0.06941 | +0.02994 |
| 5 | – | 7 | paired | +0.05036 | +0.02684 |
| 6 | – | 8 | paired | -0.05078 | -0.02583 |
| 9 | backward_elimination | 7 | paired | +0.05036 | +0.02684 |
| 9 | best_party | 7 | paired | +0.05036 | +0.02684 |
| 9 | cost_aware | 7 | paired | +0.05036 | +0.02684 |
| 9 | diversity_selection | 7 | paired | +0.05036 | +0.02684 |
| 9 | dynamic_selection | 7 | paired | -0.01052 | +0.01301 |
| 9 | equal_weights | 7 | paired | +0.00133 | +0.01887 |
| 9 | exhaustive_selection | 7 | paired | +0.05036 | +0.02684 |
| 9 | forward_selection | 7 | paired | +0.05036 | +0.02684 |
| 9 | learned_weights | 7 | paired | +0.02704 | +0.02787 |
| 9 | stacking | 7 | paired | +0.00954 | +0.03177 |
| 9 | threshold | 7 | paired | +0.05036 | +0.02684 |
| 9 | top_k | 7 | paired | +0.05036 | +0.02684 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02127 | +0.02038 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00674 | +0.02657 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03404 | +0.01921 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03404 | +0.01921 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00154 | -0.00208 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00036 | +0.01226 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03852 | +0.01651 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03852 | +0.01651 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03404 | +0.01921 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03404 | +0.01921 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01432 | +0.00695 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03404 | +0.01921 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03404 | +0.01921 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1323 | – | backward_elimination 255.5846, best_party 61.3350, cost_aware 54.3368, diversity_selection 249.5688, dynamic_selection 235.0249, equal_weights 246.5587, exhaustive_selection 224.3849, forward_selection 241.9581, learned_weights 254.6570, stacking 237.4393, threshold 190.9476, top_k 192.5018 | 25235456 | – |
| 2 | – | – | 0.1070 | 60.5763 | – | 3493888 | – |
| 3 | – | – | 0.6946 | 206.9375 | – | – | – |
| 4 | – | – | 1.1258 | – | backward_elimination 56.4446, best_party 52.7503, cost_aware 55.8736, diversity_selection 55.0015, dynamic_selection 251.3513, equal_weights 256.9375, exhaustive_selection 49.2386, forward_selection 58.4542, learned_weights 240.2714, stacking 232.9257, threshold 60.1694, top_k 51.3833 | 23486464 | – |
| 5 | – | – | 0.0807 | 55.1005 | – | 4038656 | – |
| 6 | – | – | 0.3693 | 196.3516 | – | 3481600 | – |
| 7 | – | – | 0.4658 | 184.2373 | – | – | – |
| 8 | – | – | 0.6341 | 195.1159 | – | – | – |
| 9 | – | – | 1.2065 | – | backward_elimination 59.9977, best_party 55.2072, cost_aware 56.7050, diversity_selection 54.1000, dynamic_selection 248.7108, equal_weights 233.2439, exhaustive_selection 58.1666, forward_selection 63.0018, learned_weights 247.4927, stacking 244.4452, threshold 54.2564, top_k 57.5299 | 25178112 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
