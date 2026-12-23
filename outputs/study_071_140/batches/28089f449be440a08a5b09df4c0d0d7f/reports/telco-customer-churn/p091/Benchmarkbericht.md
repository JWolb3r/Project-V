# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71258 | 0.79489 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71258 | 0.79489 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71258 | 0.79489 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71258 | 0.79489 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70878 | 0.79418 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67643 | 0.78495 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70878 | 0.79418 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71258 | 0.79489 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71258 | 0.79489 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71543 | 0.79844 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71404 | 0.79702 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70878 | 0.79418 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71258 | 0.79489 |
| 4 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 5 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72734 | 0.79560 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72734 | 0.79560 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72734 | 0.79560 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73181 | 0.80341 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70154 | 0.79418 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73181 | 0.80341 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72734 | 0.79560 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72734 | 0.79560 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73481 | 0.80483 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73586 | 0.80696 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73181 | 0.80341 |
| 6 | telco-customer-churn | linear_svm | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72734 | 0.79560 |
| 7 | telco-customer-churn | linear_svm | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72504 | 0.79986 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72334 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71874 | 0.80057 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71874 | 0.80057 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72334 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70638 | 0.79986 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72334 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72334 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72334 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71874 | 0.80057 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71813 | 0.80057 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72334 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72334 | 0.80341 |
| 9 | telco-customer-churn | linear_svm | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71874 | 0.80057 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.00961 | -0.00497 |
| 3 | backward_elimination | 1 | paired | -0.00961 | -0.00497 |
| 3 | best_party | 1 | paired | -0.00961 | -0.00497 |
| 3 | cost_aware | 1 | paired | -0.00961 | -0.00497 |
| 3 | diversity_selection | 1 | paired | -0.01341 | -0.00568 |
| 3 | dynamic_selection | 1 | paired | -0.04576 | -0.01490 |
| 3 | equal_weights | 1 | paired | -0.01341 | -0.00568 |
| 3 | exhaustive_selection | 1 | paired | -0.00961 | -0.00497 |
| 3 | forward_selection | 1 | paired | -0.00961 | -0.00497 |
| 3 | learned_weights | 1 | paired | -0.00676 | -0.00142 |
| 3 | stacking | 1 | paired | -0.00815 | -0.00284 |
| 3 | threshold | 1 | paired | -0.01341 | -0.00568 |
| 3 | top_k | 1 | paired | -0.00961 | -0.00497 |
| 6 | backward_elimination | 5 | paired | -0.01184 | -0.01207 |
| 6 | best_party | 5 | paired | -0.01184 | -0.01207 |
| 6 | cost_aware | 5 | paired | -0.01184 | -0.01207 |
| 6 | diversity_selection | 5 | paired | -0.00737 | -0.00426 |
| 6 | dynamic_selection | 5 | paired | -0.03764 | -0.01348 |
| 6 | equal_weights | 5 | paired | -0.00737 | -0.00426 |
| 6 | exhaustive_selection | 5 | paired | -0.01184 | -0.01207 |
| 6 | forward_selection | 5 | paired | -0.01184 | -0.01207 |
| 6 | learned_weights | 5 | paired | -0.00437 | -0.00284 |
| 6 | stacking | 5 | paired | -0.00332 | -0.00071 |
| 6 | threshold | 5 | paired | -0.00737 | -0.00426 |
| 6 | top_k | 5 | paired | -0.01184 | -0.01207 |
| 7 | – | 5 | paired | -0.01414 | -0.00781 |
| 8 | backward_elimination | 4 | paired | -0.01838 | -0.00994 |
| 8 | best_party | 4 | paired | -0.02298 | -0.01278 |
| 8 | cost_aware | 4 | paired | -0.02298 | -0.01278 |
| 8 | diversity_selection | 4 | paired | -0.01838 | -0.00994 |
| 8 | dynamic_selection | 4 | paired | -0.03533 | -0.01348 |
| 8 | equal_weights | 4 | paired | -0.01838 | -0.00994 |
| 8 | exhaustive_selection | 4 | paired | -0.01838 | -0.00994 |
| 8 | forward_selection | 4 | paired | -0.01838 | -0.00994 |
| 8 | learned_weights | 4 | paired | -0.02298 | -0.01278 |
| 8 | stacking | 4 | paired | -0.02359 | -0.01278 |
| 8 | threshold | 4 | paired | -0.01838 | -0.00994 |
| 8 | top_k | 4 | paired | -0.01838 | -0.00994 |
| 9 | – | 4 | paired | -0.02298 | -0.01278 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01328 | -0.00899 |
| linear_svm | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01558 | -0.00852 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01328 | -0.00899 |
| linear_svm | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01481 | -0.00994 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01305 | -0.00662 |
| linear_svm | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01305 | -0.00662 |
| linear_svm | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01137 | -0.00568 |
| linear_svm | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01481 | -0.00994 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03958 | -0.01396 |
| linear_svm | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01328 | -0.00899 |
| linear_svm | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01169 | -0.00544 |
| linear_svm | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01305 | -0.00662 |
| linear_svm | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01328 | -0.00899 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0570 | 0.0109 | – | – | – |
| 2 | – | – | 0.0031 | 0.0107 | – | – | – |
| 3 | – | – | 0.0553 | – | backward_elimination 0.0097, best_party 0.0100, cost_aware 0.0097, diversity_selection 0.0177, dynamic_selection 0.0165, equal_weights 0.0169, exhaustive_selection 0.0092, forward_selection 0.0086, learned_weights 0.0170, stacking 0.0170, threshold 0.0169, top_k 0.0094 | – | – |
| 4 | – | – | 0.0593 | 0.0119 | – | – | – |
| 5 | – | – | 0.0567 | 0.0109 | – | – | – |
| 6 | – | – | 0.0523 | – | backward_elimination 0.0088, best_party 0.0084, cost_aware 0.0090, diversity_selection 0.0154, dynamic_selection 0.0158, equal_weights 0.0155, exhaustive_selection 0.0084, forward_selection 0.0086, learned_weights 0.0159, stacking 0.0160, threshold 0.0162, top_k 0.0081 | – | – |
| 7 | – | – | 0.0029 | 0.0092 | – | – | – |
| 8 | – | – | 0.0565 | – | backward_elimination 0.0159, best_party 0.0073, cost_aware 0.0074, diversity_selection 0.0147, dynamic_selection 0.0147, equal_weights 0.0153, exhaustive_selection 0.0144, forward_selection 0.0150, learned_weights 0.0149, stacking 0.0149, threshold 0.0146, top_k 0.0152 | – | – |
| 9 | – | – | 0.0027 | 0.0089 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
