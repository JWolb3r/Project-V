# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50784 | 0.58613 |
| 3 | otto-group | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50784 | 0.58613 |
| 3 | otto-group | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50784 | 0.58613 |
| 3 | otto-group | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50784 | 0.58613 |
| 3 | otto-group | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50784 | 0.58613 |
| 3 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.51020 | 0.63421 |
| 3 | otto-group | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47088 | 0.51761 |
| 3 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50784 | 0.58613 |
| 3 | otto-group | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50784 | 0.58613 |
| 3 | otto-group | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.51295 | 0.59219 |
| 3 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.52550 | 0.66411 |
| 3 | otto-group | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50784 | 0.58613 |
| 3 | otto-group | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50784 | 0.58613 |
| 4 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 5 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 6 | otto-group | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.46758 | 0.57272 |
| 6 | otto-group | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.46758 | 0.57272 |
| 6 | otto-group | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.46758 | 0.57272 |
| 6 | otto-group | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47342 | 0.53757 |
| 6 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50723 | 0.63559 |
| 6 | otto-group | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47342 | 0.53757 |
| 6 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.46758 | 0.57272 |
| 6 | otto-group | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.46758 | 0.57272 |
| 6 | otto-group | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47203 | 0.57644 |
| 6 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.53328 | 0.66290 |
| 6 | otto-group | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.46758 | 0.57272 |
| 6 | otto-group | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.46758 | 0.57272 |
| 7 | otto-group | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.46758 | 0.57272 |
| 8 | otto-group | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49138 | 0.58848 |
| 9 | otto-group | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49138 | 0.58848 |
| 9 | otto-group | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49138 | 0.58848 |
| 9 | otto-group | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49138 | 0.58848 |
| 9 | otto-group | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49138 | 0.58848 |
| 9 | otto-group | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.52450 | 0.64665 |
| 9 | otto-group | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.46392 | 0.51963 |
| 9 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49138 | 0.58848 |
| 9 | otto-group | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49138 | 0.58848 |
| 9 | otto-group | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49379 | 0.59058 |
| 9 | otto-group | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.52209 | 0.66613 |
| 9 | otto-group | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49138 | 0.58848 |
| 9 | otto-group | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49138 | 0.58848 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.03047 | -0.03103 |
| 3 | backward_elimination | 5 | paired | -0.03047 | -0.03103 |
| 3 | best_party | 5 | paired | -0.03047 | -0.03103 |
| 3 | cost_aware | 5 | paired | -0.03047 | -0.03103 |
| 3 | diversity_selection | 5 | paired | -0.03047 | -0.03103 |
| 3 | dynamic_selection | 5 | paired | -0.02811 | +0.01705 |
| 3 | equal_weights | 5 | paired | -0.06743 | -0.09955 |
| 3 | exhaustive_selection | 5 | paired | -0.03047 | -0.03103 |
| 3 | forward_selection | 5 | paired | -0.03047 | -0.03103 |
| 3 | learned_weights | 5 | paired | -0.02536 | -0.02497 |
| 3 | stacking | 5 | paired | -0.01281 | +0.04695 |
| 3 | threshold | 5 | paired | -0.03047 | -0.03103 |
| 3 | top_k | 5 | paired | -0.03047 | -0.03103 |
| 6 | backward_elimination | 1 | paired | -0.06471 | -0.04032 |
| 6 | best_party | 1 | paired | -0.06471 | -0.04032 |
| 6 | cost_aware | 1 | paired | -0.06471 | -0.04032 |
| 6 | diversity_selection | 1 | paired | -0.05887 | -0.07547 |
| 6 | dynamic_selection | 1 | paired | -0.02507 | +0.02254 |
| 6 | equal_weights | 1 | paired | -0.05887 | -0.07547 |
| 6 | exhaustive_selection | 1 | paired | -0.06471 | -0.04032 |
| 6 | forward_selection | 1 | paired | -0.06471 | -0.04032 |
| 6 | learned_weights | 1 | paired | -0.06027 | -0.03660 |
| 6 | stacking | 1 | paired | +0.00099 | +0.04985 |
| 6 | threshold | 1 | paired | -0.06471 | -0.04032 |
| 6 | top_k | 1 | paired | -0.06471 | -0.04032 |
| 7 | – | 1 | paired | -0.06471 | -0.04032 |
| 8 | – | 4 | paired | -0.03960 | -0.02505 |
| 9 | backward_elimination | 4 | paired | -0.03960 | -0.02505 |
| 9 | best_party | 4 | paired | -0.03960 | -0.02505 |
| 9 | cost_aware | 4 | paired | -0.03960 | -0.02505 |
| 9 | diversity_selection | 4 | paired | -0.03960 | -0.02505 |
| 9 | dynamic_selection | 4 | paired | -0.00648 | +0.03313 |
| 9 | equal_weights | 4 | paired | -0.06706 | -0.09389 |
| 9 | exhaustive_selection | 4 | paired | -0.03960 | -0.02505 |
| 9 | forward_selection | 4 | paired | -0.03960 | -0.02505 |
| 9 | learned_weights | 4 | paired | -0.03719 | -0.02295 |
| 9 | stacking | 4 | paired | -0.00889 | +0.05260 |
| 9 | threshold | 4 | paired | -0.03960 | -0.02505 |
| 9 | top_k | 4 | paired | -0.03960 | -0.02505 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00691 | +0.04980 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04094 | -0.02817 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04493 | -0.03213 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01988 | +0.02424 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04493 | -0.03213 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04493 | -0.03213 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04493 | -0.03213 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04493 | -0.03213 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04493 | -0.03213 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04298 | -0.04385 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04493 | -0.03213 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06445 | -0.08964 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04493 | -0.03213 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4949 | 0.4157 | – | – | – |
| 2 | – | – | 0.0402 | 0.2261 | – | 1761280 | – |
| 3 | – | – | 0.4530 | – | backward_elimination 0.1734, best_party 0.1894, cost_aware 0.1604, diversity_selection 0.1138, dynamic_selection 0.3425, equal_weights 0.4065, exhaustive_selection 0.1650, forward_selection 0.1247, learned_weights 0.3288, stacking 0.3538, threshold 0.1756, top_k 0.1529 | 11599872 | – |
| 4 | – | – | 0.4553 | 0.2976 | – | – | – |
| 5 | – | – | 0.6575 | 0.4388 | – | – | – |
| 6 | – | – | 0.4124 | – | backward_elimination 0.1741, best_party 0.1502, cost_aware 0.1321, diversity_selection 0.2725, dynamic_selection 0.2696, equal_weights 0.2721, exhaustive_selection 0.1543, forward_selection 0.1402, learned_weights 0.3786, stacking 0.3457, threshold 0.1507, top_k 0.1420 | 11825152 | – |
| 7 | – | – | 0.0379 | 0.2246 | – | 2752512 | – |
| 8 | – | – | 0.0421 | 0.1918 | – | 3461120 | – |
| 9 | – | – | 0.3768 | – | backward_elimination 0.1932, best_party 0.1470, cost_aware 0.1556, diversity_selection 0.2362, dynamic_selection 0.3406, equal_weights 0.3279, exhaustive_selection 0.1489, forward_selection 0.1471, learned_weights 0.4355, stacking 0.3907, threshold 0.1385, top_k 0.1497 | 13094912 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
