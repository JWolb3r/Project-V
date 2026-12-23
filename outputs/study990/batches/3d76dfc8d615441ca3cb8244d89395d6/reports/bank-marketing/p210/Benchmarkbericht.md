# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59179 | 0.88875 |
| 2 | bank-marketing | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58742 | 0.86940 |
| 2 | bank-marketing | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58742 | 0.86940 |
| 2 | bank-marketing | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59179 | 0.88875 |
| 2 | bank-marketing | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46991 | 0.88311 |
| 2 | bank-marketing | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48583 | 0.88422 |
| 2 | bank-marketing | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59179 | 0.88875 |
| 2 | bank-marketing | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59179 | 0.88875 |
| 2 | bank-marketing | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48306 | 0.88400 |
| 2 | bank-marketing | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52837 | 0.88676 |
| 2 | bank-marketing | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.55545 | 0.88831 |
| 2 | bank-marketing | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59179 | 0.88875 |
| 3 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59261 | 0.88798 |
| 3 | bank-marketing | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59261 | 0.88798 |
| 3 | bank-marketing | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59261 | 0.88798 |
| 3 | bank-marketing | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59261 | 0.88798 |
| 3 | bank-marketing | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47178 | 0.88311 |
| 3 | bank-marketing | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48409 | 0.88433 |
| 3 | bank-marketing | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59261 | 0.88798 |
| 3 | bank-marketing | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59261 | 0.88798 |
| 3 | bank-marketing | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.54639 | 0.88743 |
| 3 | bank-marketing | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58512 | 0.88897 |
| 3 | bank-marketing | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.55444 | 0.88721 |
| 3 | bank-marketing | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59261 | 0.88798 |
| 4 | bank-marketing | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.56554 | 0.78282 |
| 5 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 6 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63882 | 0.88455 |
| 6 | bank-marketing | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63882 | 0.88455 |
| 6 | bank-marketing | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63882 | 0.88455 |
| 6 | bank-marketing | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63882 | 0.88455 |
| 6 | bank-marketing | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48238 | 0.88455 |
| 6 | bank-marketing | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49688 | 0.88544 |
| 6 | bank-marketing | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63882 | 0.88455 |
| 6 | bank-marketing | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63882 | 0.88455 |
| 6 | bank-marketing | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.55124 | 0.88975 |
| 6 | bank-marketing | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.60416 | 0.89041 |
| 6 | bank-marketing | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63882 | 0.88455 |
| 6 | bank-marketing | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63882 | 0.88455 |
| 7 | bank-marketing | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63882 | 0.88455 |
| 8 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 9 | bank-marketing | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59261 | 0.88798 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.02213 | +0.00221 |
| 2 | best_party | 8 | paired | -0.02649 | -0.01714 |
| 2 | cost_aware | 8 | paired | -0.02649 | -0.01714 |
| 2 | diversity_selection | 8 | paired | -0.02213 | +0.00221 |
| 2 | dynamic_selection | 8 | paired | -0.14401 | -0.00343 |
| 2 | equal_weights | 8 | paired | -0.12808 | -0.00232 |
| 2 | exhaustive_selection | 8 | paired | -0.02213 | +0.00221 |
| 2 | forward_selection | 8 | paired | -0.02213 | +0.00221 |
| 2 | learned_weights | 8 | paired | -0.13085 | -0.00254 |
| 2 | stacking | 8 | paired | -0.08554 | +0.00022 |
| 2 | threshold | 8 | paired | -0.05846 | +0.00177 |
| 2 | top_k | 8 | paired | -0.02213 | +0.00221 |
| 3 | backward_elimination | 1 | paired | -0.02222 | +0.00310 |
| 3 | best_party | 1 | paired | -0.02222 | +0.00310 |
| 3 | cost_aware | 1 | paired | -0.02222 | +0.00310 |
| 3 | diversity_selection | 1 | paired | -0.02222 | +0.00310 |
| 3 | dynamic_selection | 1 | paired | -0.14306 | -0.00177 |
| 3 | equal_weights | 1 | paired | -0.13074 | -0.00055 |
| 3 | exhaustive_selection | 1 | paired | -0.02222 | +0.00310 |
| 3 | forward_selection | 1 | paired | -0.02222 | +0.00310 |
| 3 | learned_weights | 1 | paired | -0.06844 | +0.00254 |
| 3 | stacking | 1 | paired | -0.02971 | +0.00409 |
| 3 | threshold | 1 | paired | -0.06039 | +0.00232 |
| 3 | top_k | 1 | paired | -0.02222 | +0.00310 |
| 4 | – | 8 | paired | -0.04837 | -0.10373 |
| 6 | backward_elimination | 5 | paired | +0.01243 | -0.00254 |
| 6 | best_party | 5 | paired | +0.01243 | -0.00254 |
| 6 | cost_aware | 5 | paired | +0.01243 | -0.00254 |
| 6 | diversity_selection | 5 | paired | +0.01243 | -0.00254 |
| 6 | dynamic_selection | 5 | paired | -0.14401 | -0.00254 |
| 6 | equal_weights | 5 | paired | -0.12951 | -0.00166 |
| 6 | exhaustive_selection | 5 | paired | +0.01243 | -0.00254 |
| 6 | forward_selection | 5 | paired | +0.01243 | -0.00254 |
| 6 | learned_weights | 5 | paired | -0.07516 | +0.00265 |
| 6 | stacking | 5 | paired | -0.02223 | +0.00332 |
| 6 | threshold | 5 | paired | +0.01243 | -0.00254 |
| 6 | top_k | 5 | paired | +0.01243 | -0.00254 |
| 7 | – | 5 | paired | +0.01243 | -0.00254 |
| 9 | – | 1 | paired | -0.02222 | +0.00310 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01064 | +0.00092 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01210 | -0.00553 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.14369 | -0.00258 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01064 | +0.00092 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01064 | +0.00092 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01064 | +0.00092 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01210 | -0.00553 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01939 | -0.03439 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01064 | +0.00092 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03548 | +0.00052 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12944 | -0.00151 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.09148 | +0.00088 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04583 | +0.00254 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2133 | 1.7458 | – | – | – |
| 2 | – | – | 0.5534 | – | backward_elimination 0.9615, best_party 0.1365, cost_aware 0.1156, diversity_selection 0.9633, dynamic_selection 2.1068, equal_weights 2.0091, exhaustive_selection 1.1906, forward_selection 0.9044, learned_weights 2.1205, stacking 2.1732, threshold 1.2353, top_k 0.9017 | 5722112 | – |
| 3 | – | – | 0.4957 | – | backward_elimination 0.7125, best_party 1.0110, cost_aware 0.7315, diversity_selection 0.8442, dynamic_selection 2.6128, equal_weights 2.3692, exhaustive_selection 0.9598, forward_selection 0.9753, learned_weights 2.4016, stacking 2.3385, threshold 1.0895, top_k 1.2989 | 5976064 | – |
| 4 | – | – | 0.0346 | 1.1854 | – | 450560 | – |
| 5 | – | – | 0.1888 | 1.5518 | – | – | – |
| 6 | – | – | 0.6920 | – | backward_elimination 1.3502, best_party 1.2508, cost_aware 1.3198, diversity_selection 0.9009, dynamic_selection 1.8595, equal_weights 2.6503, exhaustive_selection 0.9607, forward_selection 1.0742, learned_weights 1.8822, stacking 1.9800, threshold 1.3899, top_k 1.2760 | 7155712 | – |
| 7 | – | – | 0.0295 | 1.2959 | – | 446464 | – |
| 8 | – | – | 0.1870 | 1.5101 | – | – | – |
| 9 | – | – | 0.0239 | 1.3989 | – | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
