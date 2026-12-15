# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64818 | 0.99538 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64818 | 0.99538 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64818 | 0.99538 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64818 | 0.99538 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.52538 | 0.99682 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.57343 | 0.98962 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64818 | 0.99538 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64818 | 0.99538 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64818 | 0.99538 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64818 | 0.99538 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64818 | 0.99538 |
| 2 | credit-card-fraud | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58140 | 0.98991 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.57473 | 0.98854 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.57473 | 0.98854 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.57473 | 0.98854 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.57473 | 0.98854 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.57644 | 0.99373 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.56236 | 0.98854 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.57473 | 0.98854 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.57473 | 0.98854 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.56646 | 0.98845 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.56236 | 0.98854 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.57473 | 0.98854 |
| 4 | credit-card-fraud | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55524 | 0.98578 |
| 5 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58660 | 0.99075 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58660 | 0.99075 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58660 | 0.99075 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58660 | 0.99075 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.52489 | 0.99614 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.56761 | 0.98804 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58660 | 0.99075 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58660 | 0.99075 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58835 | 0.99096 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81762 | 0.99917 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.57895 | 0.98955 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58660 | 0.99075 |
| 7 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 8 | credit-card-fraud | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.57473 | 0.98854 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.10770 | +0.01629 |
| 1 | best_party | 7 | paired | +0.10770 | +0.01629 |
| 1 | cost_aware | 7 | paired | +0.10770 | +0.01629 |
| 1 | diversity_selection | 7 | paired | +0.10770 | +0.01629 |
| 1 | dynamic_selection | 7 | paired | -0.01510 | +0.01773 |
| 1 | equal_weights | 7 | paired | +0.03295 | +0.01053 |
| 1 | exhaustive_selection | 7 | paired | +0.10770 | +0.01629 |
| 1 | forward_selection | 7 | paired | +0.10770 | +0.01629 |
| 1 | learned_weights | 7 | paired | +0.10770 | +0.01629 |
| 1 | stacking | 7 | paired | -0.04081 | +0.01959 |
| 1 | threshold | 7 | paired | +0.10770 | +0.01629 |
| 1 | top_k | 7 | paired | +0.10770 | +0.01629 |
| 2 | – | 5 | paired | +0.04092 | +0.01081 |
| 3 | backward_elimination | 9 | paired | +0.03426 | +0.00944 |
| 3 | best_party | 9 | paired | +0.03426 | +0.00944 |
| 3 | cost_aware | 9 | paired | +0.03426 | +0.00944 |
| 3 | diversity_selection | 9 | paired | +0.03426 | +0.00944 |
| 3 | dynamic_selection | 9 | paired | +0.03596 | +0.01464 |
| 3 | equal_weights | 9 | paired | +0.02188 | +0.00944 |
| 3 | exhaustive_selection | 9 | paired | +0.03426 | +0.00944 |
| 3 | forward_selection | 9 | paired | +0.03426 | +0.00944 |
| 3 | learned_weights | 9 | paired | +0.02599 | +0.00936 |
| 3 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 3 | threshold | 9 | paired | +0.02188 | +0.00944 |
| 3 | top_k | 9 | paired | +0.03426 | +0.00944 |
| 4 | – | 7 | paired | +0.01476 | +0.00669 |
| 6 | backward_elimination | 5 | paired | +0.04612 | +0.01166 |
| 6 | best_party | 5 | paired | +0.04612 | +0.01166 |
| 6 | cost_aware | 5 | paired | +0.04612 | +0.01166 |
| 6 | diversity_selection | 5 | paired | +0.04612 | +0.01166 |
| 6 | dynamic_selection | 5 | paired | -0.01558 | +0.01705 |
| 6 | equal_weights | 5 | paired | +0.02713 | +0.00895 |
| 6 | exhaustive_selection | 5 | paired | +0.04612 | +0.01166 |
| 6 | forward_selection | 5 | paired | +0.04612 | +0.01166 |
| 6 | learned_weights | 5 | paired | +0.04787 | +0.01187 |
| 6 | stacking | 5 | paired | +0.27714 | +0.02008 |
| 6 | threshold | 5 | paired | +0.03847 | +0.01046 |
| 6 | top_k | 5 | paired | +0.04612 | +0.01166 |
| 8 | – | 9 | paired | +0.03426 | +0.00944 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06269 | +0.01246 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06052 | +0.01251 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02998 | +0.00898 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00176 | +0.01647 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06269 | +0.01246 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05602 | +0.01207 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06269 | +0.01246 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06269 | +0.01246 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02732 | +0.00964 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06269 | +0.01246 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06269 | +0.01246 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06269 | +0.01246 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06518 | +0.01976 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7812 | – | backward_elimination 0.0943, best_party 0.1296, cost_aware 0.0940, diversity_selection 0.1212, dynamic_selection 0.2877, equal_weights 0.4028, exhaustive_selection 0.0993, forward_selection 0.1019, learned_weights 0.3104, stacking 0.3562, threshold 0.1168, top_k 0.0962 | 10215424 | – |
| 2 | – | – | 0.0353 | 0.1891 | – | 10784768 | – |
| 3 | – | – | 0.7157 | – | backward_elimination 0.0927, best_party 0.1167, cost_aware 0.1264, diversity_selection 0.1097, dynamic_selection 0.4267, equal_weights 0.3217, exhaustive_selection 0.1192, forward_selection 0.1034, learned_weights 0.3260, stacking 0.3722, threshold 0.3806, top_k 0.0961 | 11186176 | – |
| 4 | – | – | 0.0367 | 0.2110 | – | 10121216 | – |
| 5 | – | – | 0.8427 | 0.3106 | – | – | – |
| 6 | – | – | 0.7341 | – | backward_elimination 0.1226, best_party 0.0960, cost_aware 0.1078, diversity_selection 0.1285, dynamic_selection 0.3621, equal_weights 0.4936, exhaustive_selection 0.1485, forward_selection 0.0915, learned_weights 0.2721, stacking 0.3775, threshold 0.2241, top_k 0.1277 | 11071488 | – |
| 7 | – | – | 0.8764 | 0.3029 | – | – | – |
| 8 | – | – | 0.0397 | 0.1832 | – | 10973184 | – |
| 9 | – | – | 0.7419 | 0.2928 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
