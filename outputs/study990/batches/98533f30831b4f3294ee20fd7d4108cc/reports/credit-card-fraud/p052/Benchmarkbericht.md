# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.63125 | 0.99619 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.63125 | 0.99619 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.63125 | 0.99619 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.63125 | 0.99619 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57357 | 0.99798 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57646 | 0.99263 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.63125 | 0.99619 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.63125 | 0.99619 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.63373 | 0.99619 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61037 | 0.99284 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.63125 | 0.99619 |
| 2 | credit-card-fraud | naive_bayes | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.55846 | 0.98587 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68224 | 0.99726 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68224 | 0.99726 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68224 | 0.99726 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68224 | 0.99726 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56207 | 0.99828 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57630 | 0.99224 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68224 | 0.99726 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68224 | 0.99726 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68606 | 0.99735 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71400 | 0.99888 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68224 | 0.99726 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68224 | 0.99726 |
| 4 | credit-card-fraud | naive_bayes | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51370 | 0.98230 |
| 5 | credit-card-fraud | naive_bayes | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58024 | 0.98957 |
| 6 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 7 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58024 | 0.98957 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58024 | 0.98957 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58024 | 0.98957 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57837 | 0.98999 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57866 | 0.99758 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56225 | 0.99099 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58024 | 0.98957 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58024 | 0.98957 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.55777 | 0.99075 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56225 | 0.99099 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58024 | 0.98957 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.09077 | +0.01710 |
| 1 | best_party | 9 | paired | +0.09077 | +0.01710 |
| 1 | cost_aware | 9 | paired | +0.09077 | +0.01710 |
| 1 | diversity_selection | 9 | paired | +0.09077 | +0.01710 |
| 1 | dynamic_selection | 9 | paired | +0.03309 | +0.01889 |
| 1 | equal_weights | 9 | paired | +0.03598 | +0.01354 |
| 1 | exhaustive_selection | 9 | paired | +0.09077 | +0.01710 |
| 1 | forward_selection | 9 | paired | +0.09077 | +0.01710 |
| 1 | learned_weights | 9 | paired | +0.09325 | +0.01710 |
| 1 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 1 | threshold | 9 | paired | +0.06989 | +0.01375 |
| 1 | top_k | 9 | paired | +0.09077 | +0.01710 |
| 2 | – | 6 | paired | +0.01798 | +0.00678 |
| 3 | backward_elimination | 6 | paired | +0.14176 | +0.01817 |
| 3 | best_party | 6 | paired | +0.14176 | +0.01817 |
| 3 | cost_aware | 6 | paired | +0.14176 | +0.01817 |
| 3 | diversity_selection | 6 | paired | +0.14176 | +0.01817 |
| 3 | dynamic_selection | 6 | paired | +0.02159 | +0.01919 |
| 3 | equal_weights | 6 | paired | +0.03582 | +0.01315 |
| 3 | exhaustive_selection | 6 | paired | +0.14176 | +0.01817 |
| 3 | forward_selection | 6 | paired | +0.14176 | +0.01817 |
| 3 | learned_weights | 6 | paired | +0.14558 | +0.01826 |
| 3 | stacking | 6 | paired | +0.17353 | +0.01979 |
| 3 | threshold | 6 | paired | +0.14176 | +0.01817 |
| 3 | top_k | 6 | paired | +0.14176 | +0.01817 |
| 4 | – | 9 | paired | -0.02678 | +0.00321 |
| 5 | – | 7 | paired | +0.03976 | +0.01048 |
| 8 | backward_elimination | 7 | paired | +0.03976 | +0.01048 |
| 8 | best_party | 7 | paired | +0.03976 | +0.01048 |
| 8 | cost_aware | 7 | paired | +0.03976 | +0.01048 |
| 8 | diversity_selection | 7 | paired | +0.03789 | +0.01090 |
| 8 | dynamic_selection | 7 | paired | +0.03818 | +0.01849 |
| 8 | equal_weights | 7 | paired | +0.02177 | +0.01190 |
| 8 | exhaustive_selection | 7 | paired | +0.03976 | +0.01048 |
| 8 | forward_selection | 7 | paired | +0.03976 | +0.01048 |
| 8 | learned_weights | 7 | paired | +0.01730 | +0.01166 |
| 8 | stacking | 7 | paired | -0.04081 | +0.01959 |
| 8 | threshold | 7 | paired | +0.02177 | +0.01190 |
| 8 | top_k | 7 | paired | +0.03976 | +0.01048 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09077 | +0.01525 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09014 | +0.01539 |
| naive_bayes | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03064 | +0.01966 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03119 | +0.01286 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07781 | +0.01461 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09077 | +0.01525 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09077 | +0.01525 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08537 | +0.01567 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09077 | +0.01525 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03095 | +0.01885 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09077 | +0.01525 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01032 | +0.00682 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09077 | +0.01525 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3067 | – | backward_elimination 0.0915, best_party 0.1271, cost_aware 0.0756, diversity_selection 0.0871, dynamic_selection 0.4564, equal_weights 0.4711, exhaustive_selection 0.0742, forward_selection 0.0864, learned_weights 0.4784, stacking 0.4530, threshold 0.1732, top_k 0.0963 | 10567680 | – |
| 2 | – | – | 0.0686 | 0.1951 | – | 7639040 | – |
| 3 | – | – | 1.2809 | – | backward_elimination 0.0970, best_party 0.0886, cost_aware 0.1114, diversity_selection 0.0862, dynamic_selection 0.4661, equal_weights 0.5339, exhaustive_selection 0.0974, forward_selection 0.0745, learned_weights 0.4188, stacking 0.4082, threshold 0.0713, top_k 0.0952 | 10440704 | – |
| 4 | – | – | 0.0434 | 0.2430 | – | 9973760 | – |
| 5 | – | – | 0.0352 | 0.2159 | – | 7081984 | – |
| 6 | – | – | 0.8470 | 0.3556 | – | – | – |
| 7 | – | – | 0.8115 | 0.2979 | – | – | – |
| 8 | – | – | 1.2751 | – | backward_elimination 0.0841, best_party 0.1197, cost_aware 0.0759, diversity_selection 0.2431, dynamic_selection 0.4475, equal_weights 0.4169, exhaustive_selection 0.1402, forward_selection 0.0821, learned_weights 0.4019, stacking 0.4071, threshold 0.4546, top_k 0.0750 | 9232384 | – |
| 9 | – | – | 0.8693 | 0.3398 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
