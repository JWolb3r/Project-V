# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47274 | 0.88322 |
| 1 | bank-marketing | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48409 | 0.88433 |
| 1 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49580 | 0.88499 |
| 1 | bank-marketing | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60241 | 0.89030 |
| 1 | bank-marketing | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51510 | 0.88676 |
| 1 | bank-marketing | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 2 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 3 | bank-marketing | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 3 | bank-marketing | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 3 | bank-marketing | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 3 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 3 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 3 | bank-marketing | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47463 | 0.88334 |
| 3 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 3 | bank-marketing | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 3 | bank-marketing | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51193 | 0.88687 |
| 3 | bank-marketing | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61000 | 0.89085 |
| 3 | bank-marketing | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 3 | bank-marketing | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 4 | bank-marketing | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47281 | 0.88345 |
| 4 | bank-marketing | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47555 | 0.88334 |
| 4 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51620 | 0.88721 |
| 4 | bank-marketing | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60969 | 0.88931 |
| 4 | bank-marketing | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 5 | bank-marketing | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47448 | 0.88289 |
| 6 | bank-marketing | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 8 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 9 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00957 | +0.00122 |
| 1 | best_party | 9 | paired | -0.00957 | +0.00122 |
| 1 | cost_aware | 9 | paired | -0.00957 | +0.00122 |
| 1 | diversity_selection | 9 | paired | -0.00957 | +0.00122 |
| 1 | dynamic_selection | 9 | paired | -0.15001 | -0.00774 |
| 1 | equal_weights | 9 | paired | -0.13866 | -0.00663 |
| 1 | exhaustive_selection | 9 | paired | -0.00957 | +0.00122 |
| 1 | forward_selection | 9 | paired | -0.00957 | +0.00122 |
| 1 | learned_weights | 9 | paired | -0.12695 | -0.00597 |
| 1 | stacking | 9 | paired | -0.02034 | -0.00066 |
| 1 | threshold | 9 | paired | -0.10765 | -0.00420 |
| 1 | top_k | 9 | paired | -0.00957 | +0.00122 |
| 3 | backward_elimination | 8 | paired | -0.00153 | +0.00044 |
| 3 | best_party | 8 | paired | -0.00153 | +0.00044 |
| 3 | cost_aware | 8 | paired | -0.00153 | +0.00044 |
| 3 | diversity_selection | 8 | paired | -0.00153 | +0.00044 |
| 3 | dynamic_selection | 8 | paired | -0.14444 | -0.00807 |
| 3 | equal_weights | 8 | paired | -0.13875 | -0.00774 |
| 3 | exhaustive_selection | 8 | paired | -0.00153 | +0.00044 |
| 3 | forward_selection | 8 | paired | -0.00153 | +0.00044 |
| 3 | learned_weights | 8 | paired | -0.10144 | -0.00420 |
| 3 | stacking | 8 | paired | -0.00338 | -0.00022 |
| 3 | threshold | 8 | paired | -0.00153 | +0.00044 |
| 3 | top_k | 8 | paired | -0.00153 | +0.00044 |
| 4 | backward_elimination | 2 | paired | -0.01312 | +0.00044 |
| 4 | best_party | 2 | paired | -0.01312 | +0.00044 |
| 4 | cost_aware | 2 | paired | -0.01312 | +0.00044 |
| 4 | diversity_selection | 2 | paired | -0.01312 | +0.00044 |
| 4 | dynamic_selection | 2 | paired | -0.14468 | -0.00807 |
| 4 | equal_weights | 2 | paired | -0.14194 | -0.00818 |
| 4 | exhaustive_selection | 2 | paired | -0.01312 | +0.00044 |
| 4 | forward_selection | 2 | paired | -0.01312 | +0.00044 |
| 4 | learned_weights | 2 | paired | -0.10130 | -0.00431 |
| 4 | stacking | 2 | paired | -0.00780 | -0.00221 |
| 4 | threshold | 2 | paired | -0.01312 | +0.00044 |
| 4 | top_k | 2 | paired | -0.01312 | +0.00044 |
| 5 | – | 9 | paired | -0.14827 | -0.00807 |
| 6 | – | 8 | paired | -0.00153 | +0.00044 |
| 7 | – | 2 | paired | -0.01312 | +0.00044 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04076 | -0.00111 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05431 | -0.00240 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.13978 | -0.00752 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01051 | -0.00103 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.14638 | -0.00796 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.10990 | -0.00483 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2976 | – | backward_elimination 0.0105, best_party 0.0096, cost_aware 0.0085, diversity_selection 0.0090, dynamic_selection 0.0277, equal_weights 0.0256, exhaustive_selection 0.0083, forward_selection 0.0086, learned_weights 0.0253, stacking 0.0257, threshold 0.0159, top_k 0.0089 | – | – |
| 2 | – | – | 0.2334 | 0.0238 | – | – | – |
| 3 | – | – | 0.3005 | – | backward_elimination 0.0083, best_party 0.0078, cost_aware 0.0079, diversity_selection 0.0080, dynamic_selection 0.0277, equal_weights 0.0255, exhaustive_selection 0.0080, forward_selection 0.0090, learned_weights 0.0259, stacking 0.0262, threshold 0.0080, top_k 0.0077 | – | – |
| 4 | – | – | 0.3280 | – | backward_elimination 0.0083, best_party 0.0084, cost_aware 0.0079, diversity_selection 0.0081, dynamic_selection 0.0265, equal_weights 0.0256, exhaustive_selection 0.0081, forward_selection 0.0078, learned_weights 0.0249, stacking 0.0244, threshold 0.0077, top_k 0.0080 | – | – |
| 5 | – | – | 0.0032 | 0.0154 | – | – | – |
| 6 | – | – | 0.0031 | 0.0132 | – | – | – |
| 7 | – | – | 0.0030 | 0.0128 | – | – | – |
| 8 | – | – | 0.2180 | 0.0220 | – | – | – |
| 9 | – | – | 0.2238 | 0.0220 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
