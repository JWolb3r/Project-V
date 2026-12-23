# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45204 | 0.73324 |
| 2 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45204 | 0.73324 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45204 | 0.73324 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45204 | 0.73324 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45204 | 0.73324 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38439 | 0.72739 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.41141 | 0.73557 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45204 | 0.73324 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45204 | 0.73324 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42164 | 0.74105 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.41887 | 0.74923 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45204 | 0.73324 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45204 | 0.73324 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47277 | 0.75062 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47277 | 0.75062 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47277 | 0.75062 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47277 | 0.75062 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35605 | 0.71100 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37508 | 0.72666 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47277 | 0.75062 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47277 | 0.75062 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46712 | 0.75282 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.40757 | 0.75754 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47277 | 0.75062 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47277 | 0.75062 |
| 5 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 6 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 7 | unsw-nb15-multiclass | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34153 | 0.68167 |
| 8 | unsw-nb15-multiclass | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.32715 | 0.65982 |
| 9 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38596 | 0.72312 |
| 9 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.40268 | 0.71045 |
| 9 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.40268 | 0.71045 |
| 9 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38596 | 0.72312 |
| 9 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33880 | 0.70109 |
| 9 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36995 | 0.71896 |
| 9 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38596 | 0.72312 |
| 9 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38596 | 0.72312 |
| 9 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38311 | 0.72685 |
| 9 | unsw-nb15-multiclass | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37994 | 0.73612 |
| 9 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38596 | 0.72312 |
| 9 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38596 | 0.72312 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | +0.06748 | +0.01498 |
| 3 | backward_elimination | 6 | paired | +0.06748 | +0.01498 |
| 3 | best_party | 6 | paired | +0.06748 | +0.01498 |
| 3 | cost_aware | 6 | paired | +0.06748 | +0.01498 |
| 3 | diversity_selection | 6 | paired | +0.06748 | +0.01498 |
| 3 | dynamic_selection | 6 | paired | -0.00016 | +0.00913 |
| 3 | equal_weights | 6 | paired | +0.02686 | +0.01731 |
| 3 | exhaustive_selection | 6 | paired | +0.06748 | +0.01498 |
| 3 | forward_selection | 6 | paired | +0.06748 | +0.01498 |
| 3 | learned_weights | 6 | paired | +0.03709 | +0.02278 |
| 3 | stacking | 6 | paired | +0.03432 | +0.03096 |
| 3 | threshold | 6 | paired | +0.06748 | +0.01498 |
| 3 | top_k | 6 | paired | +0.06748 | +0.01498 |
| 4 | backward_elimination | 5 | paired | +0.08609 | +0.03179 |
| 4 | best_party | 5 | paired | +0.08609 | +0.03179 |
| 4 | cost_aware | 5 | paired | +0.08609 | +0.03179 |
| 4 | diversity_selection | 5 | paired | +0.08609 | +0.03179 |
| 4 | dynamic_selection | 5 | paired | -0.03062 | -0.00783 |
| 4 | equal_weights | 5 | paired | -0.01160 | +0.00782 |
| 4 | exhaustive_selection | 5 | paired | +0.08609 | +0.03179 |
| 4 | forward_selection | 5 | paired | +0.08609 | +0.03179 |
| 4 | learned_weights | 5 | paired | +0.08045 | +0.03399 |
| 4 | stacking | 5 | paired | +0.02090 | +0.03871 |
| 4 | threshold | 5 | paired | +0.08609 | +0.03179 |
| 4 | top_k | 5 | paired | +0.08609 | +0.03179 |
| 7 | – | 5 | paired | -0.04514 | -0.03717 |
| 8 | – | 2 | paired | -0.06414 | -0.05898 |
| 9 | backward_elimination | 2 | paired | -0.00533 | +0.00432 |
| 9 | best_party | 2 | paired | +0.01139 | -0.00835 |
| 9 | cost_aware | 2 | paired | +0.01139 | -0.00835 |
| 9 | diversity_selection | 2 | paired | -0.00533 | +0.00432 |
| 9 | dynamic_selection | 2 | paired | -0.05249 | -0.01771 |
| 9 | equal_weights | 2 | paired | -0.02135 | +0.00016 |
| 9 | exhaustive_selection | 2 | paired | -0.00533 | +0.00432 |
| 9 | forward_selection | 2 | paired | -0.00533 | +0.00432 |
| 9 | learned_weights | 2 | paired | -0.00818 | +0.00805 |
| 9 | stacking | 2 | paired | -0.01136 | +0.01732 |
| 9 | threshold | 2 | paired | -0.00533 | +0.00432 |
| 9 | top_k | 2 | paired | -0.00533 | +0.00432 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.04942 | +0.01703 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.05499 | +0.01281 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01462 | +0.02900 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.05499 | +0.01281 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.04942 | +0.01703 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.04942 | +0.01703 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00203 | +0.00843 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.04942 | +0.01703 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03645 | +0.02161 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01393 | -0.02706 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02776 | -0.00547 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.04942 | +0.01703 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.04942 | +0.01703 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1469 | 19.4655 | – | 3018752 | – |
| 2 | – | – | 0.6723 | 209.1375 | – | – | – |
| 3 | – | – | 1.7913 | – | backward_elimination 15.1419, best_party 13.5399, cost_aware 14.3557, diversity_selection 14.0147, dynamic_selection 233.9390, equal_weights 230.4764, exhaustive_selection 17.6446, forward_selection 10.0306, learned_weights 176.7068, stacking 190.9066, threshold 15.1640, top_k 15.7047 | 25169920 | – |
| 4 | – | – | 1.6323 | – | backward_elimination 56.3131, best_party 52.7562, cost_aware 55.4198, diversity_selection 56.3335, dynamic_selection 263.7117, equal_weights 255.8032, exhaustive_selection 56.0005, forward_selection 56.1246, learned_weights 259.3927, stacking 259.4842, threshold 54.6264, top_k 53.2628 | 25759744 | – |
| 5 | – | – | 0.6820 | 213.6678 | – | – | – |
| 6 | – | – | 0.6859 | 213.2619 | – | – | – |
| 7 | – | – | 0.3324 | 167.0023 | – | 4014080 | – |
| 8 | – | – | 0.1338 | 56.0883 | – | 3444736 | – |
| 9 | – | – | 1.6855 | – | backward_elimination 179.5241, best_party 13.3767, cost_aware 12.6818, diversity_selection 181.2144, dynamic_selection 229.9420, equal_weights 228.6488, exhaustive_selection 167.7099, forward_selection 126.9464, learned_weights 166.2770, stacking 219.5015, threshold 166.8837, top_k 157.9697 | 25198592 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
