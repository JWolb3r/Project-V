# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.19149 | 0.19858 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20591 | 0.21262 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.19149 | 0.19858 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.19149 | 0.19858 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20591 | 0.21262 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.25370 | 0.25450 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20591 | 0.21262 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20591 | 0.21262 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20591 | 0.21262 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.16816 | 0.17617 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.23448 | 0.54254 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20591 | 0.21262 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20591 | 0.21262 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22616 | 0.22654 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28861 | 0.29561 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22616 | 0.22654 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22616 | 0.22654 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22616 | 0.22654 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.21316 | 0.22156 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.26667 | 0.26692 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.21316 | 0.22156 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22616 | 0.22654 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22616 | 0.22654 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22507 | 0.22570 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.23468 | 0.54326 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22616 | 0.22654 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22616 | 0.22654 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28861 | 0.29561 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28861 | 0.29561 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28861 | 0.29561 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28861 | 0.29561 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.33138 | 0.34620 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.25330 | 0.25524 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28861 | 0.29561 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28861 | 0.29561 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28944 | 0.29076 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.23361 | 0.53944 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28861 | 0.29561 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28861 | 0.29561 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.01267 | -0.00936 |
| 3 | backward_elimination | 8 | paired | +0.00175 | +0.00468 |
| 3 | best_party | 8 | paired | -0.01267 | -0.00936 |
| 3 | cost_aware | 8 | paired | -0.01267 | -0.00936 |
| 3 | diversity_selection | 8 | paired | +0.00175 | +0.00468 |
| 3 | dynamic_selection | 8 | paired | +0.04954 | +0.04655 |
| 3 | equal_weights | 8 | paired | +0.00175 | +0.00468 |
| 3 | exhaustive_selection | 8 | paired | +0.00175 | +0.00468 |
| 3 | forward_selection | 8 | paired | +0.00175 | +0.00468 |
| 3 | learned_weights | 8 | paired | -0.03600 | -0.03177 |
| 3 | stacking | 8 | paired | +0.03032 | +0.33460 |
| 3 | threshold | 8 | paired | +0.00175 | +0.00468 |
| 3 | top_k | 8 | paired | +0.00175 | +0.00468 |
| 4 | – | 5 | paired | +0.01351 | +0.00844 |
| 6 | – | 1 | paired | +0.04441 | +0.05270 |
| 7 | backward_elimination | 5 | paired | +0.01351 | +0.00844 |
| 7 | best_party | 5 | paired | +0.01351 | +0.00844 |
| 7 | cost_aware | 5 | paired | +0.01351 | +0.00844 |
| 7 | diversity_selection | 5 | paired | +0.00051 | +0.00345 |
| 7 | dynamic_selection | 5 | paired | +0.05402 | +0.04881 |
| 7 | equal_weights | 5 | paired | +0.00051 | +0.00345 |
| 7 | exhaustive_selection | 5 | paired | +0.01351 | +0.00844 |
| 7 | forward_selection | 5 | paired | +0.01351 | +0.00844 |
| 7 | learned_weights | 5 | paired | +0.01242 | +0.00760 |
| 7 | stacking | 5 | paired | +0.02203 | +0.32516 |
| 7 | threshold | 5 | paired | +0.01351 | +0.00844 |
| 7 | top_k | 5 | paired | +0.01351 | +0.00844 |
| 9 | backward_elimination | 1 | paired | +0.04441 | +0.05270 |
| 9 | best_party | 1 | paired | +0.04441 | +0.05270 |
| 9 | cost_aware | 1 | paired | +0.04441 | +0.05270 |
| 9 | diversity_selection | 1 | paired | +0.04441 | +0.05270 |
| 9 | dynamic_selection | 1 | paired | +0.08719 | +0.10330 |
| 9 | equal_weights | 1 | paired | +0.00910 | +0.01233 |
| 9 | exhaustive_selection | 1 | paired | +0.04441 | +0.05270 |
| 9 | forward_selection | 1 | paired | +0.04441 | +0.05270 |
| 9 | learned_weights | 1 | paired | +0.04524 | +0.04786 |
| 9 | stacking | 1 | paired | -0.01059 | +0.29654 |
| 9 | threshold | 1 | paired | +0.04441 | +0.05270 |
| 9 | top_k | 1 | paired | +0.04441 | +0.05270 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01989 | +0.02194 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01989 | +0.02194 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01556 | +0.02028 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01989 | +0.02194 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01509 | +0.01726 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01989 | +0.02194 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01392 | +0.31876 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00722 | +0.00789 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01509 | +0.01726 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.06358 | +0.06622 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00379 | +0.00682 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01989 | +0.02194 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01509 | +0.01726 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.8440 | 1.7161 | – | – | – |
| 2 | – | – | 0.0509 | 0.7373 | – | 26083328 | – |
| 3 | – | – | 1.6735 | – | backward_elimination 1.4134, best_party 0.7058, cost_aware 0.6944, diversity_selection 1.6201, dynamic_selection 1.5140, equal_weights 1.5705, exhaustive_selection 1.6528, forward_selection 1.5488, learned_weights 1.5434, stacking 1.6241, threshold 1.3243, top_k 1.5898 | 96129024 | – |
| 4 | – | – | 0.0672 | 0.9395 | – | 26537984 | – |
| 5 | – | – | 5.0582 | 1.1206 | – | – | – |
| 6 | – | – | 0.0788 | 0.9892 | – | 25210880 | – |
| 7 | – | – | 1.5777 | – | backward_elimination 0.8379, best_party 0.9061, cost_aware 0.8539, diversity_selection 1.7340, dynamic_selection 1.7021, equal_weights 1.5589, exhaustive_selection 0.7391, forward_selection 0.8004, learned_weights 1.6285, stacking 1.5127, threshold 0.7630, top_k 0.8242 | 92708864 | – |
| 8 | – | – | 4.6310 | 1.1502 | – | – | – |
| 9 | – | – | 2.2762 | – | backward_elimination 0.8175, best_party 0.7441, cost_aware 0.7819, diversity_selection 0.6718, dynamic_selection 1.7079, equal_weights 1.5056, exhaustive_selection 0.7098, forward_selection 0.7976, learned_weights 1.5144, stacking 1.4352, threshold 0.6854, top_k 0.6788 | 97624064 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
