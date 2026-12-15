# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.52395 | 0.97676 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57026 | 0.98775 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57026 | 0.98775 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57026 | 0.98775 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57410 | 0.98880 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57266 | 0.99336 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55595 | 0.98669 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57026 | 0.98775 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57026 | 0.98775 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55899 | 0.98927 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55595 | 0.98669 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57026 | 0.98775 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56766 | 0.98948 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56766 | 0.98948 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56766 | 0.98948 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56766 | 0.98948 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59962 | 0.99445 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55458 | 0.98636 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56766 | 0.98948 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56766 | 0.98948 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57165 | 0.98973 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55458 | 0.98636 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56766 | 0.98948 |
| 4 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 5 | credit-card-fraud | naive_bayes | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53590 | 0.98169 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56409 | 0.98778 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56798 | 0.98811 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56798 | 0.98811 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56798 | 0.98811 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61960 | 0.99526 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56409 | 0.98778 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56798 | 0.98811 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56798 | 0.98811 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56552 | 0.98785 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56409 | 0.98778 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56798 | 0.98811 |
| 7 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 8 | credit-card-fraud | naive_bayes | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57026 | 0.98775 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.01653 | -0.00233 |
| 2 | backward_elimination | 4 | paired | +0.02979 | +0.00865 |
| 2 | best_party | 4 | paired | +0.02979 | +0.00865 |
| 2 | cost_aware | 4 | paired | +0.02979 | +0.00865 |
| 2 | diversity_selection | 4 | paired | +0.03363 | +0.00971 |
| 2 | dynamic_selection | 4 | paired | +0.03218 | +0.01427 |
| 2 | equal_weights | 4 | paired | +0.01547 | +0.00760 |
| 2 | exhaustive_selection | 4 | paired | +0.02979 | +0.00865 |
| 2 | forward_selection | 4 | paired | +0.02979 | +0.00865 |
| 2 | learned_weights | 4 | paired | +0.01852 | +0.01018 |
| 2 | stacking | 4 | paired | -0.04081 | +0.01959 |
| 2 | threshold | 4 | paired | +0.01547 | +0.00760 |
| 2 | top_k | 4 | paired | +0.02979 | +0.00865 |
| 3 | backward_elimination | 7 | paired | +0.02718 | +0.01039 |
| 3 | best_party | 7 | paired | +0.02718 | +0.01039 |
| 3 | cost_aware | 7 | paired | +0.02718 | +0.01039 |
| 3 | diversity_selection | 7 | paired | +0.02718 | +0.01039 |
| 3 | dynamic_selection | 7 | paired | +0.05914 | +0.01536 |
| 3 | equal_weights | 7 | paired | +0.01411 | +0.00727 |
| 3 | exhaustive_selection | 7 | paired | +0.02718 | +0.01039 |
| 3 | forward_selection | 7 | paired | +0.02718 | +0.01039 |
| 3 | learned_weights | 7 | paired | +0.03117 | +0.01064 |
| 3 | stacking | 7 | paired | -0.04081 | +0.01959 |
| 3 | threshold | 7 | paired | +0.01411 | +0.00727 |
| 3 | top_k | 7 | paired | +0.02718 | +0.01039 |
| 5 | – | 9 | paired | -0.00457 | +0.00260 |
| 6 | backward_elimination | 9 | paired | +0.02361 | +0.00869 |
| 6 | best_party | 9 | paired | +0.02751 | +0.00902 |
| 6 | cost_aware | 9 | paired | +0.02751 | +0.00902 |
| 6 | diversity_selection | 9 | paired | +0.02751 | +0.00902 |
| 6 | dynamic_selection | 9 | paired | +0.07912 | +0.01617 |
| 6 | equal_weights | 9 | paired | +0.02361 | +0.00869 |
| 6 | exhaustive_selection | 9 | paired | +0.02751 | +0.00902 |
| 6 | forward_selection | 9 | paired | +0.02751 | +0.00902 |
| 6 | learned_weights | 9 | paired | +0.02504 | +0.00876 |
| 6 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 6 | threshold | 9 | paired | +0.02361 | +0.00869 |
| 6 | top_k | 9 | paired | +0.02751 | +0.00902 |
| 8 | – | 4 | paired | +0.02979 | +0.00865 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04081 | +0.01959 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01773 | +0.00785 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01773 | +0.00785 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02816 | +0.00936 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05681 | +0.01527 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00289 | +0.00297 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02816 | +0.00936 |
| naive_bayes | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02816 | +0.00936 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02816 | +0.00936 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02944 | +0.00971 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02686 | +0.00925 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02491 | +0.00986 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02816 | +0.00936 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0340 | 0.1993 | – | 7311360 | – |
| 2 | – | – | 0.8050 | – | backward_elimination 0.1015, best_party 0.1032, cost_aware 0.1022, diversity_selection 0.2124, dynamic_selection 0.2669, equal_weights 0.2544, exhaustive_selection 0.0921, forward_selection 0.1007, learned_weights 0.2874, stacking 0.3403, threshold 0.3652, top_k 0.0929 | 10301440 | – |
| 3 | – | – | 0.8346 | – | backward_elimination 0.1162, best_party 0.0981, cost_aware 0.0936, diversity_selection 0.0928, dynamic_selection 0.2782, equal_weights 0.3098, exhaustive_selection 0.0939, forward_selection 0.0936, learned_weights 0.3070, stacking 0.4032, threshold 0.3230, top_k 0.1022 | 10518528 | – |
| 4 | – | – | 0.7078 | 0.2508 | – | – | – |
| 5 | – | – | 0.0360 | 0.1799 | – | 8458240 | – |
| 6 | – | – | 0.7800 | – | backward_elimination 0.4027, best_party 0.1087, cost_aware 0.1112, diversity_selection 0.1166, dynamic_selection 0.2857, equal_weights 0.3121, exhaustive_selection 0.1320, forward_selection 0.1080, learned_weights 0.3399, stacking 0.4103, threshold 0.3111, top_k 0.1202 | 11612160 | – |
| 7 | – | – | 1.0343 | 0.3360 | – | – | – |
| 8 | – | – | 0.0335 | 0.1795 | – | 8171520 | – |
| 9 | – | – | 0.7291 | 0.2423 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
