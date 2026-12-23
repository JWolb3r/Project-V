# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.63837 | 0.73385 |
| 3 | telco-customer-churn | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68888 | 0.76721 |
| 3 | telco-customer-churn | knn | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68888 | 0.76721 |
| 3 | telco-customer-churn | knn | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68888 | 0.76721 |
| 3 | telco-customer-churn | knn | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69468 | 0.78921 |
| 3 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67169 | 0.78424 |
| 3 | telco-customer-churn | knn | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70696 | 0.78779 |
| 3 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68888 | 0.76721 |
| 3 | telco-customer-churn | knn | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68888 | 0.76721 |
| 3 | telco-customer-churn | knn | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69721 | 0.78141 |
| 3 | telco-customer-churn | knn | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68399 | 0.78637 |
| 3 | telco-customer-churn | knn | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70696 | 0.78779 |
| 3 | telco-customer-churn | knn | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68888 | 0.76721 |
| 4 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 5 | telco-customer-churn | knn | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71595 | 0.80412 |
| 5 | telco-customer-churn | knn | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72393 | 0.79702 |
| 5 | telco-customer-churn | knn | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72393 | 0.79702 |
| 5 | telco-customer-churn | knn | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72393 | 0.79702 |
| 5 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68148 | 0.79631 |
| 5 | telco-customer-churn | knn | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71595 | 0.80412 |
| 5 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72393 | 0.79702 |
| 5 | telco-customer-churn | knn | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72393 | 0.79702 |
| 5 | telco-customer-churn | knn | 123 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72304 | 0.80554 |
| 5 | telco-customer-churn | knn | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71407 | 0.80625 |
| 5 | telco-customer-churn | knn | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70702 | 0.79773 |
| 5 | telco-customer-churn | knn | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72393 | 0.79702 |
| 6 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 7 | telco-customer-churn | knn | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69071 | 0.76792 |
| 8 | telco-customer-churn | knn | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67998 | 0.78211 |
| 8 | telco-customer-churn | knn | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69802 | 0.78495 |
| 8 | telco-customer-churn | knn | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69802 | 0.78495 |
| 8 | telco-customer-churn | knn | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69802 | 0.78495 |
| 8 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.62318 | 0.77218 |
| 8 | telco-customer-churn | knn | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67998 | 0.78211 |
| 8 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67998 | 0.78211 |
| 8 | telco-customer-churn | knn | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69802 | 0.78495 |
| 8 | telco-customer-churn | knn | 42 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68006 | 0.78141 |
| 8 | telco-customer-churn | knn | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67467 | 0.78566 |
| 8 | telco-customer-churn | knn | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67998 | 0.78211 |
| 8 | telco-customer-churn | knn | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67998 | 0.78211 |
| 9 | telco-customer-churn | knn | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67886 | 0.76792 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.05742 | -0.03052 |
| 3 | backward_elimination | 6 | paired | -0.01957 | -0.01136 |
| 3 | best_party | 6 | paired | -0.01957 | -0.01136 |
| 3 | cost_aware | 6 | paired | -0.01957 | -0.01136 |
| 3 | diversity_selection | 6 | paired | -0.01376 | +0.01065 |
| 3 | dynamic_selection | 6 | paired | -0.03676 | +0.00568 |
| 3 | equal_weights | 6 | paired | -0.00148 | +0.00923 |
| 3 | exhaustive_selection | 6 | paired | -0.01957 | -0.01136 |
| 3 | forward_selection | 6 | paired | -0.01957 | -0.01136 |
| 3 | learned_weights | 6 | paired | -0.01124 | +0.00284 |
| 3 | stacking | 6 | paired | -0.02445 | +0.00781 |
| 3 | threshold | 6 | paired | -0.00148 | +0.00923 |
| 3 | top_k | 6 | paired | -0.01957 | -0.01136 |
| 5 | backward_elimination | 4 | paired | +0.01399 | +0.02839 |
| 5 | best_party | 4 | paired | +0.02197 | +0.02129 |
| 5 | cost_aware | 4 | paired | +0.02197 | +0.02129 |
| 5 | diversity_selection | 4 | paired | +0.02197 | +0.02129 |
| 5 | dynamic_selection | 4 | paired | -0.02048 | +0.02058 |
| 5 | equal_weights | 4 | paired | +0.01399 | +0.02839 |
| 5 | exhaustive_selection | 4 | paired | +0.02197 | +0.02129 |
| 5 | forward_selection | 4 | paired | +0.02197 | +0.02129 |
| 5 | learned_weights | 4 | paired | +0.02108 | +0.02981 |
| 5 | stacking | 4 | paired | +0.01211 | +0.03052 |
| 5 | threshold | 4 | paired | +0.00507 | +0.02200 |
| 5 | top_k | 4 | paired | +0.02197 | +0.02129 |
| 7 | – | 6 | paired | -0.01774 | -0.01065 |
| 8 | backward_elimination | 1 | paired | -0.01581 | +0.01774 |
| 8 | best_party | 1 | paired | +0.00223 | +0.02058 |
| 8 | cost_aware | 1 | paired | +0.00223 | +0.02058 |
| 8 | diversity_selection | 1 | paired | +0.00223 | +0.02058 |
| 8 | dynamic_selection | 1 | paired | -0.07261 | +0.00781 |
| 8 | equal_weights | 1 | paired | -0.01581 | +0.01774 |
| 8 | exhaustive_selection | 1 | paired | -0.01581 | +0.01774 |
| 8 | forward_selection | 1 | paired | +0.00223 | +0.02058 |
| 8 | learned_weights | 1 | paired | -0.01573 | +0.01703 |
| 8 | stacking | 1 | paired | -0.02112 | +0.02129 |
| 8 | threshold | 1 | paired | -0.01581 | +0.01774 |
| 8 | top_k | 1 | paired | -0.01581 | +0.01774 |
| 9 | – | 4 | paired | -0.02309 | -0.00781 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00196 | +0.01656 |
| knn | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00408 | +0.01632 |
| knn | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00154 | +0.01017 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00348 | +0.01751 |
| knn | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00447 | +0.00923 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04328 | +0.01136 |
| knn | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03275 | -0.01632 |
| knn | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00110 | +0.01845 |
| knn | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01115 | +0.01987 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00447 | +0.00923 |
| knn | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00154 | +0.01017 |
| knn | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00154 | +0.01017 |
| knn | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00713 | +0.01159 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1160 | 0.1073 | – | – | – |
| 2 | – | – | 0.0220 | 0.0694 | – | 212992 | – |
| 3 | – | – | 0.1548 | – | backward_elimination 0.0760, best_party 0.0582, cost_aware 0.0718, diversity_selection 0.2898, dynamic_selection 0.1633, equal_weights 0.1689, exhaustive_selection 0.0583, forward_selection 0.0785, learned_weights 0.2023, stacking 0.2091, threshold 0.1728, top_k 0.0698 | 6266880 | – |
| 4 | – | – | 0.1360 | 0.1091 | – | – | – |
| 5 | – | – | 0.1973 | – | backward_elimination 0.2146, best_party 0.0600, cost_aware 0.0606, diversity_selection 0.0648, dynamic_selection 0.2052, equal_weights 0.1943, exhaustive_selection 0.0646, forward_selection 0.0639, learned_weights 0.1958, stacking 0.1933, threshold 0.1092, top_k 0.0481 | 5300224 | – |
| 6 | – | – | 0.1156 | 0.0867 | – | – | – |
| 7 | – | – | 0.0381 | 0.0628 | – | 69632 | – |
| 8 | – | – | 0.1912 | – | backward_elimination 0.1578, best_party 0.0665, cost_aware 0.0711, diversity_selection 0.0537, dynamic_selection 0.2486, equal_weights 0.2073, exhaustive_selection 0.2330, forward_selection 0.0721, learned_weights 0.2014, stacking 0.1981, threshold 0.1659, top_k 0.1767 | 6815744 | – |
| 9 | – | – | 0.0184 | 0.0697 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
