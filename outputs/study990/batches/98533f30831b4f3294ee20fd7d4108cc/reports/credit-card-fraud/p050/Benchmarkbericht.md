# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.57744 | 0.98898 |
| 2 | credit-card-fraud | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.58071 | 0.98913 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.58071 | 0.98913 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.58071 | 0.98913 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.58071 | 0.98913 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.58071 | 0.98913 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51189 | 0.99366 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52027 | 0.98596 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.58071 | 0.98913 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.58071 | 0.98913 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.58040 | 0.98926 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99868 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.57045 | 0.98797 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.58071 | 0.98913 |
| 4 | credit-card-fraud | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59137 | 0.99071 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.57744 | 0.98898 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.57744 | 0.98898 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.57744 | 0.98898 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.57744 | 0.98898 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51436 | 0.99266 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.55499 | 0.98771 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.57744 | 0.98898 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.57744 | 0.98898 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.57823 | 0.98910 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99868 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.55499 | 0.98771 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.57744 | 0.98898 |
| 6 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 7 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59137 | 0.99071 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59137 | 0.99071 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59137 | 0.99071 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59137 | 0.99071 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51222 | 0.99380 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51564 | 0.98376 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59137 | 0.99071 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59137 | 0.99071 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59166 | 0.99075 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59137 | 0.99071 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59137 | 0.99071 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | +0.03696 | +0.00988 |
| 2 | – | 9 | paired | +0.04023 | +0.01004 |
| 3 | backward_elimination | 9 | paired | +0.04023 | +0.01004 |
| 3 | best_party | 9 | paired | +0.04023 | +0.01004 |
| 3 | cost_aware | 9 | paired | +0.04023 | +0.01004 |
| 3 | diversity_selection | 9 | paired | +0.04023 | +0.01004 |
| 3 | dynamic_selection | 9 | paired | -0.02859 | +0.01457 |
| 3 | equal_weights | 9 | paired | -0.02021 | +0.00686 |
| 3 | exhaustive_selection | 9 | paired | +0.04023 | +0.01004 |
| 3 | forward_selection | 9 | paired | +0.04023 | +0.01004 |
| 3 | learned_weights | 9 | paired | +0.03992 | +0.01016 |
| 3 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 3 | threshold | 9 | paired | +0.02997 | +0.00888 |
| 3 | top_k | 9 | paired | +0.04023 | +0.01004 |
| 4 | – | 7 | paired | +0.05089 | +0.01162 |
| 5 | backward_elimination | 6 | paired | +0.03696 | +0.00988 |
| 5 | best_party | 6 | paired | +0.03696 | +0.00988 |
| 5 | cost_aware | 6 | paired | +0.03696 | +0.00988 |
| 5 | diversity_selection | 6 | paired | +0.03696 | +0.00988 |
| 5 | dynamic_selection | 6 | paired | -0.02612 | +0.01357 |
| 5 | equal_weights | 6 | paired | +0.01451 | +0.00862 |
| 5 | exhaustive_selection | 6 | paired | +0.03696 | +0.00988 |
| 5 | forward_selection | 6 | paired | +0.03696 | +0.00988 |
| 5 | learned_weights | 6 | paired | +0.03775 | +0.01001 |
| 5 | stacking | 6 | paired | -0.04081 | +0.01959 |
| 5 | threshold | 6 | paired | +0.01451 | +0.00862 |
| 5 | top_k | 6 | paired | +0.03696 | +0.00988 |
| 8 | backward_elimination | 7 | paired | +0.05089 | +0.01162 |
| 8 | best_party | 7 | paired | +0.05089 | +0.01162 |
| 8 | cost_aware | 7 | paired | +0.05089 | +0.01162 |
| 8 | diversity_selection | 7 | paired | +0.05089 | +0.01162 |
| 8 | dynamic_selection | 7 | paired | -0.02826 | +0.01471 |
| 8 | equal_weights | 7 | paired | -0.02484 | +0.00467 |
| 8 | exhaustive_selection | 7 | paired | +0.05089 | +0.01162 |
| 8 | forward_selection | 7 | paired | +0.05089 | +0.01162 |
| 8 | learned_weights | 7 | paired | +0.05119 | +0.01166 |
| 8 | stacking | 7 | paired | -0.04081 | +0.01959 |
| 8 | threshold | 7 | paired | +0.05089 | +0.01162 |
| 8 | top_k | 7 | paired | +0.05089 | +0.01162 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.04295 | +0.01061 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.04269 | +0.01052 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.04269 | +0.01052 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04081 | +0.01959 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.03179 | +0.00971 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.04269 | +0.01052 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.04269 | +0.01052 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.04269 | +0.01052 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02766 | +0.01428 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.04269 | +0.01052 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.04269 | +0.01052 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01018 | +0.00672 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.04269 | +0.01052 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0398 | 0.2971 | – | 7602176 | – |
| 2 | – | – | 0.0449 | 0.2983 | – | 13496320 | – |
| 3 | – | – | 0.7975 | – | backward_elimination 0.2334, best_party 0.1140, cost_aware 0.1081, diversity_selection 0.1122, dynamic_selection 0.2899, equal_weights 0.3119, exhaustive_selection 0.0977, forward_selection 0.1139, learned_weights 0.2917, stacking 0.3049, threshold 0.2809, top_k 0.1076 | 12451840 | – |
| 4 | – | – | 0.0899 | 0.2237 | – | 10366976 | – |
| 5 | – | – | 0.7517 | – | backward_elimination 0.1265, best_party 0.1232, cost_aware 0.1120, diversity_selection 0.1115, dynamic_selection 0.3510, equal_weights 0.3090, exhaustive_selection 0.1140, forward_selection 0.1131, learned_weights 0.4022, stacking 0.3884, threshold 0.3432, top_k 0.1150 | 10481664 | – |
| 6 | – | – | 0.8027 | 0.2848 | – | – | – |
| 7 | – | – | 0.7735 | 0.3121 | – | – | – |
| 8 | – | – | 0.8330 | – | backward_elimination 0.1093, best_party 0.0991, cost_aware 0.1069, diversity_selection 0.0843, dynamic_selection 0.3303, equal_weights 0.3438, exhaustive_selection 0.0982, forward_selection 0.1008, learned_weights 0.3928, stacking 0.3808, threshold 0.1228, top_k 0.1522 | 10858496 | – |
| 9 | – | – | 0.9003 | 0.2950 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
