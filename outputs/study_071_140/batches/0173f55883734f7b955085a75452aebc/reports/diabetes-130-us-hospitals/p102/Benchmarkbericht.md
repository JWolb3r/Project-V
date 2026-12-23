# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31756 | 0.55118 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35403 | 0.57233 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35403 | 0.57233 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35403 | 0.57233 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35403 | 0.57233 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.27595 | 0.55683 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.28635 | 0.56063 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35403 | 0.57233 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35403 | 0.57233 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35265 | 0.57179 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38808 | 0.58279 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35403 | 0.57233 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35403 | 0.57233 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34104 | 0.56830 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34104 | 0.56830 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34104 | 0.56830 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34104 | 0.56830 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.28175 | 0.55811 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.28976 | 0.56160 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34104 | 0.56830 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34104 | 0.56830 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32410 | 0.57037 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38839 | 0.58254 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34104 | 0.56830 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34104 | 0.56830 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.26430 | 0.54519 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30511 | 0.55633 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31756 | 0.55118 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31756 | 0.55118 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31756 | 0.55118 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31756 | 0.55118 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.27606 | 0.55476 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.28966 | 0.55980 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31756 | 0.55118 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31756 | 0.55118 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29429 | 0.55833 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.39052 | 0.58417 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.28966 | 0.55980 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31756 | 0.55118 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.04896 | -0.02902 |
| 2 | backward_elimination | 4 | paired | -0.01303 | -0.00523 |
| 2 | best_party | 4 | paired | -0.01303 | -0.00523 |
| 2 | cost_aware | 4 | paired | -0.01303 | -0.00523 |
| 2 | diversity_selection | 4 | paired | -0.01303 | -0.00523 |
| 2 | dynamic_selection | 4 | paired | -0.09111 | -0.02073 |
| 2 | equal_weights | 4 | paired | -0.08071 | -0.01693 |
| 2 | exhaustive_selection | 4 | paired | -0.01303 | -0.00523 |
| 2 | forward_selection | 4 | paired | -0.01303 | -0.00523 |
| 2 | learned_weights | 4 | paired | -0.01441 | -0.00577 |
| 2 | stacking | 4 | paired | +0.02102 | +0.00523 |
| 2 | threshold | 4 | paired | -0.01303 | -0.00523 |
| 2 | top_k | 4 | paired | -0.01303 | -0.00523 |
| 3 | backward_elimination | 8 | paired | -0.02186 | -0.01310 |
| 3 | best_party | 8 | paired | -0.02186 | -0.01310 |
| 3 | cost_aware | 8 | paired | -0.02186 | -0.01310 |
| 3 | diversity_selection | 8 | paired | -0.02186 | -0.01310 |
| 3 | dynamic_selection | 8 | paired | -0.08116 | -0.02330 |
| 3 | equal_weights | 8 | paired | -0.07315 | -0.01980 |
| 3 | exhaustive_selection | 8 | paired | -0.02186 | -0.01310 |
| 3 | forward_selection | 8 | paired | -0.02186 | -0.01310 |
| 3 | learned_weights | 8 | paired | -0.03880 | -0.01104 |
| 3 | stacking | 8 | paired | +0.02548 | +0.00113 |
| 3 | threshold | 8 | paired | -0.02186 | -0.01310 |
| 3 | top_k | 8 | paired | -0.02186 | -0.01310 |
| 5 | – | 4 | paired | -0.10276 | -0.03238 |
| 6 | – | 8 | paired | -0.05780 | -0.02508 |
| 9 | backward_elimination | 7 | paired | -0.04896 | -0.02902 |
| 9 | best_party | 7 | paired | -0.04896 | -0.02902 |
| 9 | cost_aware | 7 | paired | -0.04896 | -0.02902 |
| 9 | diversity_selection | 7 | paired | -0.04896 | -0.02902 |
| 9 | dynamic_selection | 7 | paired | -0.09046 | -0.02545 |
| 9 | equal_weights | 7 | paired | -0.07686 | -0.02041 |
| 9 | exhaustive_selection | 7 | paired | -0.04896 | -0.02902 |
| 9 | forward_selection | 7 | paired | -0.04896 | -0.02902 |
| 9 | learned_weights | 7 | paired | -0.07224 | -0.02187 |
| 9 | stacking | 7 | paired | +0.02400 | +0.00396 |
| 9 | threshold | 7 | paired | -0.07686 | -0.02041 |
| 9 | top_k | 7 | paired | -0.04896 | -0.02902 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02795 | -0.01578 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02795 | -0.01578 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07691 | -0.01905 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04181 | -0.01289 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02795 | -0.01578 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02350 | +0.00344 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02795 | -0.01578 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02795 | -0.01578 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02795 | -0.01578 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08758 | -0.02316 |
| linear_svm | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06984 | -0.02882 |
| linear_svm | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03725 | -0.01291 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02795 | -0.01578 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0104 | 0.1107 | – | – | – |
| 2 | – | – | 9.2069 | – | backward_elimination 0.1084, best_party 0.1163, cost_aware 0.0886, diversity_selection 0.0922, dynamic_selection 0.2074, equal_weights 0.2029, exhaustive_selection 0.0878, forward_selection 0.0925, learned_weights 0.2061, stacking 0.2097, threshold 0.0920, top_k 0.0951 | – | – |
| 3 | – | – | 7.8947 | – | backward_elimination 0.0763, best_party 0.0684, cost_aware 0.0749, diversity_selection 0.0685, dynamic_selection 0.2081, equal_weights 0.2126, exhaustive_selection 0.0653, forward_selection 0.0679, learned_weights 0.2059, stacking 0.2017, threshold 0.0682, top_k 0.0685 | – | – |
| 4 | – | – | 18.2823 | 0.2034 | – | – | – |
| 5 | – | – | 0.0098 | 0.0768 | – | – | – |
| 6 | – | – | 0.0104 | 0.0882 | – | – | – |
| 7 | – | – | 19.0953 | 0.1977 | – | – | – |
| 8 | – | – | 15.9748 | 0.2816 | – | – | – |
| 9 | – | – | 9.0856 | – | backward_elimination 0.0902, best_party 0.0876, cost_aware 0.0914, diversity_selection 0.0885, dynamic_selection 0.2155, equal_weights 0.2379, exhaustive_selection 0.1015, forward_selection 0.1010, learned_weights 0.2549, stacking 0.2422, threshold 0.2388, top_k 0.1025 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
