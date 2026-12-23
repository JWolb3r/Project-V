# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88899 | 0.98962 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88899 | 0.98962 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88899 | 0.98962 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88899 | 0.98962 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88899 | 0.98962 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88899 | 0.98962 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88756 | 0.98962 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88585 | 0.98956 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88899 | 0.98962 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88899 | 0.98962 |
| 2 | scania-aps-failure | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86262 | 0.98775 |
| 3 | scania-aps-failure | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88899 | 0.98962 |
| 4 | scania-aps-failure | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87899 | 0.98987 |
| 5 | scania-aps-failure | neural_network | 456 | central | identity / 1 | 0.87503 | 0.98913 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89688 | 0.99113 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86262 | 0.98775 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86262 | 0.98775 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86262 | 0.98775 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84713 | 0.98906 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89688 | 0.99113 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89688 | 0.99113 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86262 | 0.98775 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89688 | 0.99113 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89659 | 0.99113 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89688 | 0.99113 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89688 | 0.99113 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89817 | 0.99075 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87899 | 0.98987 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89817 | 0.99075 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89817 | 0.99075 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83670 | 0.98838 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90257 | 0.99181 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89817 | 0.99075 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89817 | 0.99075 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90290 | 0.99187 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90234 | 0.99187 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90257 | 0.99181 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89817 | 0.99075 |
| 8 | scania-aps-failure | neural_network | 42 | central | identity / 1 | 0.88348 | 0.99000 |
| 9 | scania-aps-failure | neural_network | 123 | central | identity / 1 | 0.87966 | 0.98931 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.00933 | +0.00031 |
| 1 | best_party | 9 | paired | +0.00933 | +0.00031 |
| 1 | cost_aware | 9 | paired | +0.00933 | +0.00031 |
| 1 | diversity_selection | 9 | paired | +0.00933 | +0.00031 |
| 1 | dynamic_selection | 9 | paired | -0.38559 | -0.01275 |
| 1 | equal_weights | 9 | paired | -0.38559 | -0.01275 |
| 1 | exhaustive_selection | 9 | paired | +0.00933 | +0.00031 |
| 1 | forward_selection | 9 | paired | +0.00933 | +0.00031 |
| 1 | learned_weights | 9 | paired | +0.00790 | +0.00031 |
| 1 | stacking | 9 | paired | +0.00619 | +0.00025 |
| 1 | threshold | 9 | paired | +0.00933 | +0.00031 |
| 1 | top_k | 9 | paired | +0.00933 | +0.00031 |
| 2 | – | 5 | paired | -0.01241 | -0.00138 |
| 3 | – | 9 | paired | +0.00933 | +0.00031 |
| 4 | – | 8 | paired | -0.00449 | -0.00013 |
| 6 | backward_elimination | 5 | paired | +0.02185 | +0.00200 |
| 6 | best_party | 5 | paired | -0.01241 | -0.00138 |
| 6 | cost_aware | 5 | paired | -0.01241 | -0.00138 |
| 6 | diversity_selection | 5 | paired | -0.01241 | -0.00138 |
| 6 | dynamic_selection | 5 | paired | -0.02790 | -0.00006 |
| 6 | equal_weights | 5 | paired | +0.02185 | +0.00200 |
| 6 | exhaustive_selection | 5 | paired | +0.02185 | +0.00200 |
| 6 | forward_selection | 5 | paired | -0.01241 | -0.00138 |
| 6 | learned_weights | 5 | paired | +0.02185 | +0.00200 |
| 6 | stacking | 5 | paired | +0.02156 | +0.00200 |
| 6 | threshold | 5 | paired | +0.02185 | +0.00200 |
| 6 | top_k | 5 | paired | +0.02185 | +0.00200 |
| 7 | backward_elimination | 8 | paired | +0.01469 | +0.00075 |
| 7 | best_party | 8 | paired | -0.00449 | -0.00013 |
| 7 | cost_aware | 8 | paired | +0.01469 | +0.00075 |
| 7 | diversity_selection | 8 | paired | +0.01469 | +0.00075 |
| 7 | dynamic_selection | 8 | paired | -0.04679 | -0.00162 |
| 7 | equal_weights | 8 | paired | +0.01908 | +0.00181 |
| 7 | exhaustive_selection | 8 | paired | +0.01469 | +0.00075 |
| 7 | forward_selection | 8 | paired | +0.01469 | +0.00075 |
| 7 | learned_weights | 8 | paired | +0.01941 | +0.00187 |
| 7 | stacking | 8 | paired | +0.01885 | +0.00187 |
| 7 | threshold | 8 | paired | +0.01908 | +0.00181 |
| 7 | top_k | 8 | paired | +0.01469 | +0.00075 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01675 | +0.00137 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00252 | -0.00040 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01639 | +0.00140 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.15343 | -0.00481 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00387 | -0.00010 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.11489 | -0.00298 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01529 | +0.00102 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00387 | -0.00010 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00252 | -0.00040 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01553 | +0.00137 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01529 | +0.00102 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01529 | +0.00102 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00387 | -0.00010 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 89.5773 | – | backward_elimination 0.3324, best_party 0.0572, cost_aware 0.0906, diversity_selection 0.0875, dynamic_selection 0.1952, equal_weights 0.2495, exhaustive_selection 0.0825, forward_selection 0.0917, learned_weights 0.1682, stacking 0.1944, threshold 0.0864, top_k 0.0864 | 23326720 | – |
| 2 | – | – | 0.0431 | 0.0874 | – | 4677632 | – |
| 3 | – | – | 0.0456 | 0.1792 | – | 3997696 | – |
| 4 | – | – | 0.0456 | 0.1263 | – | 4964352 | – |
| 5 | – | – | 36.4782 | 0.4185 | – | – | – |
| 6 | – | – | 209.2144 | – | backward_elimination 0.3600, best_party 0.0649, cost_aware 0.0586, diversity_selection 0.0639, dynamic_selection 0.1755, equal_weights 0.1870, exhaustive_selection 0.1926, forward_selection 0.0801, learned_weights 0.1861, stacking 0.2000, threshold 0.1880, top_k 0.2755 | 23793664 | – |
| 7 | – | – | 252.0441 | – | backward_elimination 0.1152, best_party 0.1172, cost_aware 0.1666, diversity_selection 0.1738, dynamic_selection 0.2355, equal_weights 0.3893, exhaustive_selection 0.1033, forward_selection 0.2071, learned_weights 0.2442, stacking 0.2547, threshold 0.4341, top_k 0.1687 | 23625728 | – |
| 8 | – | – | 120.8425 | 0.5319 | – | – | – |
| 9 | – | – | 124.5588 | 0.2827 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
