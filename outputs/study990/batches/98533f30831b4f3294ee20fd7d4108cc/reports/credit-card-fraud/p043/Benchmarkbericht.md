# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57473 | 0.98854 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57473 | 0.98854 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57473 | 0.98854 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57473 | 0.98854 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57644 | 0.99373 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56236 | 0.98854 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57473 | 0.98854 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57473 | 0.98854 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56646 | 0.98845 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56236 | 0.98854 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57473 | 0.98854 |
| 2 | credit-card-fraud | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58140 | 0.98991 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58660 | 0.99075 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58660 | 0.99075 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58660 | 0.99075 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58660 | 0.99075 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52489 | 0.99614 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56761 | 0.98804 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58660 | 0.99075 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58660 | 0.99075 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58835 | 0.99096 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81762 | 0.99917 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57895 | 0.98955 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58660 | 0.99075 |
| 4 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 5 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 6 | credit-card-fraud | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55524 | 0.98578 |
| 7 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64818 | 0.99538 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64818 | 0.99538 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64818 | 0.99538 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64818 | 0.99538 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52538 | 0.99682 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57343 | 0.98962 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64818 | 0.99538 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64818 | 0.99538 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64818 | 0.99538 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64818 | 0.99538 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64818 | 0.99538 |
| 9 | credit-card-fraud | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57473 | 0.98854 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.03426 | +0.00944 |
| 1 | best_party | 7 | paired | +0.03426 | +0.00944 |
| 1 | cost_aware | 7 | paired | +0.03426 | +0.00944 |
| 1 | diversity_selection | 7 | paired | +0.03426 | +0.00944 |
| 1 | dynamic_selection | 7 | paired | +0.03596 | +0.01464 |
| 1 | equal_weights | 7 | paired | +0.02188 | +0.00944 |
| 1 | exhaustive_selection | 7 | paired | +0.03426 | +0.00944 |
| 1 | forward_selection | 7 | paired | +0.03426 | +0.00944 |
| 1 | learned_weights | 7 | paired | +0.02599 | +0.00936 |
| 1 | stacking | 7 | paired | -0.04081 | +0.01959 |
| 1 | threshold | 7 | paired | +0.02188 | +0.00944 |
| 1 | top_k | 7 | paired | +0.03426 | +0.00944 |
| 2 | – | 4 | paired | +0.04092 | +0.01081 |
| 3 | backward_elimination | 4 | paired | +0.04612 | +0.01166 |
| 3 | best_party | 4 | paired | +0.04612 | +0.01166 |
| 3 | cost_aware | 4 | paired | +0.04612 | +0.01166 |
| 3 | diversity_selection | 4 | paired | +0.04612 | +0.01166 |
| 3 | dynamic_selection | 4 | paired | -0.01558 | +0.01705 |
| 3 | equal_weights | 4 | paired | +0.02713 | +0.00895 |
| 3 | exhaustive_selection | 4 | paired | +0.04612 | +0.01166 |
| 3 | forward_selection | 4 | paired | +0.04612 | +0.01166 |
| 3 | learned_weights | 4 | paired | +0.04787 | +0.01187 |
| 3 | stacking | 4 | paired | +0.27714 | +0.02008 |
| 3 | threshold | 4 | paired | +0.03847 | +0.01046 |
| 3 | top_k | 4 | paired | +0.04612 | +0.01166 |
| 6 | – | 5 | paired | +0.01476 | +0.00669 |
| 8 | backward_elimination | 5 | paired | +0.10770 | +0.01629 |
| 8 | best_party | 5 | paired | +0.10770 | +0.01629 |
| 8 | cost_aware | 5 | paired | +0.10770 | +0.01629 |
| 8 | diversity_selection | 5 | paired | +0.10770 | +0.01629 |
| 8 | dynamic_selection | 5 | paired | -0.01510 | +0.01773 |
| 8 | equal_weights | 5 | paired | +0.03295 | +0.01053 |
| 8 | exhaustive_selection | 5 | paired | +0.10770 | +0.01629 |
| 8 | forward_selection | 5 | paired | +0.10770 | +0.01629 |
| 8 | learned_weights | 5 | paired | +0.10770 | +0.01629 |
| 8 | stacking | 5 | paired | -0.04081 | +0.01959 |
| 8 | threshold | 5 | paired | +0.10770 | +0.01629 |
| 8 | top_k | 5 | paired | +0.10770 | +0.01629 |
| 9 | – | 7 | paired | +0.03426 | +0.00944 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02732 | +0.00964 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.05602 | +0.01207 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06269 | +0.01246 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06052 | +0.01251 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00176 | +0.01647 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06269 | +0.01246 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06269 | +0.01246 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06269 | +0.01246 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02998 | +0.00898 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06269 | +0.01246 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06269 | +0.01246 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06518 | +0.01976 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06269 | +0.01246 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7616 | – | backward_elimination 0.0964, best_party 0.1131, cost_aware 0.1085, diversity_selection 0.1229, dynamic_selection 0.3478, equal_weights 0.3522, exhaustive_selection 0.0915, forward_selection 0.1290, learned_weights 0.2950, stacking 0.3010, threshold 0.3163, top_k 0.1123 | 10727424 | – |
| 2 | – | – | 0.0443 | 0.1946 | – | 9781248 | – |
| 3 | – | – | 1.1201 | – | backward_elimination 0.0779, best_party 0.1064, cost_aware 0.1052, diversity_selection 0.0998, dynamic_selection 0.3074, equal_weights 0.2964, exhaustive_selection 0.1009, forward_selection 0.0906, learned_weights 0.3660, stacking 0.3198, threshold 0.2083, top_k 0.0975 | 10256384 | – |
| 4 | – | – | 1.0202 | 0.4167 | – | – | – |
| 5 | – | – | 0.9315 | 0.3480 | – | – | – |
| 6 | – | – | 0.0923 | 0.2756 | – | 7516160 | – |
| 7 | – | – | 0.6610 | 0.2899 | – | – | – |
| 8 | – | – | 0.9026 | – | backward_elimination 0.1415, best_party 0.1044, cost_aware 0.0993, diversity_selection 0.1183, dynamic_selection 0.3247, equal_weights 0.3627, exhaustive_selection 0.1166, forward_selection 0.1075, learned_weights 0.3243, stacking 0.3685, threshold 0.1273, top_k 0.1214 | 10436608 | – |
| 9 | – | – | 0.0436 | 0.2346 | – | 12304384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
