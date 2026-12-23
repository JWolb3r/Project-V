# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 3 | otto-group | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.44094 | 0.53814 |
| 4 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 5 | otto-group | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.40692 | 0.44207 |
| 6 | otto-group | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47825 | 0.57612 |
| 6 | otto-group | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47825 | 0.57612 |
| 6 | otto-group | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47825 | 0.57612 |
| 6 | otto-group | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46755 | 0.51349 |
| 6 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51683 | 0.64140 |
| 6 | otto-group | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46755 | 0.51349 |
| 6 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47825 | 0.57612 |
| 6 | otto-group | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47825 | 0.57612 |
| 6 | otto-group | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48630 | 0.58282 |
| 6 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.52334 | 0.66524 |
| 6 | otto-group | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47825 | 0.57612 |
| 6 | otto-group | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47825 | 0.57612 |
| 7 | otto-group | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.39605 | 0.48319 |
| 8 | otto-group | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.49110 | 0.56820 |
| 8 | otto-group | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46148 | 0.53232 |
| 8 | otto-group | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46148 | 0.53232 |
| 8 | otto-group | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.49110 | 0.56820 |
| 8 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50393 | 0.63615 |
| 8 | otto-group | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.49110 | 0.56820 |
| 8 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.49110 | 0.56820 |
| 8 | otto-group | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.49110 | 0.56820 |
| 8 | otto-group | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47161 | 0.54921 |
| 8 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51072 | 0.66144 |
| 8 | otto-group | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.49110 | 0.56820 |
| 8 | otto-group | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.49110 | 0.56820 |
| 9 | otto-group | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47026 | 0.53846 |
| 9 | otto-group | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47026 | 0.53846 |
| 9 | otto-group | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47026 | 0.53846 |
| 9 | otto-group | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47026 | 0.53846 |
| 9 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.50760 | 0.63235 |
| 9 | otto-group | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.45977 | 0.51382 |
| 9 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47026 | 0.53846 |
| 9 | otto-group | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47026 | 0.53846 |
| 9 | otto-group | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47354 | 0.54363 |
| 9 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51637 | 0.66128 |
| 9 | otto-group | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47026 | 0.53846 |
| 9 | otto-group | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.47026 | 0.53846 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.09004 | -0.07539 |
| 5 | – | 4 | paired | -0.13140 | -0.17510 |
| 6 | backward_elimination | 4 | paired | -0.06007 | -0.04105 |
| 6 | best_party | 4 | paired | -0.06007 | -0.04105 |
| 6 | cost_aware | 4 | paired | -0.06007 | -0.04105 |
| 6 | diversity_selection | 4 | paired | -0.07077 | -0.10367 |
| 6 | dynamic_selection | 4 | paired | -0.02149 | +0.02424 |
| 6 | equal_weights | 4 | paired | -0.07077 | -0.10367 |
| 6 | exhaustive_selection | 4 | paired | -0.06007 | -0.04105 |
| 6 | forward_selection | 4 | paired | -0.06007 | -0.04105 |
| 6 | learned_weights | 4 | paired | -0.05201 | -0.03434 |
| 6 | stacking | 4 | paired | -0.01498 | +0.04808 |
| 6 | threshold | 4 | paired | -0.06007 | -0.04105 |
| 6 | top_k | 4 | paired | -0.06007 | -0.04105 |
| 7 | – | 1 | paired | -0.13624 | -0.12985 |
| 8 | backward_elimination | 2 | paired | -0.03988 | -0.04533 |
| 8 | best_party | 2 | paired | -0.06951 | -0.08121 |
| 8 | cost_aware | 2 | paired | -0.06951 | -0.08121 |
| 8 | diversity_selection | 2 | paired | -0.03988 | -0.04533 |
| 8 | dynamic_selection | 2 | paired | -0.02705 | +0.02262 |
| 8 | equal_weights | 2 | paired | -0.03988 | -0.04533 |
| 8 | exhaustive_selection | 2 | paired | -0.03988 | -0.04533 |
| 8 | forward_selection | 2 | paired | -0.03988 | -0.04533 |
| 8 | learned_weights | 2 | paired | -0.05937 | -0.06432 |
| 8 | stacking | 2 | paired | -0.02026 | +0.04792 |
| 8 | threshold | 2 | paired | -0.03988 | -0.04533 |
| 8 | top_k | 2 | paired | -0.03988 | -0.04533 |
| 9 | backward_elimination | 1 | paired | -0.06204 | -0.07458 |
| 9 | best_party | 1 | paired | -0.06204 | -0.07458 |
| 9 | cost_aware | 1 | paired | -0.06204 | -0.07458 |
| 9 | diversity_selection | 1 | paired | -0.06204 | -0.07458 |
| 9 | dynamic_selection | 1 | paired | -0.02469 | +0.01931 |
| 9 | equal_weights | 1 | paired | -0.07252 | -0.09922 |
| 9 | exhaustive_selection | 1 | paired | -0.06204 | -0.07458 |
| 9 | forward_selection | 1 | paired | -0.06204 | -0.07458 |
| 9 | learned_weights | 1 | paired | -0.05875 | -0.06941 |
| 9 | stacking | 1 | paired | -0.01592 | +0.04824 |
| 9 | threshold | 1 | paired | -0.06204 | -0.07458 |
| 9 | top_k | 1 | paired | -0.06204 | -0.07458 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06387 | -0.06561 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02441 | +0.02206 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05399 | -0.05365 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.11923 | -0.12678 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06106 | -0.08274 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05399 | -0.05365 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06387 | -0.06561 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05399 | -0.05365 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05756 | -0.07453 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01705 | +0.04808 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05671 | -0.05602 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05399 | -0.05365 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05399 | -0.05365 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5350 | 0.2591 | – | – | – |
| 2 | – | – | 0.4394 | 0.3582 | – | – | – |
| 3 | – | – | 0.0341 | 0.1667 | – | 4026368 | – |
| 4 | – | – | 0.5374 | 0.3175 | – | – | – |
| 5 | – | – | 0.0330 | 0.2090 | – | 1224704 | – |
| 6 | – | – | 0.3423 | – | backward_elimination 0.1731, best_party 0.1893, cost_aware 0.2018, diversity_selection 0.2955, dynamic_selection 0.2475, equal_weights 0.2715, exhaustive_selection 0.2049, forward_selection 0.2226, learned_weights 0.2689, stacking 0.2696, threshold 0.1597, top_k 0.1924 | 11096064 | – |
| 7 | – | – | 0.0325 | 0.2291 | – | 1064960 | – |
| 8 | – | – | 0.3217 | – | backward_elimination 0.2905, best_party 0.1549, cost_aware 0.1545, diversity_selection 0.4158, dynamic_selection 0.3449, equal_weights 0.3834, exhaustive_selection 0.2916, forward_selection 0.2578, learned_weights 0.3422, stacking 0.2659, threshold 0.2542, top_k 0.2657 | 13766656 | – |
| 9 | – | – | 0.3826 | – | backward_elimination 0.1433, best_party 0.1318, cost_aware 0.1441, diversity_selection 0.1275, dynamic_selection 0.3698, equal_weights 0.2786, exhaustive_selection 0.1374, forward_selection 0.1665, learned_weights 0.3436, stacking 0.4231, threshold 0.1200, top_k 0.1767 | 11567104 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
