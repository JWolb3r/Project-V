# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 2 | telco-customer-churn | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 3 | telco-customer-churn | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69144 | 0.76437 |
| 4 | telco-customer-churn | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69933 | 0.78566 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70176 | 0.78424 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.70176 | 0.78424 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69933 | 0.78566 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65343 | 0.78495 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69933 | 0.78566 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69933 | 0.78566 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69933 | 0.78566 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69002 | 0.78211 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68407 | 0.78566 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69933 | 0.78566 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69933 | 0.78566 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69338 | 0.78566 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69338 | 0.78566 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69338 | 0.78566 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69338 | 0.78566 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63431 | 0.77502 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69338 | 0.78566 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69338 | 0.78566 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68422 | 0.78424 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.67989 | 0.78282 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69338 | 0.78566 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69338 | 0.78566 |
| 8 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.25411 | -0.02910 |
| 3 | – | 1 | paired | -0.00091 | +0.01916 |
| 4 | – | 8 | paired | -0.31781 | -0.07523 |
| 5 | backward_elimination | 9 | paired | -0.25411 | -0.02910 |
| 5 | best_party | 9 | paired | -0.25411 | -0.02910 |
| 5 | cost_aware | 9 | paired | -0.25411 | -0.02910 |
| 5 | diversity_selection | 9 | paired | -0.25411 | -0.02910 |
| 5 | dynamic_selection | 9 | paired | -0.25411 | -0.02910 |
| 5 | equal_weights | 9 | paired | -0.25411 | -0.02910 |
| 5 | exhaustive_selection | 9 | paired | -0.25411 | -0.02910 |
| 5 | forward_selection | 9 | paired | -0.25411 | -0.02910 |
| 5 | learned_weights | 9 | paired | -0.25411 | -0.02910 |
| 5 | stacking | 9 | paired | -0.25411 | -0.02910 |
| 5 | threshold | 9 | paired | -0.25411 | -0.02910 |
| 5 | top_k | 9 | paired | -0.25411 | -0.02910 |
| 6 | backward_elimination | 1 | paired | +0.00698 | +0.04045 |
| 6 | best_party | 1 | paired | +0.00940 | +0.03903 |
| 6 | cost_aware | 1 | paired | +0.00940 | +0.03903 |
| 6 | diversity_selection | 1 | paired | +0.00698 | +0.04045 |
| 6 | dynamic_selection | 1 | paired | -0.03893 | +0.03974 |
| 6 | equal_weights | 1 | paired | +0.00698 | +0.04045 |
| 6 | exhaustive_selection | 1 | paired | +0.00698 | +0.04045 |
| 6 | forward_selection | 1 | paired | +0.00698 | +0.04045 |
| 6 | learned_weights | 1 | paired | -0.00234 | +0.03691 |
| 6 | stacking | 1 | paired | -0.00829 | +0.04045 |
| 6 | threshold | 1 | paired | +0.00698 | +0.04045 |
| 6 | top_k | 1 | paired | +0.00698 | +0.04045 |
| 7 | backward_elimination | 8 | paired | -0.04792 | -0.02413 |
| 7 | best_party | 8 | paired | -0.04792 | -0.02413 |
| 7 | cost_aware | 8 | paired | -0.04792 | -0.02413 |
| 7 | diversity_selection | 8 | paired | -0.04792 | -0.02413 |
| 7 | dynamic_selection | 8 | paired | -0.31781 | -0.07523 |
| 7 | equal_weights | 8 | paired | -0.10699 | -0.03478 |
| 7 | exhaustive_selection | 8 | paired | -0.04792 | -0.02413 |
| 7 | forward_selection | 8 | paired | -0.04792 | -0.02413 |
| 7 | learned_weights | 8 | paired | -0.05708 | -0.02555 |
| 7 | stacking | 8 | paired | -0.06141 | -0.02697 |
| 7 | threshold | 8 | paired | -0.04792 | -0.02413 |
| 7 | top_k | 8 | paired | -0.04792 | -0.02413 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11804 | -0.00781 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10451 | -0.00591 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09754 | -0.00473 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09835 | -0.00426 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09835 | -0.00426 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09835 | -0.00426 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10794 | -0.00520 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20362 | -0.02153 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09835 | -0.00426 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09754 | -0.00473 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09835 | -0.00426 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19095 | -0.02839 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09835 | -0.00426 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.4599 | 0.0527 | – | – | – |
| 2 | – | – | 0.0700 | 0.0397 | – | 45056 | – |
| 3 | – | – | 0.1585 | 0.0352 | – | 40960 | – |
| 4 | – | – | 0.0562 | 0.0353 | – | 200704 | – |
| 5 | – | – | 0.3862 | – | backward_elimination 0.0508, best_party 0.0189, cost_aware 0.0167, diversity_selection 0.0194, dynamic_selection 0.0362, equal_weights 0.0318, exhaustive_selection 0.0170, forward_selection 0.0246, learned_weights 0.0416, stacking 0.1091, threshold 0.0511, top_k 0.0283 | 5152768 | – |
| 6 | – | – | 13.7419 | – | backward_elimination 0.0556, best_party 0.0223, cost_aware 0.0267, diversity_selection 0.0514, dynamic_selection 0.0721, equal_weights 0.0776, exhaustive_selection 0.0550, forward_selection 0.0493, learned_weights 0.0722, stacking 0.0507, threshold 0.0494, top_k 0.0637 | 6746112 | – |
| 7 | – | – | 5.4883 | – | backward_elimination 0.0273, best_party 0.0142, cost_aware 0.0158, diversity_selection 0.0158, dynamic_selection 0.0342, equal_weights 0.0578, exhaustive_selection 0.0238, forward_selection 0.0400, learned_weights 0.0789, stacking 0.0715, threshold 0.0390, top_k 0.0256 | 5537792 | – |
| 8 | – | – | 6.6205 | 0.0520 | – | – | – |
| 9 | – | – | 6.1680 | 0.0504 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
