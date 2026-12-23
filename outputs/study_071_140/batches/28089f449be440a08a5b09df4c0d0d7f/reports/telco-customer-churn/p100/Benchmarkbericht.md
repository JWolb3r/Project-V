# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71135 | 0.79489 |
| 2 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72510 | 0.80341 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71583 | 0.78921 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71583 | 0.78921 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72510 | 0.80341 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67201 | 0.78637 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72510 | 0.80341 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72510 | 0.80341 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72510 | 0.80341 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72113 | 0.80057 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.73119 | 0.80554 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72510 | 0.80341 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72510 | 0.80341 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71190 | 0.79418 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71190 | 0.79418 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71190 | 0.79418 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71190 | 0.79418 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62553 | 0.77360 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66869 | 0.78282 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71190 | 0.79418 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71190 | 0.79418 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70941 | 0.79418 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70216 | 0.79134 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71190 | 0.79418 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71190 | 0.79418 |
| 5 | telco-customer-churn | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71583 | 0.78921 |
| 6 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 7 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 8 | telco-customer-churn | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71190 | 0.79418 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71135 | 0.79489 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71135 | 0.79489 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71135 | 0.79489 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71135 | 0.79489 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61585 | 0.77715 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67019 | 0.78353 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71135 | 0.79489 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71135 | 0.79489 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70702 | 0.79773 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70810 | 0.79347 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67019 | 0.78353 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71135 | 0.79489 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.01084 | -0.00497 |
| 3 | backward_elimination | 7 | paired | -0.01408 | -0.00426 |
| 3 | best_party | 7 | paired | -0.02335 | -0.01845 |
| 3 | cost_aware | 7 | paired | -0.02335 | -0.01845 |
| 3 | diversity_selection | 7 | paired | -0.01408 | -0.00426 |
| 3 | dynamic_selection | 7 | paired | -0.06717 | -0.02129 |
| 3 | equal_weights | 7 | paired | -0.01408 | -0.00426 |
| 3 | exhaustive_selection | 7 | paired | -0.01408 | -0.00426 |
| 3 | forward_selection | 7 | paired | -0.01408 | -0.00426 |
| 3 | learned_weights | 7 | paired | -0.01805 | -0.00710 |
| 3 | stacking | 7 | paired | -0.00799 | -0.00213 |
| 3 | threshold | 7 | paired | -0.01408 | -0.00426 |
| 3 | top_k | 7 | paired | -0.01408 | -0.00426 |
| 4 | backward_elimination | 6 | paired | -0.02982 | -0.01916 |
| 4 | best_party | 6 | paired | -0.02982 | -0.01916 |
| 4 | cost_aware | 6 | paired | -0.02982 | -0.01916 |
| 4 | diversity_selection | 6 | paired | -0.02982 | -0.01916 |
| 4 | dynamic_selection | 6 | paired | -0.11618 | -0.03974 |
| 4 | equal_weights | 6 | paired | -0.07303 | -0.03052 |
| 4 | exhaustive_selection | 6 | paired | -0.02982 | -0.01916 |
| 4 | forward_selection | 6 | paired | -0.02982 | -0.01916 |
| 4 | learned_weights | 6 | paired | -0.03230 | -0.01916 |
| 4 | stacking | 6 | paired | -0.03955 | -0.02200 |
| 4 | threshold | 6 | paired | -0.02982 | -0.01916 |
| 4 | top_k | 6 | paired | -0.02982 | -0.01916 |
| 5 | – | 7 | paired | -0.02335 | -0.01845 |
| 8 | – | 6 | paired | -0.02982 | -0.01916 |
| 9 | backward_elimination | 2 | paired | -0.01084 | -0.00497 |
| 9 | best_party | 2 | paired | -0.01084 | -0.00497 |
| 9 | cost_aware | 2 | paired | -0.01084 | -0.00497 |
| 9 | diversity_selection | 2 | paired | -0.01084 | -0.00497 |
| 9 | dynamic_selection | 2 | paired | -0.10634 | -0.02271 |
| 9 | equal_weights | 2 | paired | -0.05200 | -0.01632 |
| 9 | exhaustive_selection | 2 | paired | -0.01084 | -0.00497 |
| 9 | forward_selection | 2 | paired | -0.01084 | -0.00497 |
| 9 | learned_weights | 2 | paired | -0.01517 | -0.00213 |
| 9 | stacking | 2 | paired | -0.01409 | -0.00639 |
| 9 | threshold | 2 | paired | -0.05200 | -0.01632 |
| 9 | top_k | 2 | paired | -0.01084 | -0.00497 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01825 | -0.00946 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.09656 | -0.02792 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04637 | -0.01703 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01825 | -0.00946 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01825 | -0.00946 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03197 | -0.01325 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02134 | -0.01419 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01825 | -0.00946 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02184 | -0.00946 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01825 | -0.00946 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02055 | -0.01017 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02134 | -0.01419 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02134 | -0.01419 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0028 | 0.0098 | – | – | – |
| 2 | – | – | 0.0614 | 0.0119 | – | – | – |
| 3 | – | – | 0.0502 | – | backward_elimination 0.0135, best_party 0.0075, cost_aware 0.0071, diversity_selection 0.0128, dynamic_selection 0.0127, equal_weights 0.0123, exhaustive_selection 0.0130, forward_selection 0.0123, learned_weights 0.0124, stacking 0.0126, threshold 0.0122, top_k 0.0124 | – | – |
| 4 | – | – | 0.0579 | – | backward_elimination 0.0070, best_party 0.0068, cost_aware 0.0065, diversity_selection 0.0066, dynamic_selection 0.0130, equal_weights 0.0122, exhaustive_selection 0.0063, forward_selection 0.0065, learned_weights 0.0125, stacking 0.0124, threshold 0.0065, top_k 0.0072 | – | – |
| 5 | – | – | 0.0031 | 0.0115 | – | – | – |
| 6 | – | – | 0.0679 | 0.0151 | – | – | – |
| 7 | – | – | 0.0912 | 0.0136 | – | – | – |
| 8 | – | – | 0.0034 | 0.0102 | – | – | – |
| 9 | – | – | 0.0564 | – | backward_elimination 0.0077, best_party 0.0070, cost_aware 0.0070, diversity_selection 0.0071, dynamic_selection 0.0135, equal_weights 0.0142, exhaustive_selection 0.0068, forward_selection 0.0067, learned_weights 0.0140, stacking 0.0130, threshold 0.0121, top_k 0.0062 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
