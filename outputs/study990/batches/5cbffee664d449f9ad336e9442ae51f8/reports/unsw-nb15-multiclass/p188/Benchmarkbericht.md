# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.43114 | 0.73248 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.43114 | 0.73248 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.43114 | 0.73248 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37523 | 0.71291 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34751 | 0.69644 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37523 | 0.71291 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.43114 | 0.73248 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.43114 | 0.73248 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.41509 | 0.72909 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38842 | 0.73805 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.43114 | 0.73248 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.43114 | 0.73248 |
| 2 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35476 | 0.70556 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34056 | 0.68916 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34056 | 0.68916 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35476 | 0.70556 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.32952 | 0.69351 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35476 | 0.70556 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35476 | 0.70556 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35476 | 0.70556 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35078 | 0.70109 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36293 | 0.71827 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34056 | 0.68916 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35476 | 0.70556 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37727 | 0.71466 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36036 | 0.69701 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36036 | 0.69701 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37727 | 0.71466 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34472 | 0.70190 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37727 | 0.71466 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37727 | 0.71466 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37727 | 0.71466 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38429 | 0.71870 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37764 | 0.72800 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37727 | 0.71466 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37727 | 0.71466 |
| 5 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 6 | unsw-nb15-multiclass | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38856 | 0.69891 |
| 7 | unsw-nb15-multiclass | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.43114 | 0.73248 |
| 8 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 9 | unsw-nb15-multiclass | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36690 | 0.70649 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.03985 | +0.01368 |
| 1 | best_party | 2 | paired | +0.03985 | +0.01368 |
| 1 | cost_aware | 2 | paired | +0.03985 | +0.01368 |
| 1 | diversity_selection | 2 | paired | -0.01606 | -0.00589 |
| 1 | dynamic_selection | 2 | paired | -0.04378 | -0.02236 |
| 1 | equal_weights | 2 | paired | -0.01606 | -0.00589 |
| 1 | exhaustive_selection | 2 | paired | +0.03985 | +0.01368 |
| 1 | forward_selection | 2 | paired | +0.03985 | +0.01368 |
| 1 | learned_weights | 2 | paired | +0.02380 | +0.01029 |
| 1 | stacking | 2 | paired | -0.00288 | +0.01925 |
| 1 | threshold | 2 | paired | +0.03985 | +0.01368 |
| 1 | top_k | 2 | paired | +0.03985 | +0.01368 |
| 3 | backward_elimination | 8 | paired | -0.02980 | -0.01270 |
| 3 | best_party | 8 | paired | -0.04399 | -0.02910 |
| 3 | cost_aware | 8 | paired | -0.04399 | -0.02910 |
| 3 | diversity_selection | 8 | paired | -0.02980 | -0.01270 |
| 3 | dynamic_selection | 8 | paired | -0.05503 | -0.02475 |
| 3 | equal_weights | 8 | paired | -0.02980 | -0.01270 |
| 3 | exhaustive_selection | 8 | paired | -0.02980 | -0.01270 |
| 3 | forward_selection | 8 | paired | -0.02980 | -0.01270 |
| 3 | learned_weights | 8 | paired | -0.03378 | -0.01717 |
| 3 | stacking | 8 | paired | -0.02162 | +0.00001 |
| 3 | threshold | 8 | paired | -0.04399 | -0.02910 |
| 3 | top_k | 8 | paired | -0.02980 | -0.01270 |
| 4 | backward_elimination | 5 | paired | -0.00940 | -0.00417 |
| 4 | best_party | 5 | paired | -0.02631 | -0.02182 |
| 4 | cost_aware | 5 | paired | -0.02631 | -0.02182 |
| 4 | diversity_selection | 5 | paired | -0.00940 | -0.00417 |
| 4 | dynamic_selection | 5 | paired | -0.04195 | -0.01694 |
| 4 | equal_weights | 5 | paired | -0.00940 | -0.00417 |
| 4 | exhaustive_selection | 5 | paired | -0.00940 | -0.00417 |
| 4 | forward_selection | 5 | paired | -0.00940 | -0.00417 |
| 4 | learned_weights | 5 | paired | -0.00239 | -0.00014 |
| 4 | stacking | 5 | paired | -0.00903 | +0.00917 |
| 4 | threshold | 5 | paired | -0.00940 | -0.00417 |
| 4 | top_k | 5 | paired | -0.00940 | -0.00417 |
| 6 | – | 5 | paired | +0.00189 | -0.01992 |
| 7 | – | 2 | paired | +0.03985 | +0.01368 |
| 9 | – | 8 | paired | -0.01765 | -0.01178 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00022 | -0.00106 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01117 | +0.00948 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00022 | -0.00106 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00022 | -0.00106 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00412 | -0.00234 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01015 | -0.01241 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01842 | -0.00759 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04692 | -0.02135 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01015 | -0.01241 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00451 | -0.00653 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00022 | -0.00106 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01842 | -0.00759 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00803 | -0.00601 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1981 | – | backward_elimination 170.1817, best_party 173.5526, cost_aware 167.5203, diversity_selection 244.7661, dynamic_selection 198.2497, equal_weights 185.2455, exhaustive_selection 173.8544, forward_selection 169.8903, learned_weights 231.8336, stacking 251.1005, threshold 175.4563, top_k 181.9327 | 24981504 | – |
| 2 | – | – | 0.6120 | 205.5989 | – | – | – |
| 3 | – | – | 1.1476 | – | backward_elimination 251.2679, best_party 56.9044, cost_aware 54.2801, diversity_selection 237.8709, dynamic_selection 238.2836, equal_weights 250.6851, exhaustive_selection 237.7795, forward_selection 243.5191, learned_weights 249.9113, stacking 253.9629, threshold 56.8836, top_k 242.6078 | 24129536 | – |
| 4 | – | – | 1.0967 | – | backward_elimination 238.8094, best_party 68.8452, cost_aware 70.2479, diversity_selection 255.7004, dynamic_selection 243.7162, equal_weights 249.0586, exhaustive_selection 238.3341, forward_selection 244.8780, learned_weights 255.0703, stacking 243.6024, threshold 249.0478, top_k 234.0003 | 26206208 | – |
| 5 | – | – | 0.7308 | 197.2041 | – | – | – |
| 6 | – | – | 0.2949 | 169.9450 | – | 3899392 | – |
| 7 | – | – | 0.2615 | 173.8567 | – | 3440640 | – |
| 8 | – | – | 0.6160 | 201.3964 | – | – | – |
| 9 | – | – | 0.3203 | 181.9086 | – | 4018176 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
