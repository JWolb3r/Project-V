# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32613 | 0.56404 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32613 | 0.56404 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32613 | 0.56404 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32613 | 0.56404 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25280 | 0.54963 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25556 | 0.55061 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32613 | 0.56404 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32613 | 0.56404 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.30807 | 0.56429 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38028 | 0.58156 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32613 | 0.56404 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32613 | 0.56404 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32522 | 0.56616 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32522 | 0.56616 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32522 | 0.56616 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32522 | 0.56616 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.24820 | 0.54477 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.24786 | 0.54468 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32522 | 0.56616 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32522 | 0.56616 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.29992 | 0.56180 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38738 | 0.58519 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32522 | 0.56616 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32522 | 0.56616 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25023 | 0.54081 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33771 | 0.57254 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33771 | 0.57254 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33771 | 0.57254 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33771 | 0.57254 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25473 | 0.54958 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25425 | 0.54953 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33771 | 0.57254 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33771 | 0.57254 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32119 | 0.56850 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39159 | 0.58643 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33771 | 0.57254 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33771 | 0.57254 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28552 | 0.54712 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.27085 | 0.54479 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.04093 | -0.01352 |
| 1 | best_party | 2 | paired | -0.04093 | -0.01352 |
| 1 | cost_aware | 2 | paired | -0.04093 | -0.01352 |
| 1 | diversity_selection | 2 | paired | -0.04093 | -0.01352 |
| 1 | dynamic_selection | 2 | paired | -0.11426 | -0.02794 |
| 1 | equal_weights | 2 | paired | -0.11150 | -0.02695 |
| 1 | exhaustive_selection | 2 | paired | -0.04093 | -0.01352 |
| 1 | forward_selection | 2 | paired | -0.04093 | -0.01352 |
| 1 | learned_weights | 2 | paired | -0.05899 | -0.01328 |
| 1 | stacking | 2 | paired | +0.01322 | +0.00400 |
| 1 | threshold | 2 | paired | -0.04093 | -0.01352 |
| 1 | top_k | 2 | paired | -0.04093 | -0.01352 |
| 3 | backward_elimination | 4 | paired | -0.04130 | -0.01404 |
| 3 | best_party | 4 | paired | -0.04130 | -0.01404 |
| 3 | cost_aware | 4 | paired | -0.04130 | -0.01404 |
| 3 | diversity_selection | 4 | paired | -0.04130 | -0.01404 |
| 3 | dynamic_selection | 4 | paired | -0.11832 | -0.03543 |
| 3 | equal_weights | 4 | paired | -0.11866 | -0.03553 |
| 3 | exhaustive_selection | 4 | paired | -0.04130 | -0.01404 |
| 3 | forward_selection | 4 | paired | -0.04130 | -0.01404 |
| 3 | learned_weights | 4 | paired | -0.06660 | -0.01840 |
| 3 | stacking | 4 | paired | +0.02085 | +0.00499 |
| 3 | threshold | 4 | paired | -0.04130 | -0.01404 |
| 3 | top_k | 4 | paired | -0.04130 | -0.01404 |
| 5 | – | 4 | paired | -0.11630 | -0.03939 |
| 7 | backward_elimination | 6 | paired | -0.02520 | -0.00887 |
| 7 | best_party | 6 | paired | -0.02520 | -0.00887 |
| 7 | cost_aware | 6 | paired | -0.02520 | -0.00887 |
| 7 | diversity_selection | 6 | paired | -0.02520 | -0.00887 |
| 7 | dynamic_selection | 6 | paired | -0.10818 | -0.03182 |
| 7 | equal_weights | 6 | paired | -0.10865 | -0.03187 |
| 7 | exhaustive_selection | 6 | paired | -0.02520 | -0.00887 |
| 7 | forward_selection | 6 | paired | -0.02520 | -0.00887 |
| 7 | learned_weights | 6 | paired | -0.04172 | -0.01291 |
| 7 | stacking | 6 | paired | +0.02868 | +0.00502 |
| 7 | threshold | 6 | paired | -0.02520 | -0.00887 |
| 7 | top_k | 6 | paired | -0.02520 | -0.00887 |
| 8 | – | 6 | paired | -0.07739 | -0.03429 |
| 9 | – | 2 | paired | -0.09621 | -0.03277 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.11294 | -0.03145 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03581 | -0.01214 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02092 | +0.00467 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03581 | -0.01214 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03581 | -0.01214 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03581 | -0.01214 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03581 | -0.01214 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03581 | -0.01214 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03581 | -0.01214 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.11359 | -0.03173 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.09663 | -0.03548 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05577 | -0.01486 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03581 | -0.01214 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.9043 | – | backward_elimination 0.0442, best_party 0.0373, cost_aware 0.0372, diversity_selection 0.0385, dynamic_selection 0.3277, equal_weights 0.3237, exhaustive_selection 0.0396, forward_selection 0.0408, learned_weights 0.3288, stacking 0.3293, threshold 0.0406, top_k 0.0424 | – | – |
| 2 | – | – | 22.4407 | 0.2729 | – | – | – |
| 3 | – | – | 10.5133 | – | backward_elimination 0.0481, best_party 0.0476, cost_aware 0.0453, diversity_selection 0.0444, dynamic_selection 0.3338, equal_weights 0.3232, exhaustive_selection 0.0462, forward_selection 0.0455, learned_weights 0.3618, stacking 0.3373, threshold 0.0481, top_k 0.0450 | – | – |
| 4 | – | – | 20.5443 | 0.2617 | – | – | – |
| 5 | – | – | 0.0136 | 0.1390 | – | – | – |
| 6 | – | – | 24.5326 | 0.2835 | – | – | – |
| 7 | – | – | 8.7009 | – | backward_elimination 0.0576, best_party 0.0528, cost_aware 0.0549, diversity_selection 0.0578, dynamic_selection 0.3345, equal_weights 0.3279, exhaustive_selection 0.0536, forward_selection 0.0561, learned_weights 0.3289, stacking 0.3226, threshold 0.0574, top_k 0.0598 | – | – |
| 8 | – | – | 0.0100 | 0.0948 | – | – | – |
| 9 | – | – | 0.0151 | 0.1113 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
