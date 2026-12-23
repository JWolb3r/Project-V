# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33816 | 0.57006 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33816 | 0.57006 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33816 | 0.57006 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33816 | 0.57006 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.27897 | 0.55575 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31683 | 0.56710 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33816 | 0.57006 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33816 | 0.57006 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.32110 | 0.56868 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38184 | 0.58126 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31683 | 0.56710 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33816 | 0.57006 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35560 | 0.57722 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35560 | 0.57722 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35560 | 0.57722 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35560 | 0.57722 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.28974 | 0.55828 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.32046 | 0.56890 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35560 | 0.57722 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35560 | 0.57722 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34956 | 0.57683 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.39303 | 0.58563 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35560 | 0.57722 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35560 | 0.57722 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.30366 | 0.55260 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33816 | 0.57006 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34415 | 0.57018 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34415 | 0.57018 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34415 | 0.57018 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34415 | 0.57018 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.29389 | 0.56111 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.32714 | 0.57279 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34415 | 0.57018 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34415 | 0.57018 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.32549 | 0.57200 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.39089 | 0.58303 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.32714 | 0.57279 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34415 | 0.57018 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34415 | 0.57018 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.02890 | -0.00750 |
| 1 | best_party | 2 | paired | -0.02890 | -0.00750 |
| 1 | cost_aware | 2 | paired | -0.02890 | -0.00750 |
| 1 | diversity_selection | 2 | paired | -0.02890 | -0.00750 |
| 1 | dynamic_selection | 2 | paired | -0.08809 | -0.02182 |
| 1 | equal_weights | 2 | paired | -0.05023 | -0.01046 |
| 1 | exhaustive_selection | 2 | paired | -0.02890 | -0.00750 |
| 1 | forward_selection | 2 | paired | -0.02890 | -0.00750 |
| 1 | learned_weights | 2 | paired | -0.04596 | -0.00888 |
| 1 | stacking | 2 | paired | +0.01478 | +0.00370 |
| 1 | threshold | 2 | paired | -0.05023 | -0.01046 |
| 1 | top_k | 2 | paired | -0.02890 | -0.00750 |
| 3 | backward_elimination | 6 | paired | -0.01092 | -0.00298 |
| 3 | best_party | 6 | paired | -0.01092 | -0.00298 |
| 3 | cost_aware | 6 | paired | -0.01092 | -0.00298 |
| 3 | diversity_selection | 6 | paired | -0.01092 | -0.00298 |
| 3 | dynamic_selection | 6 | paired | -0.07678 | -0.02192 |
| 3 | equal_weights | 6 | paired | -0.04606 | -0.01130 |
| 3 | exhaustive_selection | 6 | paired | -0.01092 | -0.00298 |
| 3 | forward_selection | 6 | paired | -0.01092 | -0.00298 |
| 3 | learned_weights | 6 | paired | -0.01696 | -0.00338 |
| 3 | stacking | 6 | paired | +0.02651 | +0.00543 |
| 3 | threshold | 6 | paired | -0.01092 | -0.00298 |
| 3 | top_k | 6 | paired | -0.01092 | -0.00298 |
| 4 | – | 6 | paired | -0.06287 | -0.02760 |
| 5 | – | 2 | paired | -0.02890 | -0.00750 |
| 7 | backward_elimination | 8 | paired | -0.01876 | -0.01123 |
| 7 | best_party | 8 | paired | -0.01876 | -0.01123 |
| 7 | cost_aware | 8 | paired | -0.01876 | -0.01123 |
| 7 | diversity_selection | 8 | paired | -0.01876 | -0.01123 |
| 7 | dynamic_selection | 8 | paired | -0.06901 | -0.02030 |
| 7 | equal_weights | 8 | paired | -0.03577 | -0.00862 |
| 7 | exhaustive_selection | 8 | paired | -0.01876 | -0.01123 |
| 7 | forward_selection | 8 | paired | -0.01876 | -0.01123 |
| 7 | learned_weights | 8 | paired | -0.03742 | -0.00941 |
| 7 | stacking | 8 | paired | +0.02799 | +0.00163 |
| 7 | threshold | 8 | paired | -0.03577 | -0.00862 |
| 7 | top_k | 8 | paired | -0.01876 | -0.01123 |
| 9 | – | 8 | paired | -0.01876 | -0.01123 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.07796 | -0.02134 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03345 | -0.00722 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03231 | -0.00736 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01952 | -0.00724 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01952 | -0.00724 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01952 | -0.00724 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01952 | -0.00724 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01952 | -0.00724 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02309 | +0.00359 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04402 | -0.01013 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03684 | -0.01544 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01952 | -0.00724 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01952 | -0.00724 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.4119 | – | backward_elimination 0.1121, best_party 0.1005, cost_aware 0.1042, diversity_selection 0.0995, dynamic_selection 0.2233, equal_weights 0.2198, exhaustive_selection 0.0994, forward_selection 0.1010, learned_weights 0.2189, stacking 0.2194, threshold 0.2169, top_k 0.0990 | – | – |
| 2 | – | – | 24.0468 | 0.2188 | – | – | – |
| 3 | – | – | 12.1949 | – | backward_elimination 0.0957, best_party 0.1018, cost_aware 0.1284, diversity_selection 0.1018, dynamic_selection 0.2295, equal_weights 0.2205, exhaustive_selection 0.1010, forward_selection 0.1010, learned_weights 0.2242, stacking 0.2193, threshold 0.0897, top_k 0.0926 | – | – |
| 4 | – | – | 0.0165 | 0.1682 | – | – | – |
| 5 | – | – | 0.0107 | 0.1083 | – | – | – |
| 6 | – | – | 24.0586 | 0.2829 | – | – | – |
| 7 | – | – | 8.5581 | – | backward_elimination 0.1119, best_party 0.1062, cost_aware 0.1068, diversity_selection 0.1052, dynamic_selection 0.1929, equal_weights 0.1966, exhaustive_selection 0.1021, forward_selection 0.0977, learned_weights 0.1852, stacking 0.2124, threshold 0.1842, top_k 0.1034 | – | – |
| 8 | – | – | 18.9218 | 0.2531 | – | – | – |
| 9 | – | – | 0.0120 | 0.1308 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
