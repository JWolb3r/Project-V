# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57940 | 0.99048 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57216 | 0.98885 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57216 | 0.98885 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57216 | 0.98885 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62055 | 0.99835 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57158 | 0.99108 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57940 | 0.99048 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57216 | 0.98885 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58181 | 0.99080 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57158 | 0.99108 |
| 1 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57940 | 0.99048 |
| 2 | credit-card-fraud | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56448 | 0.98701 |
| 3 | credit-card-fraud | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57957 | 0.98982 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60210 | 0.99238 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57957 | 0.98982 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60210 | 0.99238 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60210 | 0.99238 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.64338 | 0.99817 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56700 | 0.99063 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60210 | 0.99238 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60210 | 0.99238 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60255 | 0.99465 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56700 | 0.99063 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60210 | 0.99238 |
| 5 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 6 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 7 | credit-card-fraud | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53385 | 0.98569 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58955 | 0.99110 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59844 | 0.99300 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59844 | 0.99300 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58955 | 0.99110 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52907 | 0.99777 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56426 | 0.99085 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58955 | 0.99110 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58955 | 0.99110 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60249 | 0.99333 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57286 | 0.99877 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56426 | 0.99085 |
| 8 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58955 | 0.99110 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | +0.03892 | +0.01139 |
| 1 | best_party | 6 | paired | +0.03168 | +0.00976 |
| 1 | cost_aware | 6 | paired | +0.03168 | +0.00976 |
| 1 | diversity_selection | 6 | paired | +0.03168 | +0.00976 |
| 1 | dynamic_selection | 6 | paired | +0.08008 | +0.01926 |
| 1 | equal_weights | 6 | paired | +0.03111 | +0.01199 |
| 1 | exhaustive_selection | 6 | paired | +0.03892 | +0.01139 |
| 1 | forward_selection | 6 | paired | +0.03168 | +0.00976 |
| 1 | learned_weights | 6 | paired | +0.04134 | +0.01171 |
| 1 | stacking | 6 | paired | -0.04081 | +0.01959 |
| 1 | threshold | 6 | paired | +0.03111 | +0.01199 |
| 1 | top_k | 6 | paired | +0.03892 | +0.01139 |
| 2 | – | 5 | paired | +0.02401 | +0.00792 |
| 3 | – | 9 | paired | +0.03909 | +0.01073 |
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
| 7 | – | 6 | paired | -0.00663 | +0.00660 |
| 8 | backward_elimination | 5 | paired | +0.04907 | +0.01201 |
| 8 | best_party | 5 | paired | +0.05796 | +0.01390 |
| 8 | cost_aware | 5 | paired | +0.05796 | +0.01390 |
| 8 | diversity_selection | 5 | paired | +0.04907 | +0.01201 |
| 8 | dynamic_selection | 5 | paired | -0.01141 | +0.01868 |
| 8 | equal_weights | 5 | paired | +0.02378 | +0.01176 |
| 8 | exhaustive_selection | 5 | paired | +0.04907 | +0.01201 |
| 8 | forward_selection | 5 | paired | +0.04907 | +0.01201 |
| 8 | learned_weights | 5 | paired | +0.06201 | +0.01424 |
| 8 | stacking | 5 | paired | +0.03238 | +0.01968 |
| 8 | threshold | 5 | paired | +0.02378 | +0.01176 |
| 8 | top_k | 5 | paired | +0.04907 | +0.01201 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01882 | +0.00841 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04746 | +0.01169 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04291 | +0.01146 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02713 | +0.01176 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04987 | +0.01223 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04746 | +0.01169 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04987 | +0.01223 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02713 | +0.01176 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05042 | +0.01232 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04987 | +0.01223 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05719 | +0.01901 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01641 | +0.01962 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05514 | +0.01383 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2599 | – | backward_elimination 0.2884, best_party 0.0940, cost_aware 0.0979, diversity_selection 0.0862, dynamic_selection 0.5045, equal_weights 0.4811, exhaustive_selection 0.3558, forward_selection 0.1043, learned_weights 0.4307, stacking 0.4506, threshold 0.4637, top_k 0.2610 | 9084928 | – |
| 2 | – | – | 0.0635 | 0.2013 | – | 7577600 | – |
| 3 | – | – | 0.0428 | 0.1974 | – | 7471104 | – |
| 4 | – | – | 1.2655 | – | backward_elimination 0.2775, best_party 0.0791, cost_aware 0.1708, diversity_selection 0.1790, dynamic_selection 0.5278, equal_weights 0.3789, exhaustive_selection 0.2051, forward_selection 0.1677, learned_weights 0.4334, stacking 0.4771, threshold 0.4588, top_k 0.2155 | 10506240 | – |
| 5 | – | – | 0.8373 | 0.3089 | – | – | – |
| 6 | – | – | 0.8502 | 0.3123 | – | – | – |
| 7 | – | – | 0.0350 | 0.1910 | – | 6275072 | – |
| 8 | – | – | 1.2847 | – | backward_elimination 0.1894, best_party 0.0778, cost_aware 0.0888, diversity_selection 0.2216, dynamic_selection 0.5870, equal_weights 0.4130, exhaustive_selection 0.2022, forward_selection 0.1824, learned_weights 0.4682, stacking 0.4978, threshold 0.4019, top_k 0.2294 | 10252288 | – |
| 9 | – | – | 1.1432 | 0.4503 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
