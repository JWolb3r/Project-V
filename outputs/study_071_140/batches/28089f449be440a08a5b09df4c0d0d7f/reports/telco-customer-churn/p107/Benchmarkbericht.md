# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72150 | 0.79915 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71845 | 0.79844 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71431 | 0.79418 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71431 | 0.79418 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68205 | 0.78921 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67433 | 0.79063 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70153 | 0.79347 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71845 | 0.79844 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71845 | 0.79844 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69534 | 0.79063 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70340 | 0.78992 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70153 | 0.79347 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71845 | 0.79844 |
| 4 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 5 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 6 | telco-customer-churn | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71726 | 0.79844 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71726 | 0.79844 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71726 | 0.79844 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71726 | 0.79844 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71844 | 0.80341 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68465 | 0.79276 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70014 | 0.79560 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71726 | 0.79844 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71726 | 0.79844 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71795 | 0.80483 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72839 | 0.80908 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70014 | 0.79560 |
| 7 | telco-customer-churn | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71726 | 0.79844 |
| 8 | telco-customer-churn | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71596 | 0.79773 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72978 | 0.80412 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71919 | 0.79560 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71919 | 0.79560 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72978 | 0.80412 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71813 | 0.80057 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72978 | 0.80412 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71919 | 0.79560 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71919 | 0.79560 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.73532 | 0.80696 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.73034 | 0.80412 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72978 | 0.80412 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71919 | 0.79560 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.01768 | -0.00852 |
| 3 | backward_elimination | 1 | paired | -0.00374 | -0.00142 |
| 3 | best_party | 1 | paired | -0.00788 | -0.00568 |
| 3 | cost_aware | 1 | paired | -0.00788 | -0.00568 |
| 3 | diversity_selection | 1 | paired | -0.04014 | -0.01065 |
| 3 | dynamic_selection | 1 | paired | -0.04786 | -0.00923 |
| 3 | equal_weights | 1 | paired | -0.02066 | -0.00639 |
| 3 | exhaustive_selection | 1 | paired | -0.00374 | -0.00142 |
| 3 | forward_selection | 1 | paired | -0.00374 | -0.00142 |
| 3 | learned_weights | 1 | paired | -0.02685 | -0.00923 |
| 3 | stacking | 1 | paired | -0.01879 | -0.00994 |
| 3 | threshold | 1 | paired | -0.02066 | -0.00639 |
| 3 | top_k | 1 | paired | -0.00374 | -0.00142 |
| 6 | – | 4 | paired | -0.02446 | -0.01490 |
| 7 | backward_elimination | 4 | paired | -0.02446 | -0.01490 |
| 7 | best_party | 4 | paired | -0.02446 | -0.01490 |
| 7 | cost_aware | 4 | paired | -0.02446 | -0.01490 |
| 7 | diversity_selection | 4 | paired | -0.02327 | -0.00994 |
| 7 | dynamic_selection | 4 | paired | -0.05707 | -0.02058 |
| 7 | equal_weights | 4 | paired | -0.04158 | -0.01774 |
| 7 | exhaustive_selection | 4 | paired | -0.02446 | -0.01490 |
| 7 | forward_selection | 4 | paired | -0.02446 | -0.01490 |
| 7 | learned_weights | 4 | paired | -0.02377 | -0.00852 |
| 7 | stacking | 4 | paired | -0.01332 | -0.00426 |
| 7 | threshold | 4 | paired | -0.04158 | -0.01774 |
| 7 | top_k | 4 | paired | -0.02446 | -0.01490 |
| 8 | – | 1 | paired | -0.00623 | -0.00213 |
| 9 | backward_elimination | 5 | paired | -0.00940 | -0.00355 |
| 9 | best_party | 5 | paired | -0.01999 | -0.01207 |
| 9 | cost_aware | 5 | paired | -0.01999 | -0.01207 |
| 9 | diversity_selection | 5 | paired | -0.00940 | -0.00355 |
| 9 | dynamic_selection | 5 | paired | -0.02105 | -0.00710 |
| 9 | equal_weights | 5 | paired | -0.00940 | -0.00355 |
| 9 | exhaustive_selection | 5 | paired | -0.01999 | -0.01207 |
| 9 | forward_selection | 5 | paired | -0.01999 | -0.01207 |
| 9 | learned_weights | 5 | paired | -0.00386 | -0.00071 |
| 9 | stacking | 5 | paired | -0.00884 | -0.00355 |
| 9 | threshold | 5 | paired | -0.00940 | -0.00355 |
| 9 | top_k | 5 | paired | -0.01999 | -0.01207 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01365 | -0.00591 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02427 | -0.00804 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01606 | -0.00946 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02388 | -0.00923 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04199 | -0.01230 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02388 | -0.00923 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01744 | -0.01088 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01816 | -0.00615 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01606 | -0.00946 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01253 | -0.00662 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01613 | -0.00852 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01744 | -0.01088 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01606 | -0.00946 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0592 | 0.0112 | – | – | – |
| 2 | – | – | 0.0028 | 0.0091 | – | – | – |
| 3 | – | – | 0.0679 | – | backward_elimination 0.0170, best_party 0.0077, cost_aware 0.0079, diversity_selection 0.0147, dynamic_selection 0.0216, equal_weights 0.0218, exhaustive_selection 0.0155, forward_selection 0.0155, learned_weights 0.0212, stacking 0.0208, threshold 0.0211, top_k 0.0149 | – | – |
| 4 | – | – | 0.0555 | 0.0116 | – | – | – |
| 5 | – | – | 0.0581 | 0.0130 | – | – | – |
| 6 | – | – | 0.0029 | 0.0094 | – | – | – |
| 7 | – | – | 0.0778 | – | backward_elimination 0.0082, best_party 0.0077, cost_aware 0.0076, diversity_selection 0.0145, dynamic_selection 0.0206, equal_weights 0.0204, exhaustive_selection 0.0074, forward_selection 0.0069, learned_weights 0.0195, stacking 0.0204, threshold 0.0198, top_k 0.0075 | – | – |
| 8 | – | – | 0.0028 | 0.0094 | – | – | – |
| 9 | – | – | 0.0884 | – | backward_elimination 0.0206, best_party 0.0075, cost_aware 0.0068, diversity_selection 0.0205, dynamic_selection 0.0207, equal_weights 0.0205, exhaustive_selection 0.0083, forward_selection 0.0077, learned_weights 0.0203, stacking 0.0216, threshold 0.0208, top_k 0.0074 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
