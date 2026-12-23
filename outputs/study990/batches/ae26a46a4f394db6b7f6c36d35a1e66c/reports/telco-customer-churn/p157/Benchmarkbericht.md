# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70057 | 0.76508 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70057 | 0.76508 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70057 | 0.76508 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70057 | 0.76508 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65809 | 0.76153 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70057 | 0.76508 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70057 | 0.76508 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66323 | 0.76224 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65146 | 0.76579 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70057 | 0.76508 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70057 | 0.76508 |
| 2 | telco-customer-churn | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68919 | 0.75656 |
| 3 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68919 | 0.75656 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68919 | 0.75656 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68919 | 0.75656 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68621 | 0.76366 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65230 | 0.76579 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68621 | 0.76366 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68919 | 0.75656 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68919 | 0.75656 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68513 | 0.76508 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.64998 | 0.76508 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68621 | 0.76366 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68919 | 0.75656 |
| 5 | telco-customer-churn | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70057 | 0.76508 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 8 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.04073 | -0.04471 |
| 1 | best_party | 8 | paired | -0.04073 | -0.04471 |
| 1 | cost_aware | 8 | paired | -0.04073 | -0.04471 |
| 1 | diversity_selection | 8 | paired | -0.04073 | -0.04471 |
| 1 | dynamic_selection | 8 | paired | -0.31781 | -0.07523 |
| 1 | equal_weights | 8 | paired | -0.08321 | -0.04826 |
| 1 | exhaustive_selection | 8 | paired | -0.04073 | -0.04471 |
| 1 | forward_selection | 8 | paired | -0.04073 | -0.04471 |
| 1 | learned_weights | 8 | paired | -0.07807 | -0.04755 |
| 1 | stacking | 8 | paired | -0.08985 | -0.04400 |
| 1 | threshold | 8 | paired | -0.04073 | -0.04471 |
| 1 | top_k | 8 | paired | -0.04073 | -0.04471 |
| 2 | – | 9 | paired | +0.01160 | -0.00710 |
| 4 | backward_elimination | 9 | paired | +0.01160 | -0.00710 |
| 4 | best_party | 9 | paired | +0.01160 | -0.00710 |
| 4 | cost_aware | 9 | paired | +0.01160 | -0.00710 |
| 4 | diversity_selection | 9 | paired | +0.00862 | +0.00000 |
| 4 | dynamic_selection | 9 | paired | -0.02530 | +0.00213 |
| 4 | equal_weights | 9 | paired | +0.00862 | +0.00000 |
| 4 | exhaustive_selection | 9 | paired | +0.01160 | -0.00710 |
| 4 | forward_selection | 9 | paired | +0.01160 | -0.00710 |
| 4 | learned_weights | 9 | paired | +0.00754 | +0.00142 |
| 4 | stacking | 9 | paired | -0.02762 | +0.00142 |
| 4 | threshold | 9 | paired | +0.00862 | +0.00000 |
| 4 | top_k | 9 | paired | +0.01160 | -0.00710 |
| 5 | – | 3 | paired | -0.26887 | -0.01065 |
| 6 | – | 8 | paired | -0.04073 | -0.04471 |
| 7 | backward_elimination | 3 | paired | -0.26887 | -0.01065 |
| 7 | best_party | 3 | paired | -0.26887 | -0.01065 |
| 7 | cost_aware | 3 | paired | -0.26887 | -0.01065 |
| 7 | diversity_selection | 3 | paired | -0.26887 | -0.01065 |
| 7 | dynamic_selection | 3 | paired | -0.26887 | -0.01065 |
| 7 | equal_weights | 3 | paired | -0.26887 | -0.01065 |
| 7 | exhaustive_selection | 3 | paired | -0.26887 | -0.01065 |
| 7 | forward_selection | 3 | paired | -0.26887 | -0.01065 |
| 7 | learned_weights | 3 | paired | -0.26887 | -0.01065 |
| 7 | stacking | 3 | paired | -0.26887 | -0.01065 |
| 7 | threshold | 3 | paired | -0.26887 | -0.01065 |
| 7 | top_k | 3 | paired | -0.26887 | -0.01065 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.12878 | -0.01774 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.20400 | -0.02792 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.11314 | -0.01893 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.09933 | -0.02082 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.09933 | -0.02082 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.11449 | -0.01964 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.09933 | -0.02082 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.09933 | -0.02082 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.09933 | -0.02082 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.10033 | -0.01845 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.09933 | -0.02082 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.10033 | -0.01845 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.09933 | -0.02082 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.5562 | – | backward_elimination 0.1247, best_party 0.0695, cost_aware 0.1076, diversity_selection 0.0825, dynamic_selection 0.1322, equal_weights 0.1384, exhaustive_selection 0.0702, forward_selection 0.0718, learned_weights 0.1126, stacking 0.1660, threshold 0.0538, top_k 0.0615 | 6000640 | – |
| 2 | – | – | 0.0608 | 0.0667 | – | 221184 | – |
| 3 | – | – | 6.9963 | 0.0497 | – | – | – |
| 4 | – | – | 12.7677 | – | backward_elimination 0.0460, best_party 0.0788, cost_aware 0.0853, diversity_selection 0.1244, dynamic_selection 0.1133, equal_weights 0.1052, exhaustive_selection 0.0500, forward_selection 0.0784, learned_weights 0.0932, stacking 0.0918, threshold 0.1013, top_k 0.0508 | 6545408 | – |
| 5 | – | – | 0.0399 | 0.0647 | – | 184320 | – |
| 6 | – | – | 0.2391 | 0.0977 | – | 344064 | – |
| 7 | – | – | 0.6031 | – | backward_elimination 0.0561, best_party 0.0527, cost_aware 0.0661, diversity_selection 0.0357, dynamic_selection 0.0705, equal_weights 0.0539, exhaustive_selection 0.0479, forward_selection 0.0412, learned_weights 0.0910, stacking 0.0621, threshold 0.0757, top_k 0.0353 | 6643712 | – |
| 8 | – | – | 6.2206 | 0.1180 | – | – | – |
| 9 | – | – | 4.8387 | 0.0682 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
