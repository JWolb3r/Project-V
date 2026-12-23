# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47956 | 0.91922 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47956 | 0.91922 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47956 | 0.91922 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47956 | 0.91922 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47956 | 0.91922 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47956 | 0.91922 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50578 | 0.91835 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47956 | 0.91922 |
| 2 | home-credit-default-risk | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48255 | 0.91922 |
| 3 | home-credit-default-risk | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48038 | 0.91929 |
| 4 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47977 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47977 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47977 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47977 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47977 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47977 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47917 | 0.91929 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50157 | 0.91818 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47977 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47977 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48255 | 0.91922 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48255 | 0.91922 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48255 | 0.91922 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48255 | 0.91922 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47896 | 0.91926 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48255 | 0.91922 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48255 | 0.91922 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47915 | 0.91921 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50911 | 0.91830 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47896 | 0.91926 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48255 | 0.91922 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.01071 | -0.00028 |
| 1 | best_party | 9 | paired | -0.01071 | -0.00028 |
| 1 | cost_aware | 9 | paired | -0.01071 | -0.00028 |
| 1 | diversity_selection | 9 | paired | -0.01071 | -0.00028 |
| 1 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 1 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 1 | exhaustive_selection | 9 | paired | -0.01071 | -0.00028 |
| 1 | forward_selection | 9 | paired | -0.01071 | -0.00028 |
| 1 | learned_weights | 9 | paired | -0.01130 | -0.00023 |
| 1 | stacking | 9 | paired | +0.01552 | -0.00115 |
| 1 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 1 | top_k | 9 | paired | -0.01071 | -0.00028 |
| 2 | – | 4 | paired | -0.00672 | -0.00020 |
| 3 | – | 9 | paired | -0.00989 | -0.00021 |
| 5 | backward_elimination | 7 | paired | -0.00742 | +0.00023 |
| 5 | best_party | 7 | paired | -0.00742 | +0.00023 |
| 5 | cost_aware | 7 | paired | -0.00742 | +0.00023 |
| 5 | diversity_selection | 7 | paired | -0.00742 | +0.00023 |
| 5 | dynamic_selection | 7 | paired | -0.00822 | +0.00023 |
| 5 | equal_weights | 7 | paired | -0.00822 | +0.00023 |
| 5 | exhaustive_selection | 7 | paired | -0.00742 | +0.00023 |
| 5 | forward_selection | 7 | paired | -0.00742 | +0.00023 |
| 5 | learned_weights | 7 | paired | -0.00801 | +0.00024 |
| 5 | stacking | 7 | paired | +0.01438 | -0.00086 |
| 5 | threshold | 7 | paired | -0.00822 | +0.00023 |
| 5 | top_k | 7 | paired | -0.00742 | +0.00023 |
| 6 | – | 7 | paired | -0.00742 | +0.00023 |
| 8 | backward_elimination | 4 | paired | -0.00672 | -0.00020 |
| 8 | best_party | 4 | paired | -0.00672 | -0.00020 |
| 8 | cost_aware | 4 | paired | -0.00672 | -0.00020 |
| 8 | diversity_selection | 4 | paired | -0.00672 | -0.00020 |
| 8 | dynamic_selection | 4 | paired | -0.01030 | -0.00015 |
| 8 | equal_weights | 4 | paired | -0.01030 | -0.00016 |
| 8 | exhaustive_selection | 4 | paired | -0.00672 | -0.00020 |
| 8 | forward_selection | 4 | paired | -0.00672 | -0.00020 |
| 8 | learned_weights | 4 | paired | -0.01011 | -0.00021 |
| 8 | stacking | 4 | paired | +0.01984 | -0.00112 |
| 8 | threshold | 4 | paired | -0.01030 | -0.00016 |
| 8 | top_k | 4 | paired | -0.00672 | -0.00020 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00828 | -0.00008 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00981 | -0.00007 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00828 | -0.00008 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01658 | -0.00105 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00828 | -0.00008 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00828 | -0.00008 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00828 | -0.00008 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00801 | -0.00006 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00828 | -0.00008 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00828 | -0.00008 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 37.0404 | – | backward_elimination 0.1374, best_party 0.1326, cost_aware 0.1307, diversity_selection 0.1279, dynamic_selection 0.2406, equal_weights 0.2344, exhaustive_selection 0.1338, forward_selection 0.1327, learned_weights 0.2251, stacking 0.2340, threshold 0.2245, top_k 0.1357 | – | – |
| 2 | – | – | 0.0191 | 0.1842 | – | – | – |
| 3 | – | – | 0.0321 | 0.1949 | – | – | – |
| 4 | – | – | 69.0658 | 0.4042 | – | – | – |
| 5 | – | – | 43.1062 | – | backward_elimination 0.1046, best_party 0.1009, cost_aware 0.1042, diversity_selection 0.1032, dynamic_selection 0.2249, equal_weights 0.2378, exhaustive_selection 0.1016, forward_selection 0.1032, learned_weights 0.2224, stacking 0.2188, threshold 0.2197, top_k 0.1073 | – | – |
| 6 | – | – | 0.0302 | 0.2503 | – | – | – |
| 7 | – | – | 79.8445 | 0.2574 | – | – | – |
| 8 | – | – | 45.0370 | – | backward_elimination 0.1176, best_party 0.1137, cost_aware 0.1149, diversity_selection 0.1193, dynamic_selection 0.2339, equal_weights 0.2235, exhaustive_selection 0.1138, forward_selection 0.1122, learned_weights 0.2384, stacking 0.2235, threshold 0.2236, top_k 0.1136 | – | – |
| 9 | – | – | 80.8130 | 0.3705 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
