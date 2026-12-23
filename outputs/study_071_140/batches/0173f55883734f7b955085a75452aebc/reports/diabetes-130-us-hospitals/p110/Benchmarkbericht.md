# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34936 | 0.57149 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34936 | 0.57149 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34936 | 0.57149 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34936 | 0.57149 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.27627 | 0.55723 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.28443 | 0.55994 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34936 | 0.57149 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34936 | 0.57149 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34577 | 0.57169 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.38629 | 0.58205 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34936 | 0.57149 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34936 | 0.57149 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31886 | 0.56513 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31886 | 0.56513 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31886 | 0.56513 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31886 | 0.56513 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26781 | 0.55162 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.27939 | 0.55520 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31886 | 0.56513 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31886 | 0.56513 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.30118 | 0.56303 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.39081 | 0.58387 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.30153 | 0.56332 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31886 | 0.56513 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34936 | 0.57149 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33168 | 0.56249 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33168 | 0.56249 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33168 | 0.56249 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33168 | 0.56249 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.27379 | 0.55505 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.28378 | 0.55934 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33168 | 0.56249 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33168 | 0.56249 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31396 | 0.56742 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.38630 | 0.58318 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31372 | 0.56934 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33168 | 0.56249 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33168 | 0.56249 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31397 | 0.55353 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.01770 | -0.00607 |
| 1 | best_party | 2 | paired | -0.01770 | -0.00607 |
| 1 | cost_aware | 2 | paired | -0.01770 | -0.00607 |
| 1 | diversity_selection | 2 | paired | -0.01770 | -0.00607 |
| 1 | dynamic_selection | 2 | paired | -0.09079 | -0.02033 |
| 1 | equal_weights | 2 | paired | -0.08263 | -0.01762 |
| 1 | exhaustive_selection | 2 | paired | -0.01770 | -0.00607 |
| 1 | forward_selection | 2 | paired | -0.01770 | -0.00607 |
| 1 | learned_weights | 2 | paired | -0.02129 | -0.00587 |
| 1 | stacking | 2 | paired | +0.01923 | +0.00449 |
| 1 | threshold | 2 | paired | -0.01770 | -0.00607 |
| 1 | top_k | 2 | paired | -0.01770 | -0.00607 |
| 3 | backward_elimination | 4 | paired | -0.04766 | -0.01507 |
| 3 | best_party | 4 | paired | -0.04766 | -0.01507 |
| 3 | cost_aware | 4 | paired | -0.04766 | -0.01507 |
| 3 | diversity_selection | 4 | paired | -0.04766 | -0.01507 |
| 3 | dynamic_selection | 4 | paired | -0.09871 | -0.02858 |
| 3 | equal_weights | 4 | paired | -0.08713 | -0.02500 |
| 3 | exhaustive_selection | 4 | paired | -0.04766 | -0.01507 |
| 3 | forward_selection | 4 | paired | -0.04766 | -0.01507 |
| 3 | learned_weights | 4 | paired | -0.06534 | -0.01718 |
| 3 | stacking | 4 | paired | +0.02429 | +0.00367 |
| 3 | threshold | 4 | paired | -0.06499 | -0.01688 |
| 3 | top_k | 4 | paired | -0.04766 | -0.01507 |
| 5 | – | 2 | paired | -0.01770 | -0.00607 |
| 7 | backward_elimination | 6 | paired | -0.03123 | -0.01892 |
| 7 | best_party | 6 | paired | -0.03123 | -0.01892 |
| 7 | cost_aware | 6 | paired | -0.03123 | -0.01892 |
| 7 | diversity_selection | 6 | paired | -0.03123 | -0.01892 |
| 7 | dynamic_selection | 6 | paired | -0.08912 | -0.02636 |
| 7 | equal_weights | 6 | paired | -0.07913 | -0.02207 |
| 7 | exhaustive_selection | 6 | paired | -0.03123 | -0.01892 |
| 7 | forward_selection | 6 | paired | -0.03123 | -0.01892 |
| 7 | learned_weights | 6 | paired | -0.04895 | -0.01399 |
| 7 | stacking | 6 | paired | +0.02340 | +0.00177 |
| 7 | threshold | 6 | paired | -0.04919 | -0.01207 |
| 7 | top_k | 6 | paired | -0.03123 | -0.01892 |
| 8 | – | 6 | paired | -0.03123 | -0.01892 |
| 9 | – | 4 | paired | -0.05255 | -0.02667 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03220 | -0.01335 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03220 | -0.01335 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04519 | -0.01235 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03220 | -0.01335 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.02231 | +0.00331 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.09288 | -0.02509 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03220 | -0.01335 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04396 | -0.01167 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08296 | -0.02157 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03220 | -0.01335 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03220 | -0.01335 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03382 | -0.01722 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03220 | -0.01335 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.6984 | – | backward_elimination 0.1175, best_party 0.1099, cost_aware 0.1070, diversity_selection 0.1046, dynamic_selection 0.2161, equal_weights 0.2272, exhaustive_selection 0.1111, forward_selection 0.1134, learned_weights 0.2294, stacking 0.2341, threshold 0.1084, top_k 0.1112 | – | – |
| 2 | – | – | 16.5181 | 0.2997 | – | – | – |
| 3 | – | – | 8.4270 | – | backward_elimination 0.0606, best_party 0.0565, cost_aware 0.0563, diversity_selection 0.0564, dynamic_selection 0.2338, equal_weights 0.2135, exhaustive_selection 0.0568, forward_selection 0.0612, learned_weights 0.2284, stacking 0.2514, threshold 0.1724, top_k 0.0580 | – | – |
| 4 | – | – | 17.9921 | 0.2254 | – | – | – |
| 5 | – | – | 0.0148 | 0.1602 | – | – | – |
| 6 | – | – | 17.6305 | 0.2134 | – | – | – |
| 7 | – | – | 7.8948 | – | backward_elimination 0.1078, best_party 0.1094, cost_aware 0.1020, diversity_selection 0.1049, dynamic_selection 0.2308, equal_weights 0.2192, exhaustive_selection 0.1019, forward_selection 0.1015, learned_weights 0.2316, stacking 0.2411, threshold 0.1690, top_k 0.1015 | – | – |
| 8 | – | – | 0.0106 | 0.1240 | – | – | – |
| 9 | – | – | 0.0139 | 0.1694 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
