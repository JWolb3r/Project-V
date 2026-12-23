# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47026 | 0.53846 |
| 2 | otto-group | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47026 | 0.53846 |
| 2 | otto-group | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47026 | 0.53846 |
| 2 | otto-group | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47026 | 0.53846 |
| 2 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.50760 | 0.63235 |
| 2 | otto-group | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.45977 | 0.51382 |
| 2 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47026 | 0.53846 |
| 2 | otto-group | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47026 | 0.53846 |
| 2 | otto-group | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47354 | 0.54363 |
| 2 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51637 | 0.66128 |
| 2 | otto-group | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47026 | 0.53846 |
| 2 | otto-group | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47026 | 0.53846 |
| 3 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 4 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 5 | otto-group | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40692 | 0.44207 |
| 6 | otto-group | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49110 | 0.56820 |
| 6 | otto-group | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.46148 | 0.53232 |
| 6 | otto-group | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.46148 | 0.53232 |
| 6 | otto-group | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49110 | 0.56820 |
| 6 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.50393 | 0.63615 |
| 6 | otto-group | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49110 | 0.56820 |
| 6 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49110 | 0.56820 |
| 6 | otto-group | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49110 | 0.56820 |
| 6 | otto-group | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47161 | 0.54921 |
| 6 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51072 | 0.66144 |
| 6 | otto-group | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49110 | 0.56820 |
| 6 | otto-group | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49110 | 0.56820 |
| 7 | otto-group | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.39605 | 0.48319 |
| 8 | otto-group | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.44094 | 0.53814 |
| 9 | otto-group | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47825 | 0.57612 |
| 9 | otto-group | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47825 | 0.57612 |
| 9 | otto-group | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47825 | 0.57612 |
| 9 | otto-group | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.46755 | 0.51349 |
| 9 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51683 | 0.64140 |
| 9 | otto-group | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.46755 | 0.51349 |
| 9 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47825 | 0.57612 |
| 9 | otto-group | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47825 | 0.57612 |
| 9 | otto-group | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48630 | 0.58282 |
| 9 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52334 | 0.66524 |
| 9 | otto-group | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47825 | 0.57612 |
| 9 | otto-group | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47825 | 0.57612 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.06204 | -0.07458 |
| 2 | best_party | 1 | paired | -0.06204 | -0.07458 |
| 2 | cost_aware | 1 | paired | -0.06204 | -0.07458 |
| 2 | diversity_selection | 1 | paired | -0.06204 | -0.07458 |
| 2 | dynamic_selection | 1 | paired | -0.02469 | +0.01931 |
| 2 | equal_weights | 1 | paired | -0.07252 | -0.09922 |
| 2 | exhaustive_selection | 1 | paired | -0.06204 | -0.07458 |
| 2 | forward_selection | 1 | paired | -0.06204 | -0.07458 |
| 2 | learned_weights | 1 | paired | -0.05875 | -0.06941 |
| 2 | stacking | 1 | paired | -0.01592 | +0.04824 |
| 2 | threshold | 1 | paired | -0.06204 | -0.07458 |
| 2 | top_k | 1 | paired | -0.06204 | -0.07458 |
| 5 | – | 4 | paired | -0.13140 | -0.17510 |
| 6 | backward_elimination | 3 | paired | -0.03988 | -0.04533 |
| 6 | best_party | 3 | paired | -0.06951 | -0.08121 |
| 6 | cost_aware | 3 | paired | -0.06951 | -0.08121 |
| 6 | diversity_selection | 3 | paired | -0.03988 | -0.04533 |
| 6 | dynamic_selection | 3 | paired | -0.02705 | +0.02262 |
| 6 | equal_weights | 3 | paired | -0.03988 | -0.04533 |
| 6 | exhaustive_selection | 3 | paired | -0.03988 | -0.04533 |
| 6 | forward_selection | 3 | paired | -0.03988 | -0.04533 |
| 6 | learned_weights | 3 | paired | -0.05937 | -0.06432 |
| 6 | stacking | 3 | paired | -0.02026 | +0.04792 |
| 6 | threshold | 3 | paired | -0.03988 | -0.04533 |
| 6 | top_k | 3 | paired | -0.03988 | -0.04533 |
| 7 | – | 1 | paired | -0.13624 | -0.12985 |
| 8 | – | 3 | paired | -0.09004 | -0.07539 |
| 9 | backward_elimination | 4 | paired | -0.06007 | -0.04105 |
| 9 | best_party | 4 | paired | -0.06007 | -0.04105 |
| 9 | cost_aware | 4 | paired | -0.06007 | -0.04105 |
| 9 | diversity_selection | 4 | paired | -0.07077 | -0.10367 |
| 9 | dynamic_selection | 4 | paired | -0.02149 | +0.02424 |
| 9 | equal_weights | 4 | paired | -0.07077 | -0.10367 |
| 9 | exhaustive_selection | 4 | paired | -0.06007 | -0.04105 |
| 9 | forward_selection | 4 | paired | -0.06007 | -0.04105 |
| 9 | learned_weights | 4 | paired | -0.05201 | -0.03434 |
| 9 | stacking | 4 | paired | -0.01498 | +0.04808 |
| 9 | threshold | 4 | paired | -0.06007 | -0.04105 |
| 9 | top_k | 4 | paired | -0.06007 | -0.04105 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.06106 | -0.08274 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05756 | -0.07453 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05671 | -0.05602 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02441 | +0.02206 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.06387 | -0.06561 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05399 | -0.05365 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05399 | -0.05365 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05399 | -0.05365 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.11923 | -0.12678 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05399 | -0.05365 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05399 | -0.05365 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.06387 | -0.06561 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01705 | +0.04808 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4729 | 0.4017 | – | – | – |
| 2 | – | – | 0.4160 | – | backward_elimination 0.1541, best_party 0.1548, cost_aware 0.1306, diversity_selection 0.1369, dynamic_selection 0.2736, equal_weights 0.3111, exhaustive_selection 0.1231, forward_selection 0.1429, learned_weights 0.2977, stacking 0.3120, threshold 0.1908, top_k 0.1561 | 11444224 | – |
| 3 | – | – | 0.5746 | 0.3428 | – | – | – |
| 4 | – | – | 0.4732 | 0.3405 | – | – | – |
| 5 | – | – | 0.0254 | 0.2547 | – | 1605632 | – |
| 6 | – | – | 0.3246 | – | backward_elimination 0.4618, best_party 0.1127, cost_aware 0.1272, diversity_selection 0.2943, dynamic_selection 0.2884, equal_weights 0.3215, exhaustive_selection 0.2967, forward_selection 0.3263, learned_weights 0.3629, stacking 0.3122, threshold 0.3105, top_k 0.2944 | 13688832 | – |
| 7 | – | – | 0.0425 | 0.2176 | – | 3616768 | – |
| 8 | – | – | 0.0378 | 0.1765 | – | 3526656 | – |
| 9 | – | – | 0.4463 | – | backward_elimination 0.2267, best_party 0.1346, cost_aware 0.1560, diversity_selection 0.2884, dynamic_selection 0.3291, equal_weights 0.3676, exhaustive_selection 0.1370, forward_selection 0.1613, learned_weights 0.2964, stacking 0.3371, threshold 0.1393, top_k 0.1414 | 11997184 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
