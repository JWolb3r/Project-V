# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58955 | 0.99110 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59844 | 0.99300 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59844 | 0.99300 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58955 | 0.99110 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52907 | 0.99777 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56426 | 0.99085 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58955 | 0.99110 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58955 | 0.99110 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60249 | 0.99333 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57286 | 0.99877 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56426 | 0.99085 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58955 | 0.99110 |
| 2 | credit-card-fraud | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57957 | 0.98982 |
| 3 | credit-card-fraud | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56448 | 0.98701 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60210 | 0.99238 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57957 | 0.98982 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60210 | 0.99238 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60210 | 0.99238 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.64338 | 0.99817 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56700 | 0.99063 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60210 | 0.99238 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60210 | 0.99238 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60255 | 0.99465 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56700 | 0.99063 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60210 | 0.99238 |
| 5 | credit-card-fraud | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.53385 | 0.98569 |
| 6 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 7 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57940 | 0.99048 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57216 | 0.98885 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57216 | 0.98885 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57216 | 0.98885 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62055 | 0.99835 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57158 | 0.99108 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57940 | 0.99048 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57216 | 0.98885 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58181 | 0.99080 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57158 | 0.99108 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57940 | 0.99048 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | +0.04907 | +0.01201 |
| 1 | best_party | 6 | paired | +0.05796 | +0.01390 |
| 1 | cost_aware | 6 | paired | +0.05796 | +0.01390 |
| 1 | diversity_selection | 6 | paired | +0.04907 | +0.01201 |
| 1 | dynamic_selection | 6 | paired | -0.01141 | +0.01868 |
| 1 | equal_weights | 6 | paired | +0.02378 | +0.01176 |
| 1 | exhaustive_selection | 6 | paired | +0.04907 | +0.01201 |
| 1 | forward_selection | 6 | paired | +0.04907 | +0.01201 |
| 1 | learned_weights | 6 | paired | +0.06201 | +0.01424 |
| 1 | stacking | 6 | paired | +0.03238 | +0.01968 |
| 1 | threshold | 6 | paired | +0.02378 | +0.01176 |
| 1 | top_k | 6 | paired | +0.04907 | +0.01201 |
| 2 | – | 9 | paired | +0.03909 | +0.01073 |
| 3 | – | 6 | paired | +0.02401 | +0.00792 |
| 4 | backward_elimination | 9 | paired | +0.06162 | +0.01329 |
| 4 | best_party | 9 | paired | +0.03909 | +0.01073 |
| 4 | cost_aware | 9 | paired | +0.06162 | +0.01329 |
| 4 | diversity_selection | 9 | paired | +0.06162 | +0.01329 |
| 4 | dynamic_selection | 9 | paired | +0.10290 | +0.01908 |
| 4 | equal_weights | 9 | paired | +0.02652 | +0.01153 |
| 4 | exhaustive_selection | 9 | paired | +0.06162 | +0.01329 |
| 4 | forward_selection | 9 | paired | +0.06162 | +0.01329 |
| 4 | learned_weights | 9 | paired | +0.06207 | +0.01555 |
| 4 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 4 | threshold | 9 | paired | +0.02652 | +0.01153 |
| 4 | top_k | 9 | paired | +0.06162 | +0.01329 |
| 5 | – | 7 | paired | -0.00663 | +0.00660 |
| 8 | backward_elimination | 7 | paired | +0.03892 | +0.01139 |
| 8 | best_party | 7 | paired | +0.03168 | +0.00976 |
| 8 | cost_aware | 7 | paired | +0.03168 | +0.00976 |
| 8 | diversity_selection | 7 | paired | +0.03168 | +0.00976 |
| 8 | dynamic_selection | 7 | paired | +0.08008 | +0.01926 |
| 8 | equal_weights | 7 | paired | +0.03111 | +0.01199 |
| 8 | exhaustive_selection | 7 | paired | +0.03892 | +0.01139 |
| 8 | forward_selection | 7 | paired | +0.03168 | +0.00976 |
| 8 | learned_weights | 7 | paired | +0.04134 | +0.01171 |
| 8 | stacking | 7 | paired | -0.04081 | +0.01959 |
| 8 | threshold | 7 | paired | +0.03111 | +0.01199 |
| 8 | top_k | 7 | paired | +0.03892 | +0.01139 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05042 | +0.01232 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05514 | +0.01383 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01882 | +0.00841 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04746 | +0.01169 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05719 | +0.01901 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04987 | +0.01223 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04987 | +0.01223 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04746 | +0.01169 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02713 | +0.01176 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04291 | +0.01146 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04987 | +0.01223 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01641 | +0.01962 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02713 | +0.01176 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.5390 | – | backward_elimination 0.2294, best_party 0.1019, cost_aware 0.0982, diversity_selection 0.2130, dynamic_selection 0.5090, equal_weights 0.3745, exhaustive_selection 0.1554, forward_selection 0.1981, learned_weights 0.4630, stacking 0.5997, threshold 0.4436, top_k 0.1635 | 10137600 | – |
| 2 | – | – | 0.0499 | 0.2615 | – | 9355264 | – |
| 3 | – | – | 0.0452 | 0.2656 | – | 7106560 | – |
| 4 | – | – | 1.6373 | – | backward_elimination 0.1352, best_party 0.0724, cost_aware 0.1939, diversity_selection 0.1800, dynamic_selection 0.7672, equal_weights 0.4275, exhaustive_selection 0.1772, forward_selection 0.1787, learned_weights 0.4717, stacking 0.4775, threshold 0.4892, top_k 0.1735 | 12996608 | – |
| 5 | – | – | 0.0517 | 0.2156 | – | 7360512 | – |
| 6 | – | – | 0.8713 | 0.3009 | – | – | – |
| 7 | – | – | 0.7896 | 0.2978 | – | – | – |
| 8 | – | – | 1.5014 | – | backward_elimination 0.3049, best_party 0.0804, cost_aware 0.0841, diversity_selection 0.0870, dynamic_selection 0.5546, equal_weights 0.6260, exhaustive_selection 0.3422, forward_selection 0.1822, learned_weights 0.4567, stacking 0.4420, threshold 0.3937, top_k 0.3139 | 10289152 | – |
| 9 | – | – | 0.8954 | 0.2794 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
