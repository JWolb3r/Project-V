# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70378 | 0.78637 |
| 2 | telco-customer-churn | knn | 456 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70731 | 0.78566 |
| 2 | telco-customer-churn | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70731 | 0.78566 |
| 2 | telco-customer-churn | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70731 | 0.78566 |
| 2 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62174 | 0.77573 |
| 2 | telco-customer-churn | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.66935 | 0.78353 |
| 2 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70731 | 0.78566 |
| 2 | telco-customer-churn | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70731 | 0.78566 |
| 2 | telco-customer-churn | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70697 | 0.79631 |
| 2 | telco-customer-churn | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68819 | 0.78921 |
| 2 | telco-customer-churn | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69943 | 0.79560 |
| 2 | telco-customer-churn | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70731 | 0.78566 |
| 3 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 4 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 5 | telco-customer-churn | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70731 | 0.78566 |
| 6 | telco-customer-churn | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68982 | 0.78708 |
| 6 | telco-customer-churn | knn | 42 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70605 | 0.78495 |
| 6 | telco-customer-churn | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70605 | 0.78495 |
| 6 | telco-customer-churn | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70605 | 0.78495 |
| 6 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.54767 | 0.75940 |
| 6 | telco-customer-churn | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60977 | 0.77147 |
| 6 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70605 | 0.78495 |
| 6 | telco-customer-churn | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70605 | 0.78495 |
| 6 | telco-customer-churn | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67084 | 0.78070 |
| 6 | telco-customer-churn | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67657 | 0.77928 |
| 6 | telco-customer-churn | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68014 | 0.78637 |
| 6 | telco-customer-churn | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70605 | 0.78495 |
| 7 | telco-customer-churn | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70605 | 0.78495 |
| 8 | telco-customer-churn | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69563 | 0.77644 |
| 9 | telco-customer-churn | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63389 | 0.77573 |
| 9 | telco-customer-churn | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69563 | 0.77644 |
| 9 | telco-customer-churn | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69563 | 0.77644 |
| 9 | telco-customer-churn | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67668 | 0.78353 |
| 9 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.57785 | 0.76295 |
| 9 | telco-customer-churn | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63389 | 0.77573 |
| 9 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69563 | 0.77644 |
| 9 | telco-customer-churn | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69563 | 0.77644 |
| 9 | telco-customer-churn | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68206 | 0.78353 |
| 9 | telco-customer-churn | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68636 | 0.78495 |
| 9 | telco-customer-churn | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.66109 | 0.77644 |
| 9 | telco-customer-churn | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69563 | 0.77644 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | -0.00466 | +0.00781 |
| 2 | best_party | 4 | paired | -0.00113 | +0.00710 |
| 2 | cost_aware | 4 | paired | -0.00113 | +0.00710 |
| 2 | diversity_selection | 4 | paired | -0.00113 | +0.00710 |
| 2 | dynamic_selection | 4 | paired | -0.08671 | -0.00284 |
| 2 | equal_weights | 4 | paired | -0.03909 | +0.00497 |
| 2 | exhaustive_selection | 4 | paired | -0.00113 | +0.00710 |
| 2 | forward_selection | 4 | paired | -0.00113 | +0.00710 |
| 2 | learned_weights | 4 | paired | -0.00148 | +0.01774 |
| 2 | stacking | 4 | paired | -0.02025 | +0.01065 |
| 2 | threshold | 4 | paired | -0.00901 | +0.01703 |
| 2 | top_k | 4 | paired | -0.00113 | +0.00710 |
| 5 | – | 4 | paired | -0.00113 | +0.00710 |
| 6 | backward_elimination | 1 | paired | -0.00597 | +0.02271 |
| 6 | best_party | 1 | paired | +0.01026 | +0.02058 |
| 6 | cost_aware | 1 | paired | +0.01026 | +0.02058 |
| 6 | diversity_selection | 1 | paired | +0.01026 | +0.02058 |
| 6 | dynamic_selection | 1 | paired | -0.14812 | -0.00497 |
| 6 | equal_weights | 1 | paired | -0.08602 | +0.00710 |
| 6 | exhaustive_selection | 1 | paired | +0.01026 | +0.02058 |
| 6 | forward_selection | 1 | paired | +0.01026 | +0.02058 |
| 6 | learned_weights | 1 | paired | -0.02496 | +0.01632 |
| 6 | stacking | 1 | paired | -0.01922 | +0.01490 |
| 6 | threshold | 1 | paired | -0.01565 | +0.02200 |
| 6 | top_k | 1 | paired | +0.01026 | +0.02058 |
| 7 | – | 1 | paired | +0.01026 | +0.02058 |
| 8 | – | 3 | paired | -0.00633 | +0.00071 |
| 9 | backward_elimination | 3 | paired | -0.06806 | +0.00000 |
| 9 | best_party | 3 | paired | -0.00633 | +0.00071 |
| 9 | cost_aware | 3 | paired | -0.00633 | +0.00071 |
| 9 | diversity_selection | 3 | paired | -0.02527 | +0.00781 |
| 9 | dynamic_selection | 3 | paired | -0.12410 | -0.01278 |
| 9 | equal_weights | 3 | paired | -0.06806 | +0.00000 |
| 9 | exhaustive_selection | 3 | paired | -0.00633 | +0.00071 |
| 9 | forward_selection | 3 | paired | -0.00633 | +0.00071 |
| 9 | learned_weights | 3 | paired | -0.01989 | +0.00781 |
| 9 | stacking | 3 | paired | -0.01560 | +0.00923 |
| 9 | threshold | 3 | paired | -0.04086 | +0.00071 |
| 9 | top_k | 3 | paired | -0.00633 | +0.00071 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00093 | +0.00946 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.11964 | -0.00686 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01544 | +0.01396 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02184 | +0.01325 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00093 | +0.00946 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02623 | +0.01017 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00093 | +0.00946 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.06439 | +0.00402 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01836 | +0.01159 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00093 | +0.00946 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00538 | +0.01183 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00093 | +0.00946 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00093 | +0.00946 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1021 | 0.0759 | – | – | – |
| 2 | – | – | 0.2382 | – | backward_elimination 0.2074, best_party 0.0682, cost_aware 0.0604, diversity_selection 0.0757, dynamic_selection 0.3962, equal_weights 0.3632, exhaustive_selection 0.0546, forward_selection 0.0555, learned_weights 0.3517, stacking 0.3384, threshold 0.0575, top_k 0.0220 | 6434816 | – |
| 3 | – | – | 0.1029 | 0.0570 | – | – | – |
| 4 | – | – | 0.1428 | 0.1004 | – | – | – |
| 5 | – | – | 0.0169 | 0.0324 | – | 151552 | – |
| 6 | – | – | 0.4184 | – | backward_elimination 0.0864, best_party 0.0242, cost_aware 0.0234, diversity_selection 0.0244, dynamic_selection 0.1558, equal_weights 0.1590, exhaustive_selection 0.0252, forward_selection 0.0241, learned_weights 0.1615, stacking 0.1479, threshold 0.0554, top_k 0.0253 | 6770688 | – |
| 7 | – | – | 0.0286 | 0.0744 | – | 294912 | – |
| 8 | – | – | 0.0180 | 0.0321 | – | 61440 | – |
| 9 | – | – | 0.3424 | – | backward_elimination 0.3924, best_party 0.0700, cost_aware 0.0683, diversity_selection 0.2735, dynamic_selection 0.3697, equal_weights 0.3748, exhaustive_selection 0.0571, forward_selection 0.0650, learned_weights 0.3675, stacking 0.3982, threshold 0.2379, top_k 0.0398 | 6275072 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
