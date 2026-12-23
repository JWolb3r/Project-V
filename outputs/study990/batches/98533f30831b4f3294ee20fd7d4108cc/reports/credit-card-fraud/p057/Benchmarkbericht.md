# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.54030 | 0.98411 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59886 | 0.99249 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58184 | 0.98947 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58184 | 0.98947 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59886 | 0.99249 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.56066 | 0.99774 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.55836 | 0.99012 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59886 | 0.99249 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59886 | 0.99249 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58000 | 0.99387 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49967 | 0.99868 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.55836 | 0.99012 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58184 | 0.98947 |
| 3 | credit-card-fraud | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52929 | 0.98083 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60613 | 0.99273 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60841 | 0.99243 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60841 | 0.99243 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60613 | 0.99273 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62877 | 0.99809 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57249 | 0.99140 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60613 | 0.99273 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60613 | 0.99273 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60754 | 0.99433 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49967 | 0.99868 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57249 | 0.99140 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60841 | 0.99243 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58254 | 0.99240 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59910 | 0.99442 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59910 | 0.99442 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59910 | 0.99442 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62180 | 0.99740 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.56887 | 0.99131 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59910 | 0.99442 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59910 | 0.99442 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60120 | 0.99456 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49967 | 0.99868 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58077 | 0.99152 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59910 | 0.99442 |
| 6 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 7 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 8 | credit-card-fraud | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58184 | 0.98947 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.00018 | +0.00502 |
| 2 | backward_elimination | 6 | paired | +0.05838 | +0.01339 |
| 2 | best_party | 6 | paired | +0.04136 | +0.01038 |
| 2 | cost_aware | 6 | paired | +0.04136 | +0.01038 |
| 2 | diversity_selection | 6 | paired | +0.05838 | +0.01339 |
| 2 | dynamic_selection | 6 | paired | +0.02018 | +0.01864 |
| 2 | equal_weights | 6 | paired | +0.01788 | +0.01102 |
| 2 | exhaustive_selection | 6 | paired | +0.05838 | +0.01339 |
| 2 | forward_selection | 6 | paired | +0.05838 | +0.01339 |
| 2 | learned_weights | 6 | paired | +0.03952 | +0.01478 |
| 2 | stacking | 6 | paired | -0.04081 | +0.01959 |
| 2 | threshold | 6 | paired | +0.01788 | +0.01102 |
| 2 | top_k | 6 | paired | +0.04136 | +0.01038 |
| 3 | – | 7 | paired | -0.01119 | +0.00174 |
| 4 | backward_elimination | 7 | paired | +0.06565 | +0.01364 |
| 4 | best_party | 7 | paired | +0.06793 | +0.01334 |
| 4 | cost_aware | 7 | paired | +0.06793 | +0.01334 |
| 4 | diversity_selection | 7 | paired | +0.06565 | +0.01364 |
| 4 | dynamic_selection | 7 | paired | +0.08829 | +0.01900 |
| 4 | equal_weights | 7 | paired | +0.03201 | +0.01231 |
| 4 | exhaustive_selection | 7 | paired | +0.06565 | +0.01364 |
| 4 | forward_selection | 7 | paired | +0.06565 | +0.01364 |
| 4 | learned_weights | 7 | paired | +0.06706 | +0.01524 |
| 4 | stacking | 7 | paired | -0.04081 | +0.01959 |
| 4 | threshold | 7 | paired | +0.03201 | +0.01231 |
| 4 | top_k | 7 | paired | +0.06793 | +0.01334 |
| 5 | backward_elimination | 9 | paired | +0.04207 | +0.01331 |
| 5 | best_party | 9 | paired | +0.05862 | +0.01533 |
| 5 | cost_aware | 9 | paired | +0.05862 | +0.01533 |
| 5 | diversity_selection | 9 | paired | +0.05862 | +0.01533 |
| 5 | dynamic_selection | 9 | paired | +0.08132 | +0.01831 |
| 5 | equal_weights | 9 | paired | +0.02840 | +0.01222 |
| 5 | exhaustive_selection | 9 | paired | +0.05862 | +0.01533 |
| 5 | forward_selection | 9 | paired | +0.05862 | +0.01533 |
| 5 | learned_weights | 9 | paired | +0.06072 | +0.01547 |
| 5 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 5 | threshold | 9 | paired | +0.04029 | +0.01243 |
| 5 | top_k | 9 | paired | +0.05862 | +0.01533 |
| 8 | – | 6 | paired | +0.04136 | +0.01038 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02610 | +0.01185 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.06326 | +0.01865 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01000 | +0.00571 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.06088 | +0.01412 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04081 | +0.01959 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.06088 | +0.01412 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.03006 | +0.01192 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.05577 | +0.01516 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.05597 | +0.01301 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.05597 | +0.01301 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.06088 | +0.01412 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.05597 | +0.01301 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.05537 | +0.01345 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0555 | 0.2720 | – | 12197888 | – |
| 2 | – | – | 1.6045 | – | backward_elimination 0.1871, best_party 0.0862, cost_aware 0.1072, diversity_selection 0.1831, dynamic_selection 0.4498, equal_weights 0.4890, exhaustive_selection 0.2717, forward_selection 0.1780, learned_weights 0.5193, stacking 0.4916, threshold 0.3598, top_k 0.0852 | 9928704 | – |
| 3 | – | – | 0.0457 | 0.1981 | – | 7147520 | – |
| 4 | – | – | 1.5226 | – | backward_elimination 0.3115, best_party 0.1683, cost_aware 0.1613, diversity_selection 0.2343, dynamic_selection 0.8325, equal_weights 0.6828, exhaustive_selection 0.4665, forward_selection 0.2850, learned_weights 0.4883, stacking 0.5906, threshold 0.5494, top_k 0.1260 | 9551872 | – |
| 5 | – | – | 1.6266 | – | backward_elimination 1.2307, best_party 0.0834, cost_aware 0.2284, diversity_selection 0.1249, dynamic_selection 0.7102, equal_weights 0.6979, exhaustive_selection 0.1833, forward_selection 0.1017, learned_weights 0.6217, stacking 0.5153, threshold 0.4432, top_k 0.1128 | 11190272 | – |
| 6 | – | – | 0.9306 | 0.2828 | – | – | – |
| 7 | – | – | 0.8879 | 0.3479 | – | – | – |
| 8 | – | – | 0.0359 | 0.4587 | – | 7606272 | – |
| 9 | – | – | 0.8676 | 0.3616 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
