# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71091 | 0.79702 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71091 | 0.79702 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71091 | 0.79702 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71091 | 0.79702 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71091 | 0.79702 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71091 | 0.79702 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71091 | 0.79702 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70957 | 0.79631 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71091 | 0.79702 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71091 | 0.79702 |
| 2 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 3 | telco-customer-churn | neural_network | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65542 | 0.75515 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65542 | 0.75515 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65542 | 0.75515 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65542 | 0.75515 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65542 | 0.75515 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65542 | 0.75515 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65542 | 0.75515 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65273 | 0.76721 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65357 | 0.76721 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65542 | 0.75515 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65542 | 0.75515 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72906 | 0.79844 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72906 | 0.79844 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72906 | 0.79844 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72906 | 0.79844 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57969 | 0.77076 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61639 | 0.77360 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72906 | 0.79844 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72906 | 0.79844 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73354 | 0.80625 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72837 | 0.80554 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72906 | 0.79844 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72906 | 0.79844 |
| 6 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 7 | telco-customer-churn | neural_network | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 8 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |
| 9 | telco-customer-churn | neural_network | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.03039 | -0.01278 |
| 1 | best_party | 6 | paired | -0.03039 | -0.01278 |
| 1 | cost_aware | 6 | paired | -0.03039 | -0.01278 |
| 1 | diversity_selection | 6 | paired | -0.03039 | -0.01278 |
| 1 | dynamic_selection | 6 | paired | -0.31781 | -0.07523 |
| 1 | equal_weights | 6 | paired | -0.31781 | -0.07523 |
| 1 | exhaustive_selection | 6 | paired | -0.03039 | -0.01278 |
| 1 | forward_selection | 6 | paired | -0.03039 | -0.01278 |
| 1 | learned_weights | 6 | paired | -0.03039 | -0.01278 |
| 1 | stacking | 6 | paired | -0.03173 | -0.01348 |
| 1 | threshold | 6 | paired | -0.03039 | -0.01278 |
| 1 | top_k | 6 | paired | -0.03039 | -0.01278 |
| 3 | – | 2 | paired | -0.03694 | +0.00994 |
| 4 | backward_elimination | 2 | paired | -0.03694 | +0.00994 |
| 4 | best_party | 2 | paired | -0.03694 | +0.00994 |
| 4 | cost_aware | 2 | paired | -0.03694 | +0.00994 |
| 4 | diversity_selection | 2 | paired | -0.03694 | +0.00994 |
| 4 | dynamic_selection | 2 | paired | -0.26887 | -0.01065 |
| 4 | equal_weights | 2 | paired | -0.26887 | -0.01065 |
| 4 | exhaustive_selection | 2 | paired | -0.03694 | +0.00994 |
| 4 | forward_selection | 2 | paired | -0.03694 | +0.00994 |
| 4 | learned_weights | 2 | paired | -0.03963 | +0.02200 |
| 4 | stacking | 2 | paired | -0.03879 | +0.02200 |
| 4 | threshold | 2 | paired | -0.03694 | +0.00994 |
| 4 | top_k | 2 | paired | -0.03694 | +0.00994 |
| 5 | backward_elimination | 8 | paired | +0.05147 | +0.03478 |
| 5 | best_party | 8 | paired | +0.05147 | +0.03478 |
| 5 | cost_aware | 8 | paired | +0.05147 | +0.03478 |
| 5 | diversity_selection | 8 | paired | +0.05147 | +0.03478 |
| 5 | dynamic_selection | 8 | paired | -0.09791 | +0.00710 |
| 5 | equal_weights | 8 | paired | -0.06121 | +0.00994 |
| 5 | exhaustive_selection | 8 | paired | +0.05147 | +0.03478 |
| 5 | forward_selection | 8 | paired | +0.05147 | +0.03478 |
| 5 | learned_weights | 8 | paired | +0.05595 | +0.04258 |
| 5 | stacking | 8 | paired | +0.05077 | +0.04187 |
| 5 | threshold | 8 | paired | +0.05147 | +0.03478 |
| 5 | top_k | 8 | paired | +0.05147 | +0.03478 |
| 7 | – | 6 | paired | -0.31781 | -0.07523 |
| 9 | – | 8 | paired | -0.25411 | -0.02910 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00529 | +0.01065 |
| neural_network | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00529 | +0.01065 |
| neural_network | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00529 | +0.01065 |
| neural_network | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00529 | +0.01065 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00529 | +0.01065 |
| neural_network | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.21596 | -0.02531 |
| neural_network | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.20295 | -0.03146 |
| neural_network | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00529 | +0.01065 |
| neural_network | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00658 | +0.01680 |
| neural_network | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00469 | +0.01727 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.22820 | -0.02626 |
| neural_network | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00529 | +0.01065 |
| neural_network | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00529 | +0.01065 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.5643 | – | backward_elimination 0.0581, best_party 0.0567, cost_aware 0.0501, diversity_selection 0.0556, dynamic_selection 0.1750, equal_weights 0.1792, exhaustive_selection 0.0660, forward_selection 0.0753, learned_weights 0.1994, stacking 0.1975, threshold 0.0527, top_k 0.0513 | 6545408 | – |
| 2 | – | – | 6.0069 | 0.0565 | – | – | – |
| 3 | – | – | 0.0344 | 0.0519 | – | 57344 | – |
| 4 | – | – | 6.3016 | – | backward_elimination 0.0615, best_party 0.0589, cost_aware 0.0515, diversity_selection 0.0588, dynamic_selection 0.1489, equal_weights 0.1284, exhaustive_selection 0.0793, forward_selection 0.0851, learned_weights 0.1949, stacking 0.1787, threshold 0.0798, top_k 0.0480 | 6656000 | – |
| 5 | – | – | 13.4501 | – | backward_elimination 0.0516, best_party 0.0647, cost_aware 0.0350, diversity_selection 0.0550, dynamic_selection 0.1927, equal_weights 0.1899, exhaustive_selection 0.0530, forward_selection 0.0582, learned_weights 0.1856, stacking 0.1469, threshold 0.0774, top_k 0.0677 | 6574080 | – |
| 6 | – | – | 7.7299 | 0.0528 | – | – | – |
| 7 | – | – | 0.0252 | 0.0485 | – | 16384 | – |
| 8 | – | – | 6.8502 | 0.0338 | – | – | – |
| 9 | – | – | 0.0348 | 0.0386 | – | 98304 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
