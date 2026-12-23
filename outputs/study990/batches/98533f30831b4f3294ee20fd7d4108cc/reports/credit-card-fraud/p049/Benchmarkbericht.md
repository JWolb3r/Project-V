# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.57744 | 0.98898 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.57744 | 0.98898 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.57744 | 0.98898 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.57744 | 0.98898 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.57744 | 0.98898 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51436 | 0.99266 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.55499 | 0.98771 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.57744 | 0.98898 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.57744 | 0.98898 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.57823 | 0.98910 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.55499 | 0.98771 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.57744 | 0.98898 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.58071 | 0.98913 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.58071 | 0.98913 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.58071 | 0.98913 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.58071 | 0.98913 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51189 | 0.99366 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.52027 | 0.98596 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.58071 | 0.98913 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.58071 | 0.98913 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.58040 | 0.98926 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.57045 | 0.98797 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.58071 | 0.98913 |
| 4 | credit-card-fraud | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59137 | 0.99071 |
| 5 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 6 | credit-card-fraud | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.58071 | 0.98913 |
| 7 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59137 | 0.99071 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59137 | 0.99071 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59137 | 0.99071 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59137 | 0.99071 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51222 | 0.99380 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51564 | 0.98376 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59137 | 0.99071 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59137 | 0.99071 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59166 | 0.99075 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59137 | 0.99071 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59137 | 0.99071 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | +0.03696 | +0.00988 |
| 2 | backward_elimination | 5 | paired | +0.03696 | +0.00988 |
| 2 | best_party | 5 | paired | +0.03696 | +0.00988 |
| 2 | cost_aware | 5 | paired | +0.03696 | +0.00988 |
| 2 | diversity_selection | 5 | paired | +0.03696 | +0.00988 |
| 2 | dynamic_selection | 5 | paired | -0.02612 | +0.01357 |
| 2 | equal_weights | 5 | paired | +0.01451 | +0.00862 |
| 2 | exhaustive_selection | 5 | paired | +0.03696 | +0.00988 |
| 2 | forward_selection | 5 | paired | +0.03696 | +0.00988 |
| 2 | learned_weights | 5 | paired | +0.03775 | +0.01001 |
| 2 | stacking | 5 | paired | -0.04081 | +0.01959 |
| 2 | threshold | 5 | paired | +0.01451 | +0.00862 |
| 2 | top_k | 5 | paired | +0.03696 | +0.00988 |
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
| 6 | – | 9 | paired | +0.04023 | +0.01004 |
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
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.04269 | +0.01052 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.04081 | +0.01959 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.04269 | +0.01052 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.04269 | +0.01052 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.04295 | +0.01061 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.04269 | +0.01052 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03179 | +0.00971 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.04269 | +0.01052 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01018 | +0.00672 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02766 | +0.01428 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.04269 | +0.01052 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.04269 | +0.01052 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.04269 | +0.01052 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0377 | 0.1754 | – | 7831552 | – |
| 2 | – | – | 0.8543 | – | backward_elimination 0.1052, best_party 0.1103, cost_aware 0.1160, diversity_selection 0.1106, dynamic_selection 0.3765, equal_weights 0.3139, exhaustive_selection 0.1241, forward_selection 0.1139, learned_weights 0.2617, stacking 0.3243, threshold 0.3648, top_k 0.1123 | 10682368 | – |
| 3 | – | – | 0.9218 | – | backward_elimination 0.1029, best_party 0.0983, cost_aware 0.1013, diversity_selection 0.1356, dynamic_selection 0.3356, equal_weights 0.3000, exhaustive_selection 0.1333, forward_selection 0.1197, learned_weights 0.2576, stacking 0.3412, threshold 0.2273, top_k 0.0915 | 11370496 | – |
| 4 | – | – | 0.0334 | 0.1968 | – | 9035776 | – |
| 5 | – | – | 0.8880 | 0.3302 | – | – | – |
| 6 | – | – | 0.0413 | 0.1916 | – | 7303168 | – |
| 7 | – | – | 0.6377 | 0.2403 | – | – | – |
| 8 | – | – | 0.7309 | – | backward_elimination 0.1218, best_party 0.1206, cost_aware 0.1015, diversity_selection 0.0993, dynamic_selection 0.3846, equal_weights 0.3290, exhaustive_selection 0.1132, forward_selection 0.1096, learned_weights 0.3461, stacking 0.3207, threshold 0.1038, top_k 0.1007 | 10379264 | – |
| 9 | – | – | 0.8701 | 0.2981 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
