# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62356 | 0.75231 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71934 | 0.80057 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71934 | 0.80057 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71934 | 0.80057 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71934 | 0.80057 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67402 | 0.79773 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69761 | 0.80128 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71934 | 0.80057 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71934 | 0.80057 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72454 | 0.80767 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.73106 | 0.80767 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70358 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71934 | 0.80057 |
| 4 | telco-customer-churn | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63262 | 0.77076 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70873 | 0.79347 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70873 | 0.79347 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70873 | 0.79347 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70873 | 0.79347 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60474 | 0.77289 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64483 | 0.78211 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70873 | 0.79347 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70873 | 0.79347 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70085 | 0.79347 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71258 | 0.79489 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.66661 | 0.78708 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70873 | 0.79347 |
| 6 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 7 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69108 | 0.78992 |
| 7 | telco-customer-churn | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.65479 | 0.75444 |
| 7 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.65479 | 0.75444 |
| 7 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.68088 | 0.78070 |
| 7 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59012 | 0.76792 |
| 7 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64263 | 0.77857 |
| 7 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69108 | 0.78992 |
| 7 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.65479 | 0.75444 |
| 7 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.68542 | 0.78708 |
| 7 | telco-customer-churn | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72768 | 0.80199 |
| 7 | telco-customer-churn | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67031 | 0.78637 |
| 7 | telco-customer-churn | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.65479 | 0.75444 |
| 8 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 9 | telco-customer-churn | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63962 | 0.76437 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.11562 | -0.05536 |
| 3 | backward_elimination | 6 | paired | -0.02237 | -0.01278 |
| 3 | best_party | 6 | paired | -0.02237 | -0.01278 |
| 3 | cost_aware | 6 | paired | -0.02237 | -0.01278 |
| 3 | diversity_selection | 6 | paired | -0.02237 | -0.01278 |
| 3 | dynamic_selection | 6 | paired | -0.06770 | -0.01561 |
| 3 | equal_weights | 6 | paired | -0.04411 | -0.01207 |
| 3 | exhaustive_selection | 6 | paired | -0.02237 | -0.01278 |
| 3 | forward_selection | 6 | paired | -0.02237 | -0.01278 |
| 3 | learned_weights | 6 | paired | -0.01717 | -0.00568 |
| 3 | stacking | 6 | paired | -0.01066 | -0.00568 |
| 3 | threshold | 6 | paired | -0.03813 | -0.01348 |
| 3 | top_k | 6 | paired | -0.02237 | -0.01278 |
| 4 | – | 6 | paired | -0.10910 | -0.04258 |
| 5 | backward_elimination | 1 | paired | -0.01346 | -0.00639 |
| 5 | best_party | 1 | paired | -0.01346 | -0.00639 |
| 5 | cost_aware | 1 | paired | -0.01346 | -0.00639 |
| 5 | diversity_selection | 1 | paired | -0.01346 | -0.00639 |
| 5 | dynamic_selection | 1 | paired | -0.11745 | -0.02697 |
| 5 | equal_weights | 1 | paired | -0.07736 | -0.01774 |
| 5 | exhaustive_selection | 1 | paired | -0.01346 | -0.00639 |
| 5 | forward_selection | 1 | paired | -0.01346 | -0.00639 |
| 5 | learned_weights | 1 | paired | -0.02134 | -0.00639 |
| 5 | stacking | 1 | paired | -0.00961 | -0.00497 |
| 5 | threshold | 1 | paired | -0.05558 | -0.01278 |
| 5 | top_k | 1 | paired | -0.01346 | -0.00639 |
| 7 | backward_elimination | 8 | paired | -0.04810 | -0.01774 |
| 7 | best_party | 8 | paired | -0.08439 | -0.05323 |
| 7 | cost_aware | 8 | paired | -0.08439 | -0.05323 |
| 7 | diversity_selection | 8 | paired | -0.05830 | -0.02697 |
| 7 | dynamic_selection | 8 | paired | -0.14906 | -0.03974 |
| 7 | equal_weights | 8 | paired | -0.09655 | -0.02910 |
| 7 | exhaustive_selection | 8 | paired | -0.04810 | -0.01774 |
| 7 | forward_selection | 8 | paired | -0.08439 | -0.05323 |
| 7 | learned_weights | 8 | paired | -0.05376 | -0.02058 |
| 7 | stacking | 8 | paired | -0.01150 | -0.00568 |
| 7 | threshold | 8 | paired | -0.06887 | -0.02129 |
| 7 | top_k | 8 | paired | -0.08439 | -0.05323 |
| 9 | – | 1 | paired | -0.08257 | -0.03549 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05420 | -0.01585 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.11140 | -0.02744 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03138 | -0.01538 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04007 | -0.02413 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04007 | -0.02413 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.07267 | -0.01964 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03076 | -0.01088 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02798 | -0.01230 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10243 | -0.04448 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01059 | -0.00544 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04007 | -0.02413 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04007 | -0.02413 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02798 | -0.01230 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0577 | 0.0109 | – | – | – |
| 2 | – | – | 0.0026 | 0.0088 | – | – | – |
| 3 | – | – | 0.1106 | – | backward_elimination 0.0067, best_party 0.0063, cost_aware 0.0058, diversity_selection 0.0058, dynamic_selection 0.0250, equal_weights 0.0249, exhaustive_selection 0.0052, forward_selection 0.0055, learned_weights 0.0271, stacking 0.0271, threshold 0.0215, top_k 0.0056 | – | – |
| 4 | – | – | 0.0029 | 0.0078 | – | – | – |
| 5 | – | – | 0.1052 | – | backward_elimination 0.0058, best_party 0.0057, cost_aware 0.0054, diversity_selection 0.0055, dynamic_selection 0.0265, equal_weights 0.0270, exhaustive_selection 0.0052, forward_selection 0.0057, learned_weights 0.0259, stacking 0.0264, threshold 0.0216, top_k 0.0055 | – | – |
| 6 | – | – | 0.0547 | 0.0113 | – | – | – |
| 7 | – | – | 0.1100 | – | backward_elimination 0.0110, best_party 0.0054, cost_aware 0.0050, diversity_selection 0.0108, dynamic_selection 0.0266, equal_weights 0.0258, exhaustive_selection 0.0117, forward_selection 0.0049, learned_weights 0.0262, stacking 0.0258, threshold 0.0216, top_k 0.0055 | – | – |
| 8 | – | – | 0.0593 | 0.0110 | – | – | – |
| 9 | – | – | 0.0025 | 0.0071 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
