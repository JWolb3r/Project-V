# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48063 | 0.56189 |
| 2 | otto-group | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.45225 | 0.50679 |
| 2 | otto-group | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.45225 | 0.50679 |
| 2 | otto-group | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48063 | 0.56189 |
| 2 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49166 | 0.63365 |
| 2 | otto-group | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48063 | 0.56189 |
| 2 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48063 | 0.56189 |
| 2 | otto-group | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48063 | 0.56189 |
| 2 | otto-group | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47620 | 0.55438 |
| 2 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55544 | 0.67429 |
| 2 | otto-group | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.45225 | 0.50679 |
| 2 | otto-group | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48063 | 0.56189 |
| 3 | otto-group | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36828 | 0.44069 |
| 4 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 5 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 6 | otto-group | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.38395 | 0.46816 |
| 7 | otto-group | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.46811 | 0.54468 |
| 7 | otto-group | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.42250 | 0.51244 |
| 7 | otto-group | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.45353 | 0.52675 |
| 7 | otto-group | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.46811 | 0.54468 |
| 7 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47063 | 0.61708 |
| 7 | otto-group | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.46811 | 0.54468 |
| 7 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.46811 | 0.54468 |
| 7 | otto-group | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.46811 | 0.54468 |
| 7 | otto-group | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.45198 | 0.53668 |
| 7 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53966 | 0.67122 |
| 7 | otto-group | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.42250 | 0.51244 |
| 7 | otto-group | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.46811 | 0.54468 |
| 8 | otto-group | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47550 | 0.56375 |
| 8 | otto-group | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.44376 | 0.52877 |
| 8 | otto-group | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47550 | 0.56375 |
| 8 | otto-group | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47550 | 0.56375 |
| 8 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49321 | 0.64245 |
| 8 | otto-group | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47550 | 0.56375 |
| 8 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47550 | 0.56375 |
| 8 | otto-group | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47550 | 0.56375 |
| 8 | otto-group | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.46612 | 0.55422 |
| 8 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54076 | 0.67324 |
| 8 | otto-group | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.46248 | 0.53790 |
| 8 | otto-group | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47550 | 0.56375 |
| 9 | otto-group | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35888 | 0.41782 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | -0.05768 | -0.05527 |
| 2 | best_party | 5 | paired | -0.08606 | -0.11037 |
| 2 | cost_aware | 5 | paired | -0.08606 | -0.11037 |
| 2 | diversity_selection | 5 | paired | -0.05768 | -0.05527 |
| 2 | dynamic_selection | 5 | paired | -0.04666 | +0.01648 |
| 2 | equal_weights | 5 | paired | -0.05768 | -0.05527 |
| 2 | exhaustive_selection | 5 | paired | -0.05768 | -0.05527 |
| 2 | forward_selection | 5 | paired | -0.05768 | -0.05527 |
| 2 | learned_weights | 5 | paired | -0.06211 | -0.06278 |
| 2 | stacking | 5 | paired | +0.01713 | +0.05713 |
| 2 | threshold | 5 | paired | -0.08606 | -0.11037 |
| 2 | top_k | 5 | paired | -0.05768 | -0.05527 |
| 3 | – | 4 | paired | -0.16270 | -0.17283 |
| 6 | – | 5 | paired | -0.15437 | -0.14900 |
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
| 8 | backward_elimination | 4 | paired | -0.05548 | -0.04977 |
| 8 | best_party | 4 | paired | -0.08723 | -0.08476 |
| 8 | cost_aware | 4 | paired | -0.05548 | -0.04977 |
| 8 | diversity_selection | 4 | paired | -0.05548 | -0.04977 |
| 8 | dynamic_selection | 4 | paired | -0.03777 | +0.02893 |
| 8 | equal_weights | 4 | paired | -0.05548 | -0.04977 |
| 8 | exhaustive_selection | 4 | paired | -0.05548 | -0.04977 |
| 8 | forward_selection | 4 | paired | -0.05548 | -0.04977 |
| 8 | learned_weights | 4 | paired | -0.06486 | -0.05931 |
| 8 | stacking | 4 | paired | +0.00977 | +0.05971 |
| 8 | threshold | 4 | paired | -0.06851 | -0.07563 |
| 8 | top_k | 4 | paired | -0.05548 | -0.04977 |
| 9 | – | 1 | paired | -0.17341 | -0.19522 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.09436 | -0.09858 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05911 | -0.05780 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01142 | +0.05834 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05911 | -0.05780 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.08812 | -0.09553 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05911 | -0.05780 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07343 | -0.08215 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04870 | +0.01648 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05911 | -0.05780 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05911 | -0.05780 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.06910 | -0.06615 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.16349 | -0.17235 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05911 | -0.05780 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4946 | 0.3819 | – | – | – |
| 2 | – | – | 0.7079 | – | backward_elimination 0.4144, best_party 0.1125, cost_aware 0.1257, diversity_selection 0.4341, dynamic_selection 0.3457, equal_weights 0.4632, exhaustive_selection 0.4622, forward_selection 0.3597, learned_weights 0.3852, stacking 0.3006, threshold 0.0978, top_k 0.5105 | 11382784 | – |
| 3 | – | – | 0.1073 | 0.1298 | – | 3424256 | – |
| 4 | – | – | 0.4874 | 0.3780 | – | – | – |
| 5 | – | – | 0.5594 | 0.3604 | – | – | – |
| 6 | – | – | 0.0359 | 0.2064 | – | 1077248 | – |
| 7 | – | – | 0.6527 | – | backward_elimination 0.3157, best_party 0.1080, cost_aware 0.2261, diversity_selection 0.3186, dynamic_selection 0.3785, equal_weights 0.3013, exhaustive_selection 0.2694, forward_selection 0.3119, learned_weights 0.4438, stacking 0.4433, threshold 0.1171, top_k 0.3535 | 11808768 | – |
| 8 | – | – | 0.6477 | – | backward_elimination 0.3285, best_party 0.1045, cost_aware 0.3841, diversity_selection 0.2994, dynamic_selection 0.3277, equal_weights 0.4033, exhaustive_selection 0.2796, forward_selection 0.2823, learned_weights 0.2790, stacking 0.3466, threshold 0.1878, top_k 0.2899 | 13713408 | – |
| 9 | – | – | 0.0397 | 0.1606 | – | 3252224 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
