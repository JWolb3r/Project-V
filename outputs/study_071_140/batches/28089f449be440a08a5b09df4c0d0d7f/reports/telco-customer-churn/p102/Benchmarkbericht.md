# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69393 | 0.79063 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69997 | 0.78566 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69997 | 0.78566 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69393 | 0.79063 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65375 | 0.78850 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67720 | 0.78921 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69393 | 0.79063 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69393 | 0.79063 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69358 | 0.79560 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70080 | 0.78992 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67720 | 0.78921 |
| 2 | telco-customer-churn | linear_svm | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69393 | 0.79063 |
| 3 | telco-customer-churn | linear_svm | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69203 | 0.78424 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71759 | 0.80128 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71242 | 0.79347 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71242 | 0.79347 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71759 | 0.80128 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66633 | 0.78211 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70153 | 0.79347 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71759 | 0.80128 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71759 | 0.80128 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71690 | 0.80057 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72797 | 0.80341 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70153 | 0.79347 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71759 | 0.80128 |
| 5 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 6 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 7 | telco-customer-churn | linear_svm | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69997 | 0.78566 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72253 | 0.80199 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72253 | 0.80199 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72253 | 0.80199 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72253 | 0.80199 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.64496 | 0.78566 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68400 | 0.79631 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72253 | 0.80199 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72253 | 0.80199 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72063 | 0.80625 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.73653 | 0.80979 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72668 | 0.80979 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72253 | 0.80199 |
| 9 | telco-customer-churn | linear_svm | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70259 | 0.78708 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.02827 | -0.00923 |
| 2 | best_party | 1 | paired | -0.02222 | -0.01419 |
| 2 | cost_aware | 1 | paired | -0.02222 | -0.01419 |
| 2 | diversity_selection | 1 | paired | -0.02827 | -0.00923 |
| 2 | dynamic_selection | 1 | paired | -0.06845 | -0.01136 |
| 2 | equal_weights | 1 | paired | -0.04499 | -0.01065 |
| 2 | exhaustive_selection | 1 | paired | -0.02827 | -0.00923 |
| 2 | forward_selection | 1 | paired | -0.02827 | -0.00923 |
| 2 | learned_weights | 1 | paired | -0.02861 | -0.00426 |
| 2 | stacking | 1 | paired | -0.02139 | -0.00994 |
| 2 | threshold | 1 | paired | -0.04499 | -0.01065 |
| 2 | top_k | 1 | paired | -0.02827 | -0.00923 |
| 3 | – | 5 | paired | -0.04968 | -0.02910 |
| 4 | backward_elimination | 6 | paired | -0.02159 | -0.00639 |
| 4 | best_party | 6 | paired | -0.02676 | -0.01419 |
| 4 | cost_aware | 6 | paired | -0.02676 | -0.01419 |
| 4 | diversity_selection | 6 | paired | -0.02159 | -0.00639 |
| 4 | dynamic_selection | 6 | paired | -0.07285 | -0.02555 |
| 4 | equal_weights | 6 | paired | -0.03765 | -0.01419 |
| 4 | exhaustive_selection | 6 | paired | -0.02159 | -0.00639 |
| 4 | forward_selection | 6 | paired | -0.02159 | -0.00639 |
| 4 | learned_weights | 6 | paired | -0.02229 | -0.00710 |
| 4 | stacking | 6 | paired | -0.01122 | -0.00426 |
| 4 | threshold | 6 | paired | -0.03765 | -0.01419 |
| 4 | top_k | 6 | paired | -0.02159 | -0.00639 |
| 7 | – | 1 | paired | -0.02222 | -0.01419 |
| 8 | backward_elimination | 5 | paired | -0.01919 | -0.01136 |
| 8 | best_party | 5 | paired | -0.01919 | -0.01136 |
| 8 | cost_aware | 5 | paired | -0.01919 | -0.01136 |
| 8 | diversity_selection | 5 | paired | -0.01919 | -0.01136 |
| 8 | dynamic_selection | 5 | paired | -0.09675 | -0.02768 |
| 8 | equal_weights | 5 | paired | -0.05772 | -0.01703 |
| 8 | exhaustive_selection | 5 | paired | -0.01919 | -0.01136 |
| 8 | forward_selection | 5 | paired | -0.01919 | -0.01136 |
| 8 | learned_weights | 5 | paired | -0.02108 | -0.00710 |
| 8 | stacking | 5 | paired | -0.00518 | -0.00355 |
| 8 | threshold | 5 | paired | -0.01504 | -0.00355 |
| 8 | top_k | 5 | paired | -0.01919 | -0.01136 |
| 9 | – | 6 | paired | -0.03659 | -0.02058 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04679 | -0.01396 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02399 | -0.00615 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02301 | -0.00899 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02301 | -0.00899 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01260 | -0.00591 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02301 | -0.00899 |
| linear_svm | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03616 | -0.02129 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07935 | -0.02153 |
| linear_svm | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03256 | -0.00946 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02301 | -0.00899 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02272 | -0.01325 |
| linear_svm | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02272 | -0.01325 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02301 | -0.00899 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0582 | 0.0107 | – | – | – |
| 2 | – | – | 0.0645 | – | backward_elimination 0.0140, best_party 0.0061, cost_aware 0.0060, diversity_selection 0.0112, dynamic_selection 0.0169, equal_weights 0.0169, exhaustive_selection 0.0110, forward_selection 0.0111, learned_weights 0.0167, stacking 0.0167, threshold 0.0172, top_k 0.0112 | – | – |
| 3 | – | – | 0.0025 | 0.0073 | – | – | – |
| 4 | – | – | 0.0913 | – | backward_elimination 0.0126, best_party 0.0059, cost_aware 0.0058, diversity_selection 0.0103, dynamic_selection 0.0150, equal_weights 0.0149, exhaustive_selection 0.0103, forward_selection 0.0101, learned_weights 0.0149, stacking 0.0148, threshold 0.0149, top_k 0.0102 | – | – |
| 5 | – | – | 0.0597 | 0.0125 | – | – | – |
| 6 | – | – | 0.0611 | 0.0119 | – | – | – |
| 7 | – | – | 0.0023 | 0.0068 | – | – | – |
| 8 | – | – | 0.0676 | – | backward_elimination 0.0051, best_party 0.0047, cost_aware 0.0051, diversity_selection 0.0049, dynamic_selection 0.0160, equal_weights 0.0150, exhaustive_selection 0.0052, forward_selection 0.0048, learned_weights 0.0136, stacking 0.0154, threshold 0.0109, top_k 0.0050 | – | – |
| 9 | – | – | 0.0028 | 0.0081 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
