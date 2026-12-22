# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87971 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85279 | 0.99939 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79226 | 0.99923 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82415 | 0.99932 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86349 | 0.99942 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85279 | 0.99939 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 4 | credit-card-fraud | random_forest | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69975 | 0.99900 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87971 | 0.99946 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87971 | 0.99946 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81175 | 0.99928 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81801 | 0.99930 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87385 | 0.99946 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88623 | 0.99947 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88623 | 0.99947 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88623 | 0.99947 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88623 | 0.99947 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79888 | 0.99925 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79888 | 0.99925 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88623 | 0.99947 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88623 | 0.99947 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87971 | 0.99946 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88623 | 0.99947 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88623 | 0.99947 |
| 7 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 8 | credit-card-fraud | random_forest | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88623 | 0.99947 |
| 9 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.01217 | -0.00007 |
| 3 | backward_elimination | 1 | paired | -0.04868 | -0.00018 |
| 3 | best_party | 1 | paired | -0.01948 | -0.00007 |
| 3 | cost_aware | 1 | paired | -0.01948 | -0.00007 |
| 3 | diversity_selection | 1 | paired | -0.01948 | -0.00007 |
| 3 | dynamic_selection | 1 | paired | -0.10921 | -0.00033 |
| 3 | equal_weights | 1 | paired | -0.07731 | -0.00025 |
| 3 | exhaustive_selection | 1 | paired | -0.01948 | -0.00007 |
| 3 | forward_selection | 1 | paired | -0.01948 | -0.00007 |
| 3 | learned_weights | 1 | paired | -0.02256 | -0.00009 |
| 3 | stacking | 1 | paired | -0.03797 | -0.00014 |
| 3 | threshold | 1 | paired | -0.04868 | -0.00018 |
| 3 | top_k | 1 | paired | -0.01948 | -0.00007 |
| 4 | – | 1 | paired | -0.20172 | -0.00056 |
| 5 | backward_elimination | 7 | paired | -0.01298 | -0.00005 |
| 5 | best_party | 7 | paired | -0.01217 | -0.00007 |
| 5 | cost_aware | 7 | paired | -0.01217 | -0.00007 |
| 5 | diversity_selection | 7 | paired | -0.01298 | -0.00005 |
| 5 | dynamic_selection | 7 | paired | -0.08013 | -0.00025 |
| 5 | equal_weights | 7 | paired | -0.07388 | -0.00023 |
| 5 | exhaustive_selection | 7 | paired | -0.01298 | -0.00005 |
| 5 | forward_selection | 7 | paired | -0.01298 | -0.00005 |
| 5 | learned_weights | 7 | paired | -0.02012 | -0.00007 |
| 5 | stacking | 7 | paired | -0.01803 | -0.00007 |
| 5 | threshold | 7 | paired | -0.01298 | -0.00005 |
| 5 | top_k | 7 | paired | -0.01298 | -0.00005 |
| 6 | backward_elimination | 9 | paired | -0.01048 | -0.00007 |
| 6 | best_party | 9 | paired | -0.01048 | -0.00007 |
| 6 | cost_aware | 9 | paired | -0.01048 | -0.00007 |
| 6 | diversity_selection | 9 | paired | -0.01048 | -0.00007 |
| 6 | dynamic_selection | 9 | paired | -0.09783 | -0.00030 |
| 6 | equal_weights | 9 | paired | -0.09783 | -0.00030 |
| 6 | exhaustive_selection | 9 | paired | -0.01048 | -0.00007 |
| 6 | forward_selection | 9 | paired | -0.01048 | -0.00007 |
| 6 | learned_weights | 9 | paired | -0.01700 | -0.00009 |
| 6 | stacking | 9 | paired | -0.02495 | -0.00009 |
| 6 | threshold | 9 | paired | -0.01048 | -0.00007 |
| 6 | top_k | 9 | paired | -0.01048 | -0.00007 |
| 8 | – | 9 | paired | -0.01048 | -0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01431 | -0.00006 |
| random_forest | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01989 | -0.00008 |
| random_forest | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01431 | -0.00006 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01431 | -0.00006 |
| random_forest | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01404 | -0.00007 |
| random_forest | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02405 | -0.00010 |
| random_forest | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02405 | -0.00010 |
| random_forest | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01404 | -0.00007 |
| random_forest | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08301 | -0.00026 |
| random_forest | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02698 | -0.00010 |
| random_forest | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01431 | -0.00006 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09572 | -0.00029 |
| random_forest | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07479 | -0.00023 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 70.8541 | 0.2145 | – | – | – |
| 2 | – | – | 0.0231 | 0.2463 | – | – | – |
| 3 | – | – | 154.2773 | – | backward_elimination 0.6252, best_party 0.2175, cost_aware 0.2105, diversity_selection 0.2201, dynamic_selection 0.9617, equal_weights 0.9312, exhaustive_selection 0.2057, forward_selection 0.2106, learned_weights 0.9259, stacking 0.9228, threshold 0.6030, top_k 0.2145 | – | – |
| 4 | – | – | 0.0230 | 0.2294 | – | – | – |
| 5 | – | – | 143.4625 | – | backward_elimination 0.3759, best_party 0.1935, cost_aware 0.1927, diversity_selection 0.3727, dynamic_selection 0.9566, equal_weights 0.9355, exhaustive_selection 0.3700, forward_selection 0.3670, learned_weights 0.9313, stacking 0.9249, threshold 0.3677, top_k 0.3661 | – | – |
| 6 | – | – | 138.2564 | – | backward_elimination 0.1838, best_party 0.1832, cost_aware 0.1886, diversity_selection 0.1828, dynamic_selection 0.9588, equal_weights 0.9450, exhaustive_selection 0.1871, forward_selection 0.1811, learned_weights 0.9530, stacking 0.9351, threshold 0.1862, top_k 0.1916 | – | – |
| 7 | – | – | 68.7020 | 0.2038 | – | – | – |
| 8 | – | – | 0.0194 | 0.2194 | – | – | – |
| 9 | – | – | 68.1520 | 0.2205 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
