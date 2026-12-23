# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.22130 | 0.22141 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39181 | 0.44652 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39181 | 0.44652 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39181 | 0.44652 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34768 | 0.37767 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.11780 | 0.14382 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39181 | 0.44652 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39181 | 0.44652 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.38381 | 0.42866 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32763 | 0.55777 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39181 | 0.44652 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39181 | 0.44652 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.14653 | 0.16080 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.13081 | 0.16169 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34556 | 0.41011 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34556 | 0.41011 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34556 | 0.41011 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34556 | 0.41011 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34973 | 0.48635 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.18402 | 0.18423 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34556 | 0.41011 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34556 | 0.41011 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33820 | 0.40194 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.27921 | 0.53866 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34556 | 0.41011 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34556 | 0.41011 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15989 | 0.17068 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25101 | 0.24844 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25101 | 0.24844 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25101 | 0.24844 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25101 | 0.24844 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32385 | 0.33691 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.07586 | 0.11533 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25101 | 0.24844 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25101 | 0.24844 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.11451 | 0.14208 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25188 | 0.54343 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25101 | 0.24844 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25101 | 0.24844 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | +0.00865 | +0.00331 |
| 2 | best_party | 5 | paired | +0.17916 | +0.22842 |
| 2 | cost_aware | 5 | paired | +0.17916 | +0.22842 |
| 2 | diversity_selection | 5 | paired | +0.17916 | +0.22842 |
| 2 | dynamic_selection | 5 | paired | +0.13504 | +0.15957 |
| 2 | equal_weights | 5 | paired | -0.09485 | -0.07428 |
| 2 | exhaustive_selection | 5 | paired | +0.17916 | +0.22842 |
| 2 | forward_selection | 5 | paired | +0.17916 | +0.22842 |
| 2 | learned_weights | 5 | paired | +0.17117 | +0.21055 |
| 2 | stacking | 5 | paired | +0.11498 | +0.33967 |
| 2 | threshold | 5 | paired | +0.17916 | +0.22842 |
| 2 | top_k | 5 | paired | +0.17916 | +0.22842 |
| 3 | – | 9 | paired | -0.05762 | -0.04715 |
| 4 | – | 5 | paired | -0.08184 | -0.05641 |
| 6 | backward_elimination | 1 | paired | +0.10137 | +0.16720 |
| 6 | best_party | 1 | paired | +0.10137 | +0.16720 |
| 6 | cost_aware | 1 | paired | +0.10137 | +0.16720 |
| 6 | diversity_selection | 1 | paired | +0.10137 | +0.16720 |
| 6 | dynamic_selection | 1 | paired | +0.10553 | +0.24344 |
| 6 | equal_weights | 1 | paired | -0.06018 | -0.05867 |
| 6 | exhaustive_selection | 1 | paired | +0.10137 | +0.16720 |
| 6 | forward_selection | 1 | paired | +0.10137 | +0.16720 |
| 6 | learned_weights | 1 | paired | +0.09401 | +0.15903 |
| 6 | stacking | 1 | paired | +0.03501 | +0.29575 |
| 6 | threshold | 1 | paired | +0.10137 | +0.16720 |
| 6 | top_k | 1 | paired | +0.10137 | +0.16720 |
| 7 | – | 1 | paired | -0.08431 | -0.07223 |
| 8 | backward_elimination | 9 | paired | +0.04685 | +0.04049 |
| 8 | best_party | 9 | paired | +0.04685 | +0.04049 |
| 8 | cost_aware | 9 | paired | +0.04685 | +0.04049 |
| 8 | diversity_selection | 9 | paired | +0.04685 | +0.04049 |
| 8 | dynamic_selection | 9 | paired | +0.11969 | +0.12897 |
| 8 | equal_weights | 9 | paired | -0.12830 | -0.09262 |
| 8 | exhaustive_selection | 9 | paired | +0.04685 | +0.04049 |
| 8 | forward_selection | 9 | paired | +0.04685 | +0.04049 |
| 8 | learned_weights | 9 | paired | -0.08965 | -0.06587 |
| 8 | stacking | 9 | paired | +0.04772 | +0.33548 |
| 8 | threshold | 9 | paired | +0.04685 | +0.04049 |
| 8 | top_k | 9 | paired | +0.04685 | +0.04049 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.07459 | -0.05859 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.05851 | +0.10124 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.05229 | +0.07034 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.10913 | +0.14537 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.10913 | +0.14537 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.12009 | +0.17733 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.10913 | +0.14537 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.09444 | -0.07519 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.10913 | +0.14537 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.10913 | +0.14537 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.10913 | +0.14537 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.06590 | +0.32363 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.10913 | +0.14537 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.3602 | 1.0716 | – | – | – |
| 2 | – | – | 2.0425 | – | backward_elimination 0.6603, best_party 0.1180, cost_aware 0.1148, diversity_selection 0.0920, dynamic_selection 1.1276, equal_weights 1.2641, exhaustive_selection 0.1107, forward_selection 0.0924, learned_weights 1.3400, stacking 1.3726, threshold 0.1070, top_k 0.1013 | 92753920 | – |
| 3 | – | – | 0.0400 | 0.3315 | – | 14761984 | – |
| 4 | – | – | 0.0380 | 0.2386 | – | 12435456 | – |
| 5 | – | – | 4.3012 | 1.1511 | – | – | – |
| 6 | – | – | 1.9381 | – | backward_elimination 0.3976, best_party 0.3681, cost_aware 0.3299, diversity_selection 0.3011, dynamic_selection 1.2168, equal_weights 1.2792, exhaustive_selection 0.3175, forward_selection 0.3942, learned_weights 1.4070, stacking 1.4197, threshold 0.3173, top_k 0.4070 | 100311040 | – |
| 7 | – | – | 0.0360 | 0.3197 | – | 14200832 | – |
| 8 | – | – | 2.1326 | – | backward_elimination 0.4356, best_party 0.3061, cost_aware 0.2960, diversity_selection 0.3178, dynamic_selection 1.1870, equal_weights 1.1210, exhaustive_selection 0.2932, forward_selection 0.2923, learned_weights 1.1558, stacking 1.1835, threshold 0.3280, top_k 0.3431 | 95850496 | – |
| 9 | – | – | 4.1091 | 1.0265 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
