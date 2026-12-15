# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59886 | 0.99249 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58184 | 0.98947 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58184 | 0.98947 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59886 | 0.99249 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.56066 | 0.99774 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.55836 | 0.99012 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59886 | 0.99249 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59886 | 0.99249 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58000 | 0.99387 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.55836 | 0.99012 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58184 | 0.98947 |
| 2 | credit-card-fraud | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58184 | 0.98947 |
| 3 | credit-card-fraud | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.54030 | 0.98411 |
| 4 | credit-card-fraud | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52929 | 0.98083 |
| 5 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60613 | 0.99273 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60841 | 0.99243 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60841 | 0.99243 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60613 | 0.99273 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.62877 | 0.99809 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.57249 | 0.99140 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60613 | 0.99273 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60613 | 0.99273 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60754 | 0.99433 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49967 | 0.99868 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.57249 | 0.99140 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60841 | 0.99243 |
| 7 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58254 | 0.99240 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59910 | 0.99442 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59910 | 0.99442 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59910 | 0.99442 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.62180 | 0.99740 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.56887 | 0.99131 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59910 | 0.99442 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59910 | 0.99442 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60120 | 0.99456 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58077 | 0.99152 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59910 | 0.99442 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.05838 | +0.01339 |
| 1 | best_party | 5 | paired | +0.04136 | +0.01038 |
| 1 | cost_aware | 5 | paired | +0.04136 | +0.01038 |
| 1 | diversity_selection | 5 | paired | +0.05838 | +0.01339 |
| 1 | dynamic_selection | 5 | paired | +0.02018 | +0.01864 |
| 1 | equal_weights | 5 | paired | +0.01788 | +0.01102 |
| 1 | exhaustive_selection | 5 | paired | +0.05838 | +0.01339 |
| 1 | forward_selection | 5 | paired | +0.05838 | +0.01339 |
| 1 | learned_weights | 5 | paired | +0.03952 | +0.01478 |
| 1 | stacking | 5 | paired | -0.04081 | +0.01959 |
| 1 | threshold | 5 | paired | +0.01788 | +0.01102 |
| 1 | top_k | 5 | paired | +0.04136 | +0.01038 |
| 2 | – | 5 | paired | +0.04136 | +0.01038 |
| 3 | – | 9 | paired | -0.00018 | +0.00502 |
| 4 | – | 7 | paired | -0.01119 | +0.00174 |
| 6 | backward_elimination | 7 | paired | +0.06565 | +0.01364 |
| 6 | best_party | 7 | paired | +0.06793 | +0.01334 |
| 6 | cost_aware | 7 | paired | +0.06793 | +0.01334 |
| 6 | diversity_selection | 7 | paired | +0.06565 | +0.01364 |
| 6 | dynamic_selection | 7 | paired | +0.08829 | +0.01900 |
| 6 | equal_weights | 7 | paired | +0.03201 | +0.01231 |
| 6 | exhaustive_selection | 7 | paired | +0.06565 | +0.01364 |
| 6 | forward_selection | 7 | paired | +0.06565 | +0.01364 |
| 6 | learned_weights | 7 | paired | +0.06706 | +0.01524 |
| 6 | stacking | 7 | paired | -0.04081 | +0.01959 |
| 6 | threshold | 7 | paired | +0.03201 | +0.01231 |
| 6 | top_k | 7 | paired | +0.06793 | +0.01334 |
| 8 | backward_elimination | 9 | paired | +0.04207 | +0.01331 |
| 8 | best_party | 9 | paired | +0.05862 | +0.01533 |
| 8 | cost_aware | 9 | paired | +0.05862 | +0.01533 |
| 8 | diversity_selection | 9 | paired | +0.05862 | +0.01533 |
| 8 | dynamic_selection | 9 | paired | +0.08132 | +0.01831 |
| 8 | equal_weights | 9 | paired | +0.02840 | +0.01222 |
| 8 | exhaustive_selection | 9 | paired | +0.05862 | +0.01533 |
| 8 | forward_selection | 9 | paired | +0.05862 | +0.01533 |
| 8 | learned_weights | 9 | paired | +0.06072 | +0.01547 |
| 8 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 8 | threshold | 9 | paired | +0.04029 | +0.01243 |
| 8 | top_k | 9 | paired | +0.05862 | +0.01533 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.06326 | +0.01865 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.05597 | +0.01301 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.06088 | +0.01412 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04081 | +0.01959 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01000 | +0.00571 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.05597 | +0.01301 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.06088 | +0.01412 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.03006 | +0.01192 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.05577 | +0.01516 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02610 | +0.01185 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.05597 | +0.01301 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.06088 | +0.01412 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.05537 | +0.01345 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3077 | – | backward_elimination 0.2145, best_party 0.0966, cost_aware 0.1255, diversity_selection 0.1740, dynamic_selection 0.4185, equal_weights 0.4218, exhaustive_selection 0.1869, forward_selection 0.2763, learned_weights 0.4655, stacking 0.4854, threshold 0.4989, top_k 0.0893 | 10641408 | – |
| 2 | – | – | 0.0432 | 0.2061 | – | 11005952 | – |
| 3 | – | – | 0.0437 | 0.2695 | – | 9580544 | – |
| 4 | – | – | 0.0370 | 0.2482 | – | 5890048 | – |
| 5 | – | – | 0.8440 | 0.4294 | – | – | – |
| 6 | – | – | 1.2470 | – | backward_elimination 0.1685, best_party 0.0871, cost_aware 0.1160, diversity_selection 0.2124, dynamic_selection 0.9002, equal_weights 0.7263, exhaustive_selection 0.2355, forward_selection 0.1978, learned_weights 0.5911, stacking 0.6673, threshold 0.7537, top_k 0.1060 | 9760768 | – |
| 7 | – | – | 0.7957 | 0.3636 | – | – | – |
| 8 | – | – | 1.3215 | – | backward_elimination 0.3393, best_party 0.1002, cost_aware 0.1878, diversity_selection 0.1477, dynamic_selection 0.6241, equal_weights 0.8563, exhaustive_selection 0.1381, forward_selection 0.1199, learned_weights 0.7276, stacking 0.7089, threshold 0.4496, top_k 0.1797 | 12431360 | – |
| 9 | – | – | 0.8054 | 0.2673 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
