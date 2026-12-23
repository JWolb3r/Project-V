# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33890 | 0.57067 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33890 | 0.57067 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33890 | 0.57067 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33890 | 0.57067 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.28599 | 0.55983 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29371 | 0.56298 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33890 | 0.57067 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33890 | 0.57067 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31479 | 0.56732 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38903 | 0.58294 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33890 | 0.57067 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33890 | 0.57067 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.30730 | 0.55244 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29079 | 0.54771 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.30536 | 0.55304 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33987 | 0.56616 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33987 | 0.56616 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33987 | 0.56616 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33987 | 0.56616 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.27625 | 0.55654 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.28882 | 0.56044 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33987 | 0.56616 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33987 | 0.56616 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.32048 | 0.56680 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38368 | 0.58240 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.31288 | 0.56552 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33987 | 0.56616 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34246 | 0.57007 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34246 | 0.57007 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34246 | 0.57007 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34246 | 0.57007 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.28349 | 0.55735 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29206 | 0.55975 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34246 | 0.57007 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34246 | 0.57007 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33562 | 0.56968 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39487 | 0.58710 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34246 | 0.57007 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34246 | 0.57007 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.02401 | -0.01074 |
| 2 | best_party | 7 | paired | -0.02401 | -0.01074 |
| 2 | cost_aware | 7 | paired | -0.02401 | -0.01074 |
| 2 | diversity_selection | 7 | paired | -0.02401 | -0.01074 |
| 2 | dynamic_selection | 7 | paired | -0.07691 | -0.02158 |
| 2 | equal_weights | 7 | paired | -0.06920 | -0.01842 |
| 2 | exhaustive_selection | 7 | paired | -0.02401 | -0.01074 |
| 2 | forward_selection | 7 | paired | -0.02401 | -0.01074 |
| 2 | learned_weights | 7 | paired | -0.04812 | -0.01409 |
| 2 | stacking | 7 | paired | +0.02612 | +0.00153 |
| 2 | threshold | 7 | paired | -0.02401 | -0.01074 |
| 2 | top_k | 7 | paired | -0.02401 | -0.01074 |
| 4 | – | 1 | paired | -0.05976 | -0.02512 |
| 5 | – | 7 | paired | -0.07211 | -0.03370 |
| 6 | – | 3 | paired | -0.06116 | -0.02716 |
| 8 | backward_elimination | 1 | paired | -0.02719 | -0.01140 |
| 8 | best_party | 1 | paired | -0.02719 | -0.01140 |
| 8 | cost_aware | 1 | paired | -0.02719 | -0.01140 |
| 8 | diversity_selection | 1 | paired | -0.02719 | -0.01140 |
| 8 | dynamic_selection | 1 | paired | -0.09081 | -0.02103 |
| 8 | equal_weights | 1 | paired | -0.07824 | -0.01713 |
| 8 | exhaustive_selection | 1 | paired | -0.02719 | -0.01140 |
| 8 | forward_selection | 1 | paired | -0.02719 | -0.01140 |
| 8 | learned_weights | 1 | paired | -0.04658 | -0.01076 |
| 8 | stacking | 1 | paired | +0.01662 | +0.00484 |
| 8 | threshold | 1 | paired | -0.05418 | -0.01204 |
| 8 | top_k | 1 | paired | -0.02719 | -0.01140 |
| 9 | backward_elimination | 3 | paired | -0.02407 | -0.01013 |
| 9 | best_party | 3 | paired | -0.02407 | -0.01013 |
| 9 | cost_aware | 3 | paired | -0.02407 | -0.01013 |
| 9 | diversity_selection | 3 | paired | -0.02407 | -0.01013 |
| 9 | dynamic_selection | 3 | paired | -0.08303 | -0.02285 |
| 9 | equal_weights | 3 | paired | -0.07446 | -0.02045 |
| 9 | exhaustive_selection | 3 | paired | -0.02407 | -0.01013 |
| 9 | forward_selection | 3 | paired | -0.02407 | -0.01013 |
| 9 | learned_weights | 3 | paired | -0.03091 | -0.01052 |
| 9 | stacking | 3 | paired | +0.02835 | +0.00690 |
| 9 | threshold | 3 | paired | -0.02407 | -0.01013 |
| 9 | top_k | 3 | paired | -0.02407 | -0.01013 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.08358 | -0.02182 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02509 | -0.01076 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02509 | -0.01076 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02509 | -0.01076 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06435 | -0.02866 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02509 | -0.01076 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03409 | -0.01097 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02509 | -0.01076 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07397 | -0.01867 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04187 | -0.01179 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02509 | -0.01076 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02370 | +0.00442 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02509 | -0.01076 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 20.6232 | 0.2568 | – | – | – |
| 2 | – | – | 7.5045 | – | backward_elimination 0.0790, best_party 0.0690, cost_aware 0.0711, diversity_selection 0.0708, dynamic_selection 0.2432, equal_weights 0.2038, exhaustive_selection 0.0721, forward_selection 0.0717, learned_weights 0.2145, stacking 0.2404, threshold 0.0847, top_k 0.0888 | – | – |
| 3 | – | – | 16.6142 | 0.2166 | – | – | – |
| 4 | – | – | 0.0084 | 0.0837 | – | – | – |
| 5 | – | – | 0.0085 | 0.0951 | – | – | – |
| 6 | – | – | 0.0078 | 0.0788 | – | – | – |
| 7 | – | – | 21.0848 | 0.2394 | – | – | – |
| 8 | – | – | 8.1458 | – | backward_elimination 0.0731, best_party 0.0704, cost_aware 0.0703, diversity_selection 0.0697, dynamic_selection 0.2485, equal_weights 0.2823, exhaustive_selection 0.0713, forward_selection 0.0735, learned_weights 0.2152, stacking 0.2444, threshold 0.1524, top_k 0.0713 | – | – |
| 9 | – | – | 6.9390 | – | backward_elimination 0.0687, best_party 0.0589, cost_aware 0.0754, diversity_selection 0.0587, dynamic_selection 0.2304, equal_weights 0.2096, exhaustive_selection 0.0566, forward_selection 0.0579, learned_weights 0.2051, stacking 0.2065, threshold 0.0561, top_k 0.0566 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
