# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73041 | 0.80199 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73860 | 0.81405 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73860 | 0.81405 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73860 | 0.81405 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73860 | 0.81405 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69329 | 0.79844 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71627 | 0.80057 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73860 | 0.81405 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73860 | 0.81405 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73675 | 0.81334 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72384 | 0.80696 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71627 | 0.80057 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73860 | 0.81405 |
| 4 | telco-customer-churn | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73860 | 0.81405 |
| 5 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 6 | telco-customer-churn | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72828 | 0.80837 |
| 7 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72054 | 0.80057 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72828 | 0.80837 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72828 | 0.80837 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72054 | 0.80057 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69577 | 0.79631 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72054 | 0.80057 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72054 | 0.80057 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72054 | 0.80057 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71342 | 0.79702 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71665 | 0.79844 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72054 | 0.80057 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72054 | 0.80057 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73937 | 0.80837 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.74283 | 0.80979 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.74283 | 0.80979 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73937 | 0.80837 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73063 | 0.80554 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73937 | 0.80837 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73937 | 0.80837 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73937 | 0.80837 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.74252 | 0.81050 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73331 | 0.80767 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73937 | 0.80837 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73937 | 0.80837 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.00877 | -0.00568 |
| 3 | backward_elimination | 5 | paired | -0.00311 | +0.00071 |
| 3 | best_party | 5 | paired | -0.00311 | +0.00071 |
| 3 | cost_aware | 5 | paired | -0.00311 | +0.00071 |
| 3 | diversity_selection | 5 | paired | -0.00311 | +0.00071 |
| 3 | dynamic_selection | 5 | paired | -0.04843 | -0.01490 |
| 3 | equal_weights | 5 | paired | -0.02544 | -0.01278 |
| 3 | exhaustive_selection | 5 | paired | -0.00311 | +0.00071 |
| 3 | forward_selection | 5 | paired | -0.00311 | +0.00071 |
| 3 | learned_weights | 5 | paired | -0.00496 | +0.00000 |
| 3 | stacking | 5 | paired | -0.01788 | -0.00639 |
| 3 | threshold | 5 | paired | -0.02544 | -0.01278 |
| 3 | top_k | 5 | paired | -0.00311 | +0.00071 |
| 4 | – | 5 | paired | -0.00311 | +0.00071 |
| 6 | – | 1 | paired | +0.00608 | +0.00852 |
| 8 | backward_elimination | 1 | paired | -0.00165 | +0.00071 |
| 8 | best_party | 1 | paired | +0.00608 | +0.00852 |
| 8 | cost_aware | 1 | paired | +0.00608 | +0.00852 |
| 8 | diversity_selection | 1 | paired | -0.00165 | +0.00071 |
| 8 | dynamic_selection | 1 | paired | -0.02643 | -0.00355 |
| 8 | equal_weights | 1 | paired | -0.00165 | +0.00071 |
| 8 | exhaustive_selection | 1 | paired | -0.00165 | +0.00071 |
| 8 | forward_selection | 1 | paired | -0.00165 | +0.00071 |
| 8 | learned_weights | 1 | paired | -0.00877 | -0.00284 |
| 8 | stacking | 1 | paired | -0.00554 | -0.00142 |
| 8 | threshold | 1 | paired | -0.00165 | +0.00071 |
| 8 | top_k | 1 | paired | -0.00165 | +0.00071 |
| 9 | backward_elimination | 7 | paired | +0.00019 | +0.00071 |
| 9 | best_party | 7 | paired | +0.00365 | +0.00213 |
| 9 | cost_aware | 7 | paired | +0.00365 | +0.00213 |
| 9 | diversity_selection | 7 | paired | +0.00019 | +0.00071 |
| 9 | dynamic_selection | 7 | paired | -0.00855 | -0.00213 |
| 9 | equal_weights | 7 | paired | +0.00019 | +0.00071 |
| 9 | exhaustive_selection | 7 | paired | +0.00019 | +0.00071 |
| 9 | forward_selection | 7 | paired | +0.00019 | +0.00071 |
| 9 | learned_weights | 7 | paired | +0.00334 | +0.00284 |
| 9 | stacking | 7 | paired | -0.00588 | +0.00000 |
| 9 | threshold | 7 | paired | +0.00019 | +0.00071 |
| 9 | top_k | 7 | paired | +0.00019 | +0.00071 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00346 | -0.00000 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00897 | -0.00379 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00977 | -0.00260 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00153 | +0.00071 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00193 | +0.00118 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00897 | -0.00379 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02780 | -0.00686 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00221 | +0.00379 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00221 | +0.00379 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00153 | +0.00071 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00153 | +0.00071 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00153 | +0.00071 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00153 | +0.00071 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0622 | 0.0120 | – | – | – |
| 2 | – | – | 0.0036 | 0.0157 | – | – | – |
| 3 | – | – | 0.0549 | – | backward_elimination 0.0099, best_party 0.0090, cost_aware 0.0093, diversity_selection 0.0090, dynamic_selection 0.0184, equal_weights 0.0178, exhaustive_selection 0.0088, forward_selection 0.0090, learned_weights 0.0177, stacking 0.0177, threshold 0.0182, top_k 0.0088 | – | – |
| 4 | – | – | 0.0033 | 0.0114 | – | – | – |
| 5 | – | – | 0.0887 | 0.0137 | – | – | – |
| 6 | – | – | 0.0034 | 0.0113 | – | – | – |
| 7 | – | – | 0.0674 | 0.0122 | – | – | – |
| 8 | – | – | 0.0648 | – | backward_elimination 0.0182, best_party 0.0094, cost_aware 0.0091, diversity_selection 0.0172, dynamic_selection 0.0174, equal_weights 0.0179, exhaustive_selection 0.0176, forward_selection 0.0178, learned_weights 0.0180, stacking 0.0186, threshold 0.0182, top_k 0.0184 | – | – |
| 9 | – | – | 0.0586 | – | backward_elimination 0.0202, best_party 0.0097, cost_aware 0.0094, diversity_selection 0.0186, dynamic_selection 0.0192, equal_weights 0.0189, exhaustive_selection 0.0182, forward_selection 0.0185, learned_weights 0.0181, stacking 0.0190, threshold 0.0186, top_k 0.0184 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
