# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73885 | 0.80837 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73885 | 0.80837 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73885 | 0.80837 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73885 | 0.80837 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71457 | 0.79631 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72573 | 0.80057 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73885 | 0.80837 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73885 | 0.80837 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73956 | 0.80908 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73089 | 0.80412 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72573 | 0.80057 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73885 | 0.80837 |
| 2 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71984 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71984 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71984 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67602 | 0.78282 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65511 | 0.77857 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66492 | 0.77786 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71984 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71984 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69812 | 0.79063 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70344 | 0.79063 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66492 | 0.77786 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71984 | 0.79986 |
| 4 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 5 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 6 | telco-customer-churn | linear_svm | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71037 | 0.79134 |
| 7 | telco-customer-churn | linear_svm | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72134 | 0.80199 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72134 | 0.80199 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72134 | 0.80199 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72134 | 0.80199 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72134 | 0.80199 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69709 | 0.79844 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71036 | 0.79844 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72134 | 0.80199 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72134 | 0.80199 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72485 | 0.80554 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72031 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71036 | 0.79844 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72134 | 0.80199 |
| 9 | telco-customer-churn | linear_svm | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66436 | 0.76934 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.00033 | +0.00071 |
| 1 | best_party | 5 | paired | -0.00033 | +0.00071 |
| 1 | cost_aware | 5 | paired | -0.00033 | +0.00071 |
| 1 | diversity_selection | 5 | paired | -0.00033 | +0.00071 |
| 1 | dynamic_selection | 5 | paired | -0.02461 | -0.01136 |
| 1 | equal_weights | 5 | paired | -0.01345 | -0.00710 |
| 1 | exhaustive_selection | 5 | paired | -0.00033 | +0.00071 |
| 1 | forward_selection | 5 | paired | -0.00033 | +0.00071 |
| 1 | learned_weights | 5 | paired | +0.00038 | +0.00142 |
| 1 | stacking | 5 | paired | -0.00829 | -0.00355 |
| 1 | threshold | 5 | paired | -0.01345 | -0.00710 |
| 1 | top_k | 5 | paired | -0.00033 | +0.00071 |
| 3 | backward_elimination | 2 | paired | -0.00235 | +0.00000 |
| 3 | best_party | 2 | paired | -0.00235 | +0.00000 |
| 3 | cost_aware | 2 | paired | -0.00235 | +0.00000 |
| 3 | diversity_selection | 2 | paired | -0.04617 | -0.01703 |
| 3 | dynamic_selection | 2 | paired | -0.06708 | -0.02129 |
| 3 | equal_weights | 2 | paired | -0.05727 | -0.02200 |
| 3 | exhaustive_selection | 2 | paired | -0.00235 | +0.00000 |
| 3 | forward_selection | 2 | paired | -0.00235 | +0.00000 |
| 3 | learned_weights | 2 | paired | -0.02407 | -0.00923 |
| 3 | stacking | 2 | paired | -0.01875 | -0.00923 |
| 3 | threshold | 2 | paired | -0.05727 | -0.02200 |
| 3 | top_k | 2 | paired | -0.00235 | +0.00000 |
| 6 | – | 5 | paired | -0.02881 | -0.01632 |
| 7 | – | 4 | paired | -0.02037 | -0.01136 |
| 8 | backward_elimination | 4 | paired | -0.02037 | -0.01136 |
| 8 | best_party | 4 | paired | -0.02037 | -0.01136 |
| 8 | cost_aware | 4 | paired | -0.02037 | -0.01136 |
| 8 | diversity_selection | 4 | paired | -0.02037 | -0.01136 |
| 8 | dynamic_selection | 4 | paired | -0.04462 | -0.01490 |
| 8 | equal_weights | 4 | paired | -0.03136 | -0.01490 |
| 8 | exhaustive_selection | 4 | paired | -0.02037 | -0.01136 |
| 8 | forward_selection | 4 | paired | -0.02037 | -0.01136 |
| 8 | learned_weights | 4 | paired | -0.01686 | -0.00781 |
| 8 | stacking | 4 | paired | -0.02140 | -0.00994 |
| 8 | threshold | 4 | paired | -0.03136 | -0.01490 |
| 8 | top_k | 4 | paired | -0.02037 | -0.01136 |
| 9 | – | 2 | paired | -0.05783 | -0.03052 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00768 | -0.00355 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00768 | -0.00355 |
| linear_svm | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03567 | -0.01940 |
| linear_svm | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00768 | -0.00355 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03403 | -0.01467 |
| linear_svm | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03403 | -0.01467 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02229 | -0.00923 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00768 | -0.00355 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04544 | -0.01585 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01615 | -0.00757 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00768 | -0.00355 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00768 | -0.00355 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01352 | -0.00520 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0736 | – | backward_elimination 0.0149, best_party 0.0117, cost_aware 0.0107, diversity_selection 0.0098, dynamic_selection 0.0269, equal_weights 0.0266, exhaustive_selection 0.0090, forward_selection 0.0090, learned_weights 0.0274, stacking 0.0267, threshold 0.0265, top_k 0.0090 | – | – |
| 2 | – | – | 0.0593 | 0.0118 | – | – | – |
| 3 | – | – | 0.0701 | – | backward_elimination 0.0090, best_party 0.0088, cost_aware 0.0087, diversity_selection 0.0171, dynamic_selection 0.0264, equal_weights 0.0235, exhaustive_selection 0.0078, forward_selection 0.0076, learned_weights 0.0235, stacking 0.0236, threshold 0.0235, top_k 0.0077 | – | – |
| 4 | – | – | 0.0602 | 0.0124 | – | – | – |
| 5 | – | – | 0.0631 | 0.0130 | – | – | – |
| 6 | – | – | 0.0035 | 0.0124 | – | – | – |
| 7 | – | – | 0.0029 | 0.0096 | – | – | – |
| 8 | – | – | 0.0770 | – | backward_elimination 0.0086, best_party 0.0084, cost_aware 0.0081, diversity_selection 0.0088, dynamic_selection 0.0229, equal_weights 0.0236, exhaustive_selection 0.0077, forward_selection 0.0074, learned_weights 0.0235, stacking 0.0230, threshold 0.0229, top_k 0.0084 | – | – |
| 9 | – | – | 0.0030 | 0.0098 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
