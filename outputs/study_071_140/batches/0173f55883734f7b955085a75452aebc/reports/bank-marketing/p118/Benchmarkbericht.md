# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46974 | 0.88256 |
| 2 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 3 | bank-marketing | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 3 | bank-marketing | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 3 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51423 | 0.88665 |
| 3 | bank-marketing | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60444 | 0.89019 |
| 3 | bank-marketing | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51423 | 0.88665 |
| 3 | bank-marketing | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 4 | bank-marketing | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.53609 | 0.88256 |
| 5 | bank-marketing | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52299 | 0.88455 |
| 6 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 7 | bank-marketing | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 7 | bank-marketing | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 7 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51765 | 0.88698 |
| 7 | bank-marketing | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61573 | 0.89174 |
| 7 | bank-marketing | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 8 | bank-marketing | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 8 | bank-marketing | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 8 | bank-marketing | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 8 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 8 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 8 | bank-marketing | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 8 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 8 | bank-marketing | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 8 | bank-marketing | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52379 | 0.88787 |
| 8 | bank-marketing | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60644 | 0.89008 |
| 8 | bank-marketing | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 8 | bank-marketing | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 9 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.15300 | -0.00840 |
| 3 | backward_elimination | 9 | paired | -0.00957 | +0.00122 |
| 3 | best_party | 9 | paired | -0.00957 | +0.00122 |
| 3 | cost_aware | 9 | paired | -0.00957 | +0.00122 |
| 3 | diversity_selection | 9 | paired | -0.00957 | +0.00122 |
| 3 | dynamic_selection | 9 | paired | -0.15382 | -0.00796 |
| 3 | equal_weights | 9 | paired | -0.15382 | -0.00796 |
| 3 | exhaustive_selection | 9 | paired | -0.00957 | +0.00122 |
| 3 | forward_selection | 9 | paired | -0.00957 | +0.00122 |
| 3 | learned_weights | 9 | paired | -0.10852 | -0.00431 |
| 3 | stacking | 9 | paired | -0.01831 | -0.00077 |
| 3 | threshold | 9 | paired | -0.10852 | -0.00431 |
| 3 | top_k | 9 | paired | -0.00957 | +0.00122 |
| 4 | – | 2 | paired | -0.08140 | -0.00896 |
| 5 | – | 6 | paired | -0.09039 | -0.00652 |
| 7 | backward_elimination | 6 | paired | -0.00153 | +0.00044 |
| 7 | best_party | 6 | paired | -0.00153 | +0.00044 |
| 7 | cost_aware | 6 | paired | -0.00153 | +0.00044 |
| 7 | diversity_selection | 6 | paired | -0.00153 | +0.00044 |
| 7 | dynamic_selection | 6 | paired | -0.14444 | -0.00807 |
| 7 | equal_weights | 6 | paired | -0.14444 | -0.00807 |
| 7 | exhaustive_selection | 6 | paired | -0.00153 | +0.00044 |
| 7 | forward_selection | 6 | paired | -0.00153 | +0.00044 |
| 7 | learned_weights | 6 | paired | -0.09573 | -0.00409 |
| 7 | stacking | 6 | paired | +0.00236 | +0.00066 |
| 7 | threshold | 6 | paired | -0.00153 | +0.00044 |
| 7 | top_k | 6 | paired | -0.00153 | +0.00044 |
| 8 | backward_elimination | 2 | paired | -0.01312 | +0.00044 |
| 8 | best_party | 2 | paired | -0.01312 | +0.00044 |
| 8 | cost_aware | 2 | paired | -0.01312 | +0.00044 |
| 8 | diversity_selection | 2 | paired | -0.01312 | +0.00044 |
| 8 | dynamic_selection | 2 | paired | -0.14856 | -0.00851 |
| 8 | equal_weights | 2 | paired | -0.14856 | -0.00851 |
| 8 | exhaustive_selection | 2 | paired | -0.01312 | +0.00044 |
| 8 | forward_selection | 2 | paired | -0.01312 | +0.00044 |
| 8 | learned_weights | 2 | paired | -0.09371 | -0.00365 |
| 8 | stacking | 2 | paired | -0.01105 | -0.00144 |
| 8 | threshold | 2 | paired | -0.01312 | +0.00044 |
| 8 | top_k | 2 | paired | -0.01312 | +0.00044 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.14894 | -0.00818 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.14894 | -0.00818 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10827 | -0.00796 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00900 | -0.00052 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04106 | -0.00114 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.09932 | -0.00402 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0029 | 0.0121 | – | – | – |
| 2 | – | – | 0.2381 | 0.0240 | – | – | – |
| 3 | – | – | 0.4633 | – | backward_elimination 0.0083, best_party 0.0071, cost_aware 0.0077, diversity_selection 0.0075, dynamic_selection 0.0364, equal_weights 0.0329, exhaustive_selection 0.0077, forward_selection 0.0075, learned_weights 0.0334, stacking 0.0338, threshold 0.0153, top_k 0.0079 | – | – |
| 4 | – | – | 0.0030 | 0.0126 | – | – | – |
| 5 | – | – | 0.0034 | 0.0126 | – | – | – |
| 6 | – | – | 0.2221 | 0.0224 | – | – | – |
| 7 | – | – | 0.4740 | – | backward_elimination 0.0088, best_party 0.0086, cost_aware 0.0084, diversity_selection 0.0084, dynamic_selection 0.0344, equal_weights 0.0330, exhaustive_selection 0.0082, forward_selection 0.0083, learned_weights 0.0327, stacking 0.0335, threshold 0.0088, top_k 0.0084 | – | – |
| 8 | – | – | 0.4775 | – | backward_elimination 0.0088, best_party 0.0084, cost_aware 0.0089, diversity_selection 0.0085, dynamic_selection 0.0342, equal_weights 0.0318, exhaustive_selection 0.0080, forward_selection 0.0078, learned_weights 0.0318, stacking 0.0335, threshold 0.0082, top_k 0.0079 | – | – |
| 9 | – | – | 0.2252 | 0.0217 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
