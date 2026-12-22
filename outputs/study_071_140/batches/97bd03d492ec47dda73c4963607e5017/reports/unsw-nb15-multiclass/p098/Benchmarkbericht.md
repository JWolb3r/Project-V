# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.29228 | 0.64023 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.29228 | 0.64023 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.29228 | 0.64023 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31036 | 0.68778 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.24265 | 0.63604 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31036 | 0.68778 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.29228 | 0.64023 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.29228 | 0.64023 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.30987 | 0.68336 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34273 | 0.71870 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.29228 | 0.64023 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.29228 | 0.64023 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31614 | 0.68999 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.27955 | 0.63685 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.27955 | 0.63685 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31614 | 0.68999 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.26681 | 0.63843 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31614 | 0.68999 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31614 | 0.68999 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31614 | 0.68999 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31862 | 0.68544 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33581 | 0.71927 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.27955 | 0.63685 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31614 | 0.68999 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.26841 | 0.66965 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.25323 | 0.60589 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.25323 | 0.60589 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.25323 | 0.60589 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.29971 | 0.66842 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.20380 | 0.59351 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.29971 | 0.66842 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.25323 | 0.60589 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.25323 | 0.60589 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.30028 | 0.67319 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.32430 | 0.71883 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.25323 | 0.60589 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.25323 | 0.60589 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.28597 | 0.63293 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.26389 | 0.66147 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.04701 | -0.06913 |
| 1 | best_party | 4 | paired | -0.04701 | -0.06913 |
| 1 | cost_aware | 4 | paired | -0.04701 | -0.06913 |
| 1 | diversity_selection | 4 | paired | -0.02893 | -0.02159 |
| 1 | dynamic_selection | 4 | paired | -0.09664 | -0.07333 |
| 1 | equal_weights | 4 | paired | -0.02893 | -0.02159 |
| 1 | exhaustive_selection | 4 | paired | -0.04701 | -0.06913 |
| 1 | forward_selection | 4 | paired | -0.04701 | -0.06913 |
| 1 | learned_weights | 4 | paired | -0.02942 | -0.02601 |
| 1 | stacking | 4 | paired | +0.00344 | +0.00934 |
| 1 | threshold | 4 | paired | -0.04701 | -0.06913 |
| 1 | top_k | 4 | paired | -0.04701 | -0.06913 |
| 2 | backward_elimination | 5 | paired | -0.02427 | -0.01773 |
| 2 | best_party | 5 | paired | -0.06086 | -0.07087 |
| 2 | cost_aware | 5 | paired | -0.06086 | -0.07087 |
| 2 | diversity_selection | 5 | paired | -0.02427 | -0.01773 |
| 2 | dynamic_selection | 5 | paired | -0.07360 | -0.06929 |
| 2 | equal_weights | 5 | paired | -0.02427 | -0.01773 |
| 2 | exhaustive_selection | 5 | paired | -0.02427 | -0.01773 |
| 2 | forward_selection | 5 | paired | -0.02427 | -0.01773 |
| 2 | learned_weights | 5 | paired | -0.02179 | -0.02228 |
| 2 | stacking | 5 | paired | -0.00460 | +0.01155 |
| 2 | threshold | 5 | paired | -0.06086 | -0.07087 |
| 2 | top_k | 5 | paired | -0.02427 | -0.01773 |
| 3 | – | 4 | paired | -0.07087 | -0.03972 |
| 6 | backward_elimination | 9 | paired | -0.08699 | -0.10208 |
| 6 | best_party | 9 | paired | -0.08699 | -0.10208 |
| 6 | cost_aware | 9 | paired | -0.08699 | -0.10208 |
| 6 | diversity_selection | 9 | paired | -0.04051 | -0.03955 |
| 6 | dynamic_selection | 9 | paired | -0.13642 | -0.11446 |
| 6 | equal_weights | 9 | paired | -0.04051 | -0.03955 |
| 6 | exhaustive_selection | 9 | paired | -0.08699 | -0.10208 |
| 6 | forward_selection | 9 | paired | -0.08699 | -0.10208 |
| 6 | learned_weights | 9 | paired | -0.03994 | -0.03478 |
| 6 | stacking | 9 | paired | -0.01592 | +0.01086 |
| 6 | threshold | 9 | paired | -0.08699 | -0.10208 |
| 6 | top_k | 9 | paired | -0.08699 | -0.10208 |
| 7 | – | 5 | paired | -0.05444 | -0.07479 |
| 8 | – | 9 | paired | -0.07633 | -0.04650 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00569 | +0.01059 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06721 | -0.05367 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06495 | -0.08069 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06495 | -0.08069 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05275 | -0.06298 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03038 | -0.02769 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05275 | -0.06298 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05275 | -0.06298 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03123 | -0.02629 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06495 | -0.08069 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03123 | -0.02629 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05275 | -0.06298 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.10222 | -0.08569 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 67.5175 | – | backward_elimination 0.2661, best_party 0.2526, cost_aware 0.2445, diversity_selection 0.7909, dynamic_selection 0.7194, equal_weights 0.6722, exhaustive_selection 0.2554, forward_selection 0.2429, learned_weights 0.6561, stacking 0.6909, threshold 0.2455, top_k 0.2388 | – | – |
| 2 | – | – | 51.3715 | – | backward_elimination 0.6350, best_party 0.2730, cost_aware 0.2700, diversity_selection 0.6368, dynamic_selection 0.7149, equal_weights 0.6654, exhaustive_selection 0.6543, forward_selection 0.6657, learned_weights 0.6366, stacking 0.6580, threshold 0.2681, top_k 0.6658 | – | – |
| 3 | – | – | 0.0149 | 0.5073 | – | – | – |
| 4 | – | – | 164.5504 | 0.7498 | – | – | – |
| 5 | – | – | 156.5303 | 0.5749 | – | – | – |
| 6 | – | – | 128.7756 | – | backward_elimination 0.2254, best_party 0.2083, cost_aware 0.2106, diversity_selection 0.6740, dynamic_selection 0.7297, equal_weights 0.6598, exhaustive_selection 0.2127, forward_selection 0.2194, learned_weights 0.6956, stacking 0.6785, threshold 0.2142, top_k 0.2111 | – | – |
| 7 | – | – | 0.0146 | 0.4538 | – | – | – |
| 8 | – | – | 0.0149 | 0.5330 | – | – | – |
| 9 | – | – | 123.8459 | 0.5521 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
