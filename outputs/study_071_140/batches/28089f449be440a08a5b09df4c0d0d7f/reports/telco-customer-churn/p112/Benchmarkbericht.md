# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69879 | 0.78921 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69879 | 0.78921 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69879 | 0.78921 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70017 | 0.79205 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.53106 | 0.75515 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56345 | 0.75940 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69879 | 0.78921 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69879 | 0.78921 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70017 | 0.79205 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.72277 | 0.79986 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66699 | 0.78282 |
| 1 | telco-customer-churn | linear_svm | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69879 | 0.78921 |
| 2 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56917 | 0.73456 |
| 4 | telco-customer-churn | linear_svm | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.67694 | 0.76437 |
| 5 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 6 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 7 | telco-customer-churn | linear_svm | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62632 | 0.74379 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65751 | 0.76792 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65751 | 0.76792 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65751 | 0.76792 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65751 | 0.76792 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51694 | 0.75302 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.54804 | 0.76224 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65751 | 0.76792 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65751 | 0.76792 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70987 | 0.80270 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70832 | 0.79702 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66432 | 0.78850 |
| 8 | telco-customer-churn | linear_svm | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65751 | 0.76792 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69063 | 0.78495 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69063 | 0.78495 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69063 | 0.78495 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69063 | 0.78495 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.54617 | 0.76437 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57037 | 0.76650 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69063 | 0.78495 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69063 | 0.78495 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69666 | 0.79347 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.72022 | 0.80270 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66219 | 0.78921 |
| 9 | telco-customer-churn | linear_svm | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69063 | 0.78495 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.04039 | -0.01845 |
| 1 | best_party | 6 | paired | -0.04039 | -0.01845 |
| 1 | cost_aware | 6 | paired | -0.04039 | -0.01845 |
| 1 | diversity_selection | 6 | paired | -0.03902 | -0.01561 |
| 1 | dynamic_selection | 6 | paired | -0.20812 | -0.05252 |
| 1 | equal_weights | 6 | paired | -0.17573 | -0.04826 |
| 1 | exhaustive_selection | 6 | paired | -0.04039 | -0.01845 |
| 1 | forward_selection | 6 | paired | -0.04039 | -0.01845 |
| 1 | learned_weights | 6 | paired | -0.03902 | -0.01561 |
| 1 | stacking | 6 | paired | -0.01641 | -0.00781 |
| 1 | threshold | 6 | paired | -0.07219 | -0.02484 |
| 1 | top_k | 6 | paired | -0.04039 | -0.01845 |
| 3 | – | 5 | paired | -0.17254 | -0.07878 |
| 4 | – | 6 | paired | -0.06224 | -0.04329 |
| 7 | – | 2 | paired | -0.09587 | -0.05607 |
| 8 | backward_elimination | 2 | paired | -0.06468 | -0.03194 |
| 8 | best_party | 2 | paired | -0.06468 | -0.03194 |
| 8 | cost_aware | 2 | paired | -0.06468 | -0.03194 |
| 8 | diversity_selection | 2 | paired | -0.06468 | -0.03194 |
| 8 | dynamic_selection | 2 | paired | -0.20525 | -0.04684 |
| 8 | equal_weights | 2 | paired | -0.17415 | -0.03762 |
| 8 | exhaustive_selection | 2 | paired | -0.06468 | -0.03194 |
| 8 | forward_selection | 2 | paired | -0.06468 | -0.03194 |
| 8 | learned_weights | 2 | paired | -0.01233 | +0.00284 |
| 8 | stacking | 2 | paired | -0.01387 | -0.00284 |
| 8 | threshold | 2 | paired | -0.05787 | -0.01136 |
| 8 | top_k | 2 | paired | -0.06468 | -0.03194 |
| 9 | backward_elimination | 5 | paired | -0.05108 | -0.02839 |
| 9 | best_party | 5 | paired | -0.05108 | -0.02839 |
| 9 | cost_aware | 5 | paired | -0.05108 | -0.02839 |
| 9 | diversity_selection | 5 | paired | -0.05108 | -0.02839 |
| 9 | dynamic_selection | 5 | paired | -0.19555 | -0.04897 |
| 9 | equal_weights | 5 | paired | -0.17134 | -0.04684 |
| 9 | exhaustive_selection | 5 | paired | -0.05108 | -0.02839 |
| 9 | forward_selection | 5 | paired | -0.05108 | -0.02839 |
| 9 | learned_weights | 5 | paired | -0.04506 | -0.01987 |
| 9 | stacking | 5 | paired | -0.02149 | -0.01065 |
| 9 | threshold | 5 | paired | -0.07952 | -0.02413 |
| 9 | top_k | 5 | paired | -0.05108 | -0.02839 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05205 | -0.02626 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20297 | -0.04944 |
| linear_svm | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11022 | -0.05938 |
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03213 | -0.01088 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05205 | -0.02626 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01726 | -0.00710 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05205 | -0.02626 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05205 | -0.02626 |
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17374 | -0.04424 |
| linear_svm | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06986 | -0.02011 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05159 | -0.02531 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05205 | -0.02626 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05205 | -0.02626 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1025 | – | backward_elimination 0.0052, best_party 0.0034, cost_aware 0.0031, diversity_selection 0.0069, dynamic_selection 0.0176, equal_weights 0.0176, exhaustive_selection 0.0032, forward_selection 0.0030, learned_weights 0.0173, stacking 0.0176, threshold 0.0114, top_k 0.0033 | – | – |
| 2 | – | – | 0.0583 | 0.0109 | – | – | – |
| 3 | – | – | 0.0022 | 0.0059 | – | – | – |
| 4 | – | – | 0.0021 | 0.0056 | – | – | – |
| 5 | – | – | 0.0567 | 0.0122 | – | – | – |
| 6 | – | – | 0.0556 | 0.0119 | – | – | – |
| 7 | – | – | 0.0021 | 0.0055 | – | – | – |
| 8 | – | – | 0.1026 | – | backward_elimination 0.0040, best_party 0.0041, cost_aware 0.0039, diversity_selection 0.0039, dynamic_selection 0.0166, equal_weights 0.0165, exhaustive_selection 0.0038, forward_selection 0.0035, learned_weights 0.0162, stacking 0.0165, threshold 0.0105, top_k 0.0037 | – | – |
| 9 | – | – | 0.1036 | – | backward_elimination 0.0037, best_party 0.0037, cost_aware 0.0035, diversity_selection 0.0037, dynamic_selection 0.0171, equal_weights 0.0161, exhaustive_selection 0.0037, forward_selection 0.0038, learned_weights 0.0170, stacking 0.0167, threshold 0.0101, top_k 0.0035 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
