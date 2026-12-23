# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 3 | forest-cover-type | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84623 | 0.90862 |
| 4 | forest-cover-type | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79008 | 0.87456 |
| 5 | forest-cover-type | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79603 | 0.87332 |
| 6 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 7 | forest-cover-type | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84623 | 0.90862 |
| 7 | forest-cover-type | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84623 | 0.90862 |
| 7 | forest-cover-type | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84623 | 0.90862 |
| 7 | forest-cover-type | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84623 | 0.90862 |
| 7 | forest-cover-type | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.74620 | 0.86112 |
| 7 | forest-cover-type | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34249 | 0.69212 |
| 7 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84623 | 0.90862 |
| 7 | forest-cover-type | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84623 | 0.90862 |
| 7 | forest-cover-type | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84765 | 0.90897 |
| 7 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84887 | 0.90918 |
| 7 | forest-cover-type | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84623 | 0.90862 |
| 7 | forest-cover-type | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84623 | 0.90862 |
| 8 | forest-cover-type | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79008 | 0.87456 |
| 8 | forest-cover-type | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79008 | 0.87456 |
| 8 | forest-cover-type | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79008 | 0.87456 |
| 8 | forest-cover-type | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79008 | 0.87456 |
| 8 | forest-cover-type | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.73177 | 0.85040 |
| 8 | forest-cover-type | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37992 | 0.73154 |
| 8 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79008 | 0.87456 |
| 8 | forest-cover-type | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79008 | 0.87456 |
| 8 | forest-cover-type | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79051 | 0.87477 |
| 8 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.80528 | 0.87829 |
| 8 | forest-cover-type | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79008 | 0.87456 |
| 8 | forest-cover-type | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79008 | 0.87456 |
| 9 | forest-cover-type | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79603 | 0.87332 |
| 9 | forest-cover-type | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79603 | 0.87332 |
| 9 | forest-cover-type | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79603 | 0.87332 |
| 9 | forest-cover-type | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79603 | 0.87332 |
| 9 | forest-cover-type | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72408 | 0.84139 |
| 9 | forest-cover-type | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37097 | 0.71597 |
| 9 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79603 | 0.87332 |
| 9 | forest-cover-type | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79603 | 0.87332 |
| 9 | forest-cover-type | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79759 | 0.87370 |
| 9 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.80362 | 0.87514 |
| 9 | forest-cover-type | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79603 | 0.87332 |
| 9 | forest-cover-type | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79603 | 0.87332 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 6 | paired | -0.02009 | -0.01210 |
| 4 | – | 1 | paired | -0.07455 | -0.04751 |
| 5 | – | 2 | paired | -0.06854 | -0.04690 |
| 7 | backward_elimination | 6 | paired | -0.02009 | -0.01210 |
| 7 | best_party | 6 | paired | -0.02009 | -0.01210 |
| 7 | cost_aware | 6 | paired | -0.02009 | -0.01210 |
| 7 | diversity_selection | 6 | paired | -0.02009 | -0.01210 |
| 7 | dynamic_selection | 6 | paired | -0.12012 | -0.05959 |
| 7 | equal_weights | 6 | paired | -0.52383 | -0.22860 |
| 7 | exhaustive_selection | 6 | paired | -0.02009 | -0.01210 |
| 7 | forward_selection | 6 | paired | -0.02009 | -0.01210 |
| 7 | learned_weights | 6 | paired | -0.01868 | -0.01175 |
| 7 | stacking | 6 | paired | -0.01746 | -0.01153 |
| 7 | threshold | 6 | paired | -0.02009 | -0.01210 |
| 7 | top_k | 6 | paired | -0.02009 | -0.01210 |
| 8 | backward_elimination | 1 | paired | -0.07455 | -0.04751 |
| 8 | best_party | 1 | paired | -0.07455 | -0.04751 |
| 8 | cost_aware | 1 | paired | -0.07455 | -0.04751 |
| 8 | diversity_selection | 1 | paired | -0.07455 | -0.04751 |
| 8 | dynamic_selection | 1 | paired | -0.13286 | -0.07168 |
| 8 | equal_weights | 1 | paired | -0.48471 | -0.19054 |
| 8 | exhaustive_selection | 1 | paired | -0.07455 | -0.04751 |
| 8 | forward_selection | 1 | paired | -0.07455 | -0.04751 |
| 8 | learned_weights | 1 | paired | -0.07411 | -0.04731 |
| 8 | stacking | 1 | paired | -0.05934 | -0.04379 |
| 8 | threshold | 1 | paired | -0.07455 | -0.04751 |
| 8 | top_k | 1 | paired | -0.07455 | -0.04751 |
| 9 | backward_elimination | 2 | paired | -0.06854 | -0.04690 |
| 9 | best_party | 2 | paired | -0.06854 | -0.04690 |
| 9 | cost_aware | 2 | paired | -0.06854 | -0.04690 |
| 9 | diversity_selection | 2 | paired | -0.06854 | -0.04690 |
| 9 | dynamic_selection | 2 | paired | -0.14049 | -0.07883 |
| 9 | equal_weights | 2 | paired | -0.49360 | -0.20425 |
| 9 | exhaustive_selection | 2 | paired | -0.06854 | -0.04690 |
| 9 | forward_selection | 2 | paired | -0.06854 | -0.04690 |
| 9 | learned_weights | 2 | paired | -0.06697 | -0.04652 |
| 9 | stacking | 2 | paired | -0.06094 | -0.04508 |
| 9 | threshold | 2 | paired | -0.06854 | -0.04690 |
| 9 | top_k | 2 | paired | -0.06854 | -0.04690 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.50071 | -0.20779 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05326 | -0.03519 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05439 | -0.03550 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.13116 | -0.07003 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05439 | -0.03550 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05439 | -0.03550 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05439 | -0.03550 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05439 | -0.03550 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05439 | -0.03550 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05439 | -0.03550 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04592 | -0.03346 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05439 | -0.03550 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05439 | -0.03550 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.9533 | 412.1272 | – | – | – |
| 2 | – | – | 3.3008 | 411.6612 | – | – | – |
| 3 | – | – | 0.6522 | 77.3963 | – | 14876672 | – |
| 4 | – | – | 0.6963 | 240.5957 | – | 12075008 | – |
| 5 | – | – | 0.5951 | 285.0555 | – | 16449536 | – |
| 6 | – | – | 3.9122 | 420.6682 | – | – | – |
| 7 | – | – | 16.3520 | – | backward_elimination 47.5012, best_party 44.3181, cost_aware 46.9032, diversity_selection 46.0043, dynamic_selection 3941.1926, equal_weights 3955.0079, exhaustive_selection 40.9349, forward_selection 38.0044, learned_weights 3932.7317, stacking 3937.6367, threshold 52.6357, top_k 50.7899 | 18083840 | – |
| 8 | – | – | 15.1950 | – | backward_elimination 137.7732, best_party 136.0567, cost_aware 138.3701, diversity_selection 136.6609, dynamic_selection 3772.0179, equal_weights 3789.9625, exhaustive_selection 134.6266, forward_selection 133.8799, learned_weights 3787.6117, stacking 3802.1222, threshold 137.2208, top_k 131.7527 | 18776064 | – |
| 9 | – | – | 13.2828 | – | backward_elimination 168.6285, best_party 168.3628, cost_aware 166.2676, diversity_selection 167.6938, dynamic_selection 3972.2969, equal_weights 3970.3983, exhaustive_selection 183.0960, forward_selection 185.9920, learned_weights 3631.5761, stacking 5491.6737, threshold 251.3439, top_k 249.2793 | 20451328 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
