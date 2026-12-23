# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 3 | otto-group | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38395 | 0.46816 |
| 4 | otto-group | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35888 | 0.41782 |
| 5 | otto-group | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47550 | 0.56375 |
| 5 | otto-group | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44376 | 0.52877 |
| 5 | otto-group | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47550 | 0.56375 |
| 5 | otto-group | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47550 | 0.56375 |
| 5 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49321 | 0.64245 |
| 5 | otto-group | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47550 | 0.56375 |
| 5 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47550 | 0.56375 |
| 5 | otto-group | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47550 | 0.56375 |
| 5 | otto-group | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46612 | 0.55422 |
| 5 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54076 | 0.67324 |
| 5 | otto-group | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46248 | 0.53790 |
| 5 | otto-group | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47550 | 0.56375 |
| 6 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 7 | otto-group | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46811 | 0.54468 |
| 7 | otto-group | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42250 | 0.51244 |
| 7 | otto-group | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45353 | 0.52675 |
| 7 | otto-group | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46811 | 0.54468 |
| 7 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47063 | 0.61708 |
| 7 | otto-group | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46811 | 0.54468 |
| 7 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46811 | 0.54468 |
| 7 | otto-group | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46811 | 0.54468 |
| 7 | otto-group | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45198 | 0.53668 |
| 7 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53966 | 0.67122 |
| 7 | otto-group | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42250 | 0.51244 |
| 7 | otto-group | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46811 | 0.54468 |
| 8 | otto-group | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48063 | 0.56189 |
| 8 | otto-group | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45225 | 0.50679 |
| 8 | otto-group | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45225 | 0.50679 |
| 8 | otto-group | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48063 | 0.56189 |
| 8 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49166 | 0.63365 |
| 8 | otto-group | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48063 | 0.56189 |
| 8 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48063 | 0.56189 |
| 8 | otto-group | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48063 | 0.56189 |
| 8 | otto-group | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47620 | 0.55438 |
| 8 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55544 | 0.67429 |
| 8 | otto-group | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45225 | 0.50679 |
| 8 | otto-group | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48063 | 0.56189 |
| 9 | otto-group | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36828 | 0.44069 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 6 | paired | -0.15437 | -0.14900 |
| 4 | – | 1 | paired | -0.17341 | -0.19522 |
| 5 | backward_elimination | 2 | paired | -0.05548 | -0.04977 |
| 5 | best_party | 2 | paired | -0.08723 | -0.08476 |
| 5 | cost_aware | 2 | paired | -0.05548 | -0.04977 |
| 5 | diversity_selection | 2 | paired | -0.05548 | -0.04977 |
| 5 | dynamic_selection | 2 | paired | -0.03777 | +0.02893 |
| 5 | equal_weights | 2 | paired | -0.05548 | -0.04977 |
| 5 | exhaustive_selection | 2 | paired | -0.05548 | -0.04977 |
| 5 | forward_selection | 2 | paired | -0.05548 | -0.04977 |
| 5 | learned_weights | 2 | paired | -0.06486 | -0.05931 |
| 5 | stacking | 2 | paired | +0.00977 | +0.05971 |
| 5 | threshold | 2 | paired | -0.06851 | -0.07563 |
| 5 | top_k | 2 | paired | -0.05548 | -0.04977 |
| 7 | backward_elimination | 1 | paired | -0.06418 | -0.06836 |
| 7 | best_party | 1 | paired | -0.10979 | -0.10060 |
| 7 | cost_aware | 1 | paired | -0.07876 | -0.08630 |
| 7 | diversity_selection | 1 | paired | -0.06418 | -0.06836 |
| 7 | dynamic_selection | 1 | paired | -0.06166 | +0.00404 |
| 7 | equal_weights | 1 | paired | -0.06418 | -0.06836 |
| 7 | exhaustive_selection | 1 | paired | -0.06418 | -0.06836 |
| 7 | forward_selection | 1 | paired | -0.06418 | -0.06836 |
| 7 | learned_weights | 1 | paired | -0.08031 | -0.07636 |
| 7 | stacking | 1 | paired | +0.00736 | +0.05818 |
| 7 | threshold | 1 | paired | -0.10979 | -0.10060 |
| 7 | top_k | 1 | paired | -0.06418 | -0.06836 |
| 8 | backward_elimination | 6 | paired | -0.05768 | -0.05527 |
| 8 | best_party | 6 | paired | -0.08606 | -0.11037 |
| 8 | cost_aware | 6 | paired | -0.08606 | -0.11037 |
| 8 | diversity_selection | 6 | paired | -0.05768 | -0.05527 |
| 8 | dynamic_selection | 6 | paired | -0.04666 | +0.01648 |
| 8 | equal_weights | 6 | paired | -0.05768 | -0.05527 |
| 8 | exhaustive_selection | 6 | paired | -0.05768 | -0.05527 |
| 8 | forward_selection | 6 | paired | -0.05768 | -0.05527 |
| 8 | learned_weights | 6 | paired | -0.06211 | -0.06278 |
| 8 | stacking | 6 | paired | +0.01713 | +0.05713 |
| 8 | threshold | 6 | paired | -0.08606 | -0.11037 |
| 8 | top_k | 6 | paired | -0.05768 | -0.05527 |
| 9 | – | 2 | paired | -0.16270 | -0.17283 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.16349 | -0.17235 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04870 | +0.01648 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05911 | -0.05780 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07343 | -0.08215 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06910 | -0.06615 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05911 | -0.05780 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05911 | -0.05780 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.08812 | -0.09553 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09436 | -0.09858 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05911 | -0.05780 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01142 | +0.05834 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05911 | -0.05780 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05911 | -0.05780 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4999 | 0.3115 | – | – | – |
| 2 | – | – | 0.4913 | 0.3125 | – | – | – |
| 3 | – | – | 0.0381 | 0.1257 | – | 2367488 | – |
| 4 | – | – | 0.0316 | 0.1684 | – | 2097152 | – |
| 5 | – | – | 0.5527 | – | backward_elimination 0.3250, best_party 0.1743, cost_aware 0.3801, diversity_selection 0.3021, dynamic_selection 0.3404, equal_weights 0.3591, exhaustive_selection 0.2862, forward_selection 0.3248, learned_weights 0.3105, stacking 0.3239, threshold 0.1835, top_k 0.3760 | 13336576 | – |
| 6 | – | – | 0.6899 | 0.5179 | – | – | – |
| 7 | – | – | 0.7713 | – | backward_elimination 0.4031, best_party 0.1563, cost_aware 0.2007, diversity_selection 0.3470, dynamic_selection 0.3939, equal_weights 0.3962, exhaustive_selection 0.3491, forward_selection 0.3188, learned_weights 0.4067, stacking 0.2821, threshold 0.1113, top_k 0.3121 | 11149312 | – |
| 8 | – | – | 0.7118 | – | backward_elimination 0.4083, best_party 0.1182, cost_aware 0.1689, diversity_selection 0.3336, dynamic_selection 0.3618, equal_weights 0.3648, exhaustive_selection 0.4412, forward_selection 0.4565, learned_weights 0.3178, stacking 0.4278, threshold 0.1110, top_k 0.2886 | 10821632 | – |
| 9 | – | – | 0.0407 | 0.2031 | – | 3686400 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
