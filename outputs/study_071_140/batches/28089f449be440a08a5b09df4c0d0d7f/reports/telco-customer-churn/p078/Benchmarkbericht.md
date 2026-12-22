# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69029 | 0.79063 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67156 | 0.76437 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67156 | 0.76437 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69029 | 0.79063 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65942 | 0.78424 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69029 | 0.79063 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69029 | 0.79063 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67156 | 0.76437 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68982 | 0.78708 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70541 | 0.79134 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69029 | 0.79063 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69029 | 0.79063 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66513 | 0.76934 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66125 | 0.75444 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66125 | 0.75444 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66513 | 0.76934 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.62740 | 0.77573 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66539 | 0.77928 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66513 | 0.76934 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66513 | 0.76934 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66789 | 0.77928 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66652 | 0.78141 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66539 | 0.77928 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66513 | 0.76934 |
| 4 | telco-customer-churn | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64359 | 0.73031 |
| 5 | telco-customer-churn | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67156 | 0.76437 |
| 6 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 7 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 8 | telco-customer-churn | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68469 | 0.76863 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69393 | 0.79063 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.68469 | 0.76863 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69393 | 0.79063 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69393 | 0.79063 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.66614 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69328 | 0.78921 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69393 | 0.79063 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69393 | 0.79063 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70763 | 0.79631 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70690 | 0.79489 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69328 | 0.78921 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69328 | 0.78921 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.01955 | -0.00142 |
| 2 | best_party | 1 | paired | -0.03828 | -0.02768 |
| 2 | cost_aware | 1 | paired | -0.03828 | -0.02768 |
| 2 | diversity_selection | 1 | paired | -0.01955 | -0.00142 |
| 2 | dynamic_selection | 1 | paired | -0.05042 | -0.00781 |
| 2 | equal_weights | 1 | paired | -0.01955 | -0.00142 |
| 2 | exhaustive_selection | 1 | paired | -0.01955 | -0.00142 |
| 2 | forward_selection | 1 | paired | -0.03828 | -0.02768 |
| 2 | learned_weights | 1 | paired | -0.02002 | -0.00497 |
| 2 | stacking | 1 | paired | -0.00443 | -0.00071 |
| 2 | threshold | 1 | paired | -0.01955 | -0.00142 |
| 2 | top_k | 1 | paired | -0.01955 | -0.00142 |
| 3 | backward_elimination | 6 | paired | -0.04491 | -0.02484 |
| 3 | best_party | 6 | paired | -0.04879 | -0.03974 |
| 3 | cost_aware | 6 | paired | -0.04879 | -0.03974 |
| 3 | diversity_selection | 6 | paired | -0.04491 | -0.02484 |
| 3 | dynamic_selection | 6 | paired | -0.08264 | -0.01845 |
| 3 | equal_weights | 6 | paired | -0.04465 | -0.01490 |
| 3 | exhaustive_selection | 6 | paired | -0.04491 | -0.02484 |
| 3 | forward_selection | 6 | paired | -0.04491 | -0.02484 |
| 3 | learned_weights | 6 | paired | -0.04215 | -0.01490 |
| 3 | stacking | 6 | paired | -0.04352 | -0.01278 |
| 3 | threshold | 6 | paired | -0.04465 | -0.01490 |
| 3 | top_k | 6 | paired | -0.04491 | -0.02484 |
| 4 | – | 6 | paired | -0.06645 | -0.06388 |
| 5 | – | 1 | paired | -0.03828 | -0.02768 |
| 8 | – | 7 | paired | -0.03405 | -0.03194 |
| 9 | backward_elimination | 7 | paired | -0.02481 | -0.00994 |
| 9 | best_party | 7 | paired | -0.03405 | -0.03194 |
| 9 | cost_aware | 7 | paired | -0.02481 | -0.00994 |
| 9 | diversity_selection | 7 | paired | -0.02481 | -0.00994 |
| 9 | dynamic_selection | 7 | paired | -0.05259 | -0.01207 |
| 9 | equal_weights | 7 | paired | -0.02546 | -0.01136 |
| 9 | exhaustive_selection | 7 | paired | -0.02481 | -0.00994 |
| 9 | forward_selection | 7 | paired | -0.02481 | -0.00994 |
| 9 | learned_weights | 7 | paired | -0.01111 | -0.00426 |
| 9 | stacking | 7 | paired | -0.01184 | -0.00568 |
| 9 | threshold | 7 | paired | -0.02546 | -0.01136 |
| 9 | top_k | 7 | paired | -0.02546 | -0.01136 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02976 | -0.01207 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02988 | -0.00923 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03729 | -0.02579 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04626 | -0.04116 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02976 | -0.01207 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02976 | -0.01207 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01993 | -0.00639 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06188 | -0.01278 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02997 | -0.01254 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02988 | -0.00923 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02443 | -0.00804 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04037 | -0.03312 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03600 | -0.02082 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2391 | 0.0223 | – | – | – |
| 2 | – | – | 0.6183 | – | backward_elimination 0.0457, best_party 0.0167, cost_aware 0.0176, diversity_selection 0.0446, dynamic_selection 0.0435, equal_weights 0.0430, exhaustive_selection 0.0429, forward_selection 0.0163, learned_weights 0.0431, stacking 0.0441, threshold 0.0431, top_k 0.0465 | – | – |
| 3 | – | – | 0.6538 | – | backward_elimination 0.0349, best_party 0.0170, cost_aware 0.0170, diversity_selection 0.0310, dynamic_selection 0.0461, equal_weights 0.0467, exhaustive_selection 0.0308, forward_selection 0.0305, learned_weights 0.0468, stacking 0.0465, threshold 0.0461, top_k 0.0305 | – | – |
| 4 | – | – | 0.0204 | 0.0184 | – | – | – |
| 5 | – | – | 0.0220 | 0.0190 | – | – | – |
| 6 | – | – | 0.2414 | 0.0233 | – | – | – |
| 7 | – | – | 0.2436 | 0.0215 | – | – | – |
| 8 | – | – | 0.0212 | 0.0186 | – | – | – |
| 9 | – | – | 0.6476 | – | backward_elimination 0.0292, best_party 0.0157, cost_aware 0.0286, diversity_selection 0.0285, dynamic_selection 0.0440, equal_weights 0.0441, exhaustive_selection 0.0292, forward_selection 0.0292, learned_weights 0.0442, stacking 0.0454, threshold 0.0578, top_k 0.0505 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
