# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50640 | 0.88588 |
| 1 | bank-marketing | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51852 | 0.88709 |
| 1 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51671 | 0.88676 |
| 1 | bank-marketing | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.62073 | 0.89052 |
| 1 | bank-marketing | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51852 | 0.88709 |
| 1 | bank-marketing | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 2 | bank-marketing | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60424 | 0.89185 |
| 2 | bank-marketing | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60424 | 0.89185 |
| 2 | bank-marketing | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60424 | 0.89185 |
| 2 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60424 | 0.89185 |
| 2 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51693 | 0.88709 |
| 2 | bank-marketing | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53029 | 0.88831 |
| 2 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60424 | 0.89185 |
| 2 | bank-marketing | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60424 | 0.89185 |
| 2 | bank-marketing | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53114 | 0.88842 |
| 2 | bank-marketing | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61920 | 0.89008 |
| 2 | bank-marketing | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53029 | 0.88831 |
| 2 | bank-marketing | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60424 | 0.89185 |
| 3 | bank-marketing | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55787 | 0.88378 |
| 4 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50996 | 0.88632 |
| 6 | bank-marketing | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.52457 | 0.88787 |
| 6 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53215 | 0.88875 |
| 6 | bank-marketing | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.62442 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.52457 | 0.88787 |
| 6 | bank-marketing | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.56064 | 0.88068 |
| 8 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 9 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00957 | +0.00122 |
| 1 | best_party | 9 | paired | -0.00957 | +0.00122 |
| 1 | cost_aware | 9 | paired | -0.00957 | +0.00122 |
| 1 | diversity_selection | 9 | paired | -0.00957 | +0.00122 |
| 1 | dynamic_selection | 9 | paired | -0.11635 | -0.00509 |
| 1 | equal_weights | 9 | paired | -0.10423 | -0.00387 |
| 1 | exhaustive_selection | 9 | paired | -0.00957 | +0.00122 |
| 1 | forward_selection | 9 | paired | -0.00957 | +0.00122 |
| 1 | learned_weights | 9 | paired | -0.10604 | -0.00420 |
| 1 | stacking | 9 | paired | -0.00202 | -0.00044 |
| 1 | threshold | 9 | paired | -0.10423 | -0.00387 |
| 1 | top_k | 9 | paired | -0.00957 | +0.00122 |
| 2 | backward_elimination | 4 | paired | -0.01325 | +0.00033 |
| 2 | best_party | 4 | paired | -0.01325 | +0.00033 |
| 2 | cost_aware | 4 | paired | -0.01325 | +0.00033 |
| 2 | diversity_selection | 4 | paired | -0.01325 | +0.00033 |
| 2 | dynamic_selection | 4 | paired | -0.10057 | -0.00442 |
| 2 | equal_weights | 4 | paired | -0.08720 | -0.00321 |
| 2 | exhaustive_selection | 4 | paired | -0.01325 | +0.00033 |
| 2 | forward_selection | 4 | paired | -0.01325 | +0.00033 |
| 2 | learned_weights | 4 | paired | -0.08636 | -0.00310 |
| 2 | stacking | 4 | paired | +0.00171 | -0.00144 |
| 2 | threshold | 4 | paired | -0.08720 | -0.00321 |
| 2 | top_k | 4 | paired | -0.01325 | +0.00033 |
| 3 | – | 4 | paired | -0.05963 | -0.00774 |
| 5 | – | 8 | paired | -0.00153 | +0.00044 |
| 6 | backward_elimination | 8 | paired | -0.00153 | +0.00044 |
| 6 | best_party | 8 | paired | -0.00153 | +0.00044 |
| 6 | cost_aware | 8 | paired | -0.00153 | +0.00044 |
| 6 | diversity_selection | 8 | paired | -0.00153 | +0.00044 |
| 6 | dynamic_selection | 8 | paired | -0.10342 | -0.00476 |
| 6 | equal_weights | 8 | paired | -0.08881 | -0.00321 |
| 6 | exhaustive_selection | 8 | paired | -0.00153 | +0.00044 |
| 6 | forward_selection | 8 | paired | -0.00153 | +0.00044 |
| 6 | learned_weights | 8 | paired | -0.08123 | -0.00232 |
| 6 | stacking | 8 | paired | +0.01104 | +0.00044 |
| 6 | threshold | 8 | paired | -0.08881 | -0.00321 |
| 6 | top_k | 8 | paired | -0.00153 | +0.00044 |
| 7 | – | 9 | paired | -0.06211 | -0.01028 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00812 | +0.00066 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00812 | +0.00066 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.09341 | -0.00343 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00812 | +0.00066 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00812 | +0.00066 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.09121 | -0.00321 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00812 | +0.00066 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00812 | +0.00066 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00812 | +0.00066 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.10678 | -0.00476 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00358 | -0.00048 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.09341 | -0.00343 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04109 | -0.00586 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2196 | – | backward_elimination 0.0143, best_party 0.0131, cost_aware 0.0124, diversity_selection 0.0120, dynamic_selection 0.0225, equal_weights 0.0219, exhaustive_selection 0.0122, forward_selection 0.0112, learned_weights 0.0207, stacking 0.0215, threshold 0.0213, top_k 0.0119 | – | – |
| 2 | – | – | 0.2269 | – | backward_elimination 0.0116, best_party 0.0103, cost_aware 0.0100, diversity_selection 0.0106, dynamic_selection 0.0217, equal_weights 0.0206, exhaustive_selection 0.0099, forward_selection 0.0104, learned_weights 0.0198, stacking 0.0200, threshold 0.0200, top_k 0.0100 | – | – |
| 3 | – | – | 0.0031 | 0.0163 | – | – | – |
| 4 | – | – | 0.2203 | 0.0233 | – | – | – |
| 5 | – | – | 0.0033 | 0.0163 | – | – | – |
| 6 | – | – | 0.2311 | – | backward_elimination 0.0127, best_party 0.0116, cost_aware 0.0115, diversity_selection 0.0127, dynamic_selection 0.0249, equal_weights 0.0209, exhaustive_selection 0.0131, forward_selection 0.0136, learned_weights 0.0226, stacking 0.0215, threshold 0.0227, top_k 0.0131 | – | – |
| 7 | – | – | 0.0032 | 0.0148 | – | – | – |
| 8 | – | – | 0.2144 | 0.0491 | – | – | – |
| 9 | – | – | 0.2169 | 0.0207 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
