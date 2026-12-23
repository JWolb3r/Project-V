# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.64878 | 0.74592 |
| 3 | telco-customer-churn | random_forest | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69405 | 0.78353 |
| 4 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 5 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70900 | 0.78992 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70900 | 0.78992 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70900 | 0.78992 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71255 | 0.78992 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69876 | 0.79418 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71535 | 0.79773 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70900 | 0.78992 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70900 | 0.78992 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70873 | 0.79347 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71096 | 0.79773 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71535 | 0.79773 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70900 | 0.78992 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69381 | 0.79276 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71280 | 0.79702 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71280 | 0.79702 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69381 | 0.79276 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66140 | 0.78637 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69381 | 0.79276 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71280 | 0.79702 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71280 | 0.79702 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70638 | 0.79986 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70153 | 0.79631 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69381 | 0.79276 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71280 | 0.79702 |
| 8 | telco-customer-churn | random_forest | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70187 | 0.78566 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73938 | 0.81263 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73061 | 0.79844 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73061 | 0.79844 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73938 | 0.81263 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69761 | 0.80128 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71883 | 0.80767 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73938 | 0.81263 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73938 | 0.81263 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73275 | 0.81050 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72850 | 0.80979 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73938 | 0.81263 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73938 | 0.81263 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.06126 | -0.04826 |
| 3 | – | 1 | paired | -0.01579 | -0.00852 |
| 6 | backward_elimination | 1 | paired | -0.00083 | -0.00213 |
| 6 | best_party | 1 | paired | -0.00083 | -0.00213 |
| 6 | cost_aware | 1 | paired | -0.00083 | -0.00213 |
| 6 | diversity_selection | 1 | paired | +0.00271 | -0.00213 |
| 6 | dynamic_selection | 1 | paired | -0.01108 | +0.00213 |
| 6 | equal_weights | 1 | paired | +0.00551 | +0.00568 |
| 6 | exhaustive_selection | 1 | paired | -0.00083 | -0.00213 |
| 6 | forward_selection | 1 | paired | -0.00083 | -0.00213 |
| 6 | learned_weights | 1 | paired | -0.00111 | +0.00142 |
| 6 | stacking | 1 | paired | +0.00112 | +0.00568 |
| 6 | threshold | 1 | paired | +0.00551 | +0.00568 |
| 6 | top_k | 1 | paired | -0.00083 | -0.00213 |
| 7 | backward_elimination | 4 | paired | -0.01624 | -0.00142 |
| 7 | best_party | 4 | paired | +0.00276 | +0.00284 |
| 7 | cost_aware | 4 | paired | +0.00276 | +0.00284 |
| 7 | diversity_selection | 4 | paired | -0.01624 | -0.00142 |
| 7 | dynamic_selection | 4 | paired | -0.04864 | -0.00781 |
| 7 | equal_weights | 4 | paired | -0.01624 | -0.00142 |
| 7 | exhaustive_selection | 4 | paired | +0.00276 | +0.00284 |
| 7 | forward_selection | 4 | paired | +0.00276 | +0.00284 |
| 7 | learned_weights | 4 | paired | -0.00366 | +0.00568 |
| 7 | stacking | 4 | paired | -0.00851 | +0.00213 |
| 7 | threshold | 4 | paired | -0.01624 | -0.00142 |
| 7 | top_k | 4 | paired | +0.00276 | +0.00284 |
| 8 | – | 5 | paired | -0.01687 | -0.01490 |
| 9 | backward_elimination | 5 | paired | +0.02064 | +0.01207 |
| 9 | best_party | 5 | paired | +0.01188 | -0.00213 |
| 9 | cost_aware | 5 | paired | +0.01188 | -0.00213 |
| 9 | diversity_selection | 5 | paired | +0.02064 | +0.01207 |
| 9 | dynamic_selection | 5 | paired | -0.02113 | +0.00071 |
| 9 | equal_weights | 5 | paired | +0.00009 | +0.00710 |
| 9 | exhaustive_selection | 5 | paired | +0.02064 | +0.01207 |
| 9 | forward_selection | 5 | paired | +0.02064 | +0.01207 |
| 9 | learned_weights | 5 | paired | +0.01401 | +0.00994 |
| 9 | stacking | 5 | paired | +0.00976 | +0.00923 |
| 9 | threshold | 5 | paired | +0.02064 | +0.01207 |
| 9 | top_k | 5 | paired | +0.02064 | +0.01207 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00460 | -0.00047 |
| random_forest | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00752 | +0.00426 |
| random_forest | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00355 | +0.00379 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02695 | -0.00166 |
| random_forest | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00460 | -0.00047 |
| random_forest | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00079 | +0.00568 |
| random_forest | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00119 | +0.00284 |
| random_forest | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00237 | +0.00284 |
| random_forest | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00308 | +0.00568 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00752 | +0.00426 |
| random_forest | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03131 | -0.02389 |
| random_forest | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00752 | +0.00426 |
| random_forest | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00331 | +0.00544 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2427 | 0.0242 | – | – | – |
| 2 | – | – | 0.0245 | 0.0229 | – | – | – |
| 3 | – | – | 0.0217 | 0.0214 | – | – | – |
| 4 | – | – | 0.2478 | 0.0234 | – | – | – |
| 5 | – | – | 0.2462 | 0.0234 | – | – | – |
| 6 | – | – | 0.6653 | – | backward_elimination 0.0209, best_party 0.0190, cost_aware 0.0190, diversity_selection 0.0405, dynamic_selection 0.0600, equal_weights 0.0554, exhaustive_selection 0.0191, forward_selection 0.0195, learned_weights 0.0568, stacking 0.0597, threshold 0.0590, top_k 0.0205 | – | – |
| 7 | – | – | 0.6916 | – | backward_elimination 0.0615, best_party 0.0203, cost_aware 0.0196, diversity_selection 0.0623, dynamic_selection 0.0594, equal_weights 0.0582, exhaustive_selection 0.0194, forward_selection 0.0194, learned_weights 0.0562, stacking 0.0579, threshold 0.0578, top_k 0.0193 | – | – |
| 8 | – | – | 0.0241 | 0.0229 | – | – | – |
| 9 | – | – | 0.6542 | – | backward_elimination 0.0386, best_party 0.0200, cost_aware 0.0199, diversity_selection 0.0375, dynamic_selection 0.0562, equal_weights 0.0549, exhaustive_selection 0.0378, forward_selection 0.0373, learned_weights 0.0582, stacking 0.0576, threshold 0.0385, top_k 0.0369 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
