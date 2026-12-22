# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.33545 | 0.56111 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.33545 | 0.56111 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.33545 | 0.56111 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.33545 | 0.56111 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.29056 | 0.56062 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32405 | 0.57165 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.33545 | 0.56111 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.33545 | 0.56111 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32532 | 0.57067 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.38705 | 0.58328 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32405 | 0.57165 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.33545 | 0.56111 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.31639 | 0.55728 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34664 | 0.56988 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34664 | 0.56988 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34664 | 0.56988 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34664 | 0.56988 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.28552 | 0.55627 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.31910 | 0.56689 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34664 | 0.56988 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34664 | 0.56988 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32152 | 0.56753 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.39159 | 0.58524 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.31910 | 0.56689 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34664 | 0.56988 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.31220 | 0.55569 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.33545 | 0.56111 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34711 | 0.57243 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34711 | 0.57243 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34711 | 0.57243 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34711 | 0.57243 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.28796 | 0.56044 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32272 | 0.57065 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34711 | 0.57243 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34711 | 0.57243 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.33851 | 0.57342 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.38512 | 0.58437 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32272 | 0.57065 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34711 | 0.57243 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | -0.02745 | -0.02030 |
| 2 | best_party | 4 | paired | -0.02745 | -0.02030 |
| 2 | cost_aware | 4 | paired | -0.02745 | -0.02030 |
| 2 | diversity_selection | 4 | paired | -0.02745 | -0.02030 |
| 2 | dynamic_selection | 4 | paired | -0.07235 | -0.02079 |
| 2 | equal_weights | 4 | paired | -0.03886 | -0.00975 |
| 2 | exhaustive_selection | 4 | paired | -0.02745 | -0.02030 |
| 2 | forward_selection | 4 | paired | -0.02745 | -0.02030 |
| 2 | learned_weights | 4 | paired | -0.03758 | -0.01074 |
| 2 | stacking | 4 | paired | +0.02415 | +0.00187 |
| 2 | threshold | 4 | paired | -0.03886 | -0.00975 |
| 2 | top_k | 4 | paired | -0.02745 | -0.02030 |
| 5 | – | 1 | paired | -0.05067 | -0.02029 |
| 6 | backward_elimination | 3 | paired | -0.01988 | -0.01032 |
| 6 | best_party | 3 | paired | -0.01988 | -0.01032 |
| 6 | cost_aware | 3 | paired | -0.01988 | -0.01032 |
| 6 | diversity_selection | 3 | paired | -0.01988 | -0.01032 |
| 6 | dynamic_selection | 3 | paired | -0.08100 | -0.02393 |
| 6 | equal_weights | 3 | paired | -0.04742 | -0.01331 |
| 6 | exhaustive_selection | 3 | paired | -0.01988 | -0.01032 |
| 6 | forward_selection | 3 | paired | -0.01988 | -0.01032 |
| 6 | learned_weights | 3 | paired | -0.04501 | -0.01267 |
| 6 | stacking | 3 | paired | +0.02506 | +0.00504 |
| 6 | threshold | 3 | paired | -0.04742 | -0.01331 |
| 6 | top_k | 3 | paired | -0.01988 | -0.01032 |
| 7 | – | 3 | paired | -0.05432 | -0.02452 |
| 8 | – | 4 | paired | -0.02745 | -0.02030 |
| 9 | backward_elimination | 1 | paired | -0.01995 | -0.00513 |
| 9 | best_party | 1 | paired | -0.01995 | -0.00513 |
| 9 | cost_aware | 1 | paired | -0.01995 | -0.00513 |
| 9 | diversity_selection | 1 | paired | -0.01995 | -0.00513 |
| 9 | dynamic_selection | 1 | paired | -0.07910 | -0.01713 |
| 9 | equal_weights | 1 | paired | -0.04434 | -0.00691 |
| 9 | exhaustive_selection | 1 | paired | -0.01995 | -0.00513 |
| 9 | forward_selection | 1 | paired | -0.01995 | -0.00513 |
| 9 | learned_weights | 1 | paired | -0.02855 | -0.00415 |
| 9 | stacking | 1 | paired | +0.01806 | +0.00681 |
| 9 | threshold | 1 | paired | -0.04434 | -0.00691 |
| 9 | top_k | 1 | paired | -0.01995 | -0.00513 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02243 | -0.01192 |
| linear_svm | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04354 | -0.00999 |
| linear_svm | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02242 | +0.00457 |
| linear_svm | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04415 | -0.02170 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07748 | -0.02061 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02243 | -0.01192 |
| linear_svm | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02243 | -0.01192 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02243 | -0.01192 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02243 | -0.01192 |
| linear_svm | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02243 | -0.01192 |
| linear_svm | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03705 | -0.00919 |
| linear_svm | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02243 | -0.01192 |
| linear_svm | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04354 | -0.00999 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 22.7159 | 0.4035 | – | – | – |
| 2 | – | – | 13.7559 | – | backward_elimination 0.1723, best_party 0.1460, cost_aware 0.1484, diversity_selection 0.1478, dynamic_selection 0.2792, equal_weights 0.2754, exhaustive_selection 0.1511, forward_selection 0.1496, learned_weights 0.2835, stacking 0.2606, threshold 0.2501, top_k 0.1217 | – | – |
| 3 | – | – | 22.9516 | 0.2468 | – | – | – |
| 4 | – | – | 21.1147 | 0.4019 | – | – | – |
| 5 | – | – | 0.0206 | 0.2339 | – | – | – |
| 6 | – | – | 15.6751 | – | backward_elimination 0.1082, best_party 0.1237, cost_aware 0.1077, diversity_selection 0.1027, dynamic_selection 0.2194, equal_weights 0.2249, exhaustive_selection 0.1054, forward_selection 0.1048, learned_weights 0.2136, stacking 0.2089, threshold 0.2073, top_k 0.1184 | – | – |
| 7 | – | – | 0.0186 | 0.2013 | – | – | – |
| 8 | – | – | 0.0179 | 0.2631 | – | – | – |
| 9 | – | – | 15.2651 | – | backward_elimination 0.0955, best_party 0.0913, cost_aware 0.0938, diversity_selection 0.0925, dynamic_selection 0.1968, equal_weights 0.1944, exhaustive_selection 0.0882, forward_selection 0.0905, learned_weights 0.1974, stacking 0.1991, threshold 0.2009, top_k 0.0926 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
