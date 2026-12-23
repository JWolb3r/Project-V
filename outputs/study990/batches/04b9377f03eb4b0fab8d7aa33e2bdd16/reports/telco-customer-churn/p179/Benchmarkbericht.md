# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73261 | 0.79489 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68212 | 0.77147 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61892 | 0.73811 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61892 | 0.73811 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61892 | 0.73811 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47407 | 0.74592 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61892 | 0.73811 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61892 | 0.73811 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.56045 | 0.76153 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65733 | 0.76863 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.57356 | 0.76295 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61892 | 0.73811 |
| 3 | telco-customer-churn | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67685 | 0.76792 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67685 | 0.76792 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67685 | 0.76792 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67685 | 0.76792 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67685 | 0.76792 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67685 | 0.76792 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.66838 | 0.78070 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68288 | 0.78282 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65936 | 0.77928 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67685 | 0.76792 |
| 6 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70143 | 0.78070 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73261 | 0.79489 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73261 | 0.79489 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70143 | 0.78070 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60236 | 0.77005 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64952 | 0.78070 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70143 | 0.78070 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70143 | 0.78070 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69607 | 0.78566 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71440 | 0.79489 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69272 | 0.78353 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70143 | 0.78070 |
| 8 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.00869 | -0.01490 |
| 2 | backward_elimination | 6 | paired | -0.01024 | +0.02626 |
| 2 | best_party | 6 | paired | -0.07344 | -0.00710 |
| 2 | cost_aware | 6 | paired | -0.07344 | -0.00710 |
| 2 | diversity_selection | 6 | paired | -0.07344 | -0.00710 |
| 2 | dynamic_selection | 6 | paired | -0.26887 | -0.01065 |
| 2 | equal_weights | 6 | paired | -0.21829 | +0.00071 |
| 2 | exhaustive_selection | 6 | paired | -0.07344 | -0.00710 |
| 2 | forward_selection | 6 | paired | -0.07344 | -0.00710 |
| 2 | learned_weights | 6 | paired | -0.13191 | +0.01632 |
| 2 | stacking | 6 | paired | -0.03502 | +0.02342 |
| 2 | threshold | 6 | paired | -0.11880 | +0.01774 |
| 2 | top_k | 6 | paired | -0.07344 | -0.00710 |
| 3 | – | 9 | paired | -0.25411 | -0.02910 |
| 4 | – | 6 | paired | -0.26887 | -0.01065 |
| 5 | backward_elimination | 9 | paired | -0.00075 | +0.00426 |
| 5 | best_party | 9 | paired | -0.00075 | +0.00426 |
| 5 | cost_aware | 9 | paired | -0.00075 | +0.00426 |
| 5 | diversity_selection | 9 | paired | -0.00075 | +0.00426 |
| 5 | dynamic_selection | 9 | paired | -0.25411 | -0.02910 |
| 5 | equal_weights | 9 | paired | -0.25411 | -0.02910 |
| 5 | exhaustive_selection | 9 | paired | -0.00075 | +0.00426 |
| 5 | forward_selection | 9 | paired | -0.00075 | +0.00426 |
| 5 | learned_weights | 9 | paired | -0.00922 | +0.01703 |
| 5 | stacking | 9 | paired | +0.00529 | +0.01916 |
| 5 | threshold | 9 | paired | -0.01824 | +0.01561 |
| 5 | top_k | 9 | paired | -0.00075 | +0.00426 |
| 7 | backward_elimination | 8 | paired | -0.03987 | -0.02910 |
| 7 | best_party | 8 | paired | -0.00869 | -0.01490 |
| 7 | cost_aware | 8 | paired | -0.00869 | -0.01490 |
| 7 | diversity_selection | 8 | paired | -0.03987 | -0.02910 |
| 7 | dynamic_selection | 8 | paired | -0.13894 | -0.03974 |
| 7 | equal_weights | 8 | paired | -0.09178 | -0.02910 |
| 7 | exhaustive_selection | 8 | paired | -0.03987 | -0.02910 |
| 7 | forward_selection | 8 | paired | -0.03987 | -0.02910 |
| 7 | learned_weights | 8 | paired | -0.04523 | -0.02413 |
| 7 | stacking | 8 | paired | -0.02690 | -0.01490 |
| 7 | threshold | 8 | paired | -0.04859 | -0.02626 |
| 7 | top_k | 8 | paired | -0.03987 | -0.02910 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.18806 | -0.01916 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.06212 | +0.00308 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02762 | -0.00591 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02762 | -0.00591 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03802 | -0.01065 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03802 | -0.01065 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03802 | -0.01065 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.06188 | +0.00237 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.22064 | -0.02650 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01695 | +0.00047 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03802 | -0.01065 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01888 | +0.00923 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.17722 | -0.01822 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0246 | 0.0371 | – | 167936 | – |
| 2 | – | – | 19.2468 | – | backward_elimination 0.0160, best_party 0.0141, cost_aware 0.0144, diversity_selection 0.0142, dynamic_selection 0.0653, equal_weights 0.0622, exhaustive_selection 0.0137, forward_selection 0.0233, learned_weights 0.0991, stacking 0.0877, threshold 0.1086, top_k 0.0561 | 6754304 | – |
| 3 | – | – | 0.0200 | 0.0452 | – | 192512 | – |
| 4 | – | – | 0.0413 | 0.0328 | – | 28672 | – |
| 5 | – | – | 15.7912 | – | backward_elimination 0.0545, best_party 0.0267, cost_aware 0.0250, diversity_selection 0.0272, dynamic_selection 0.1158, equal_weights 0.0983, exhaustive_selection 0.0147, forward_selection 0.0145, learned_weights 0.0681, stacking 0.0681, threshold 0.0286, top_k 0.0150 | 4984832 | – |
| 6 | – | – | 5.9458 | 0.0820 | – | – | – |
| 7 | – | – | 20.0689 | – | backward_elimination 0.1013, best_party 0.0383, cost_aware 0.0416, diversity_selection 0.0822, dynamic_selection 0.1659, equal_weights 0.1346, exhaustive_selection 0.0402, forward_selection 0.0403, learned_weights 0.0802, stacking 0.1770, threshold 0.0959, top_k 0.0535 | 5005312 | – |
| 8 | – | – | 6.0141 | 0.0595 | – | – | – |
| 9 | – | – | 6.1375 | 0.0496 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
