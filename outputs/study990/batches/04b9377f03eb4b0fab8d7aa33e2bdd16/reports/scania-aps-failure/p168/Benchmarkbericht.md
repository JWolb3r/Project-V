# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87899 | 0.98987 |
| 2 | scania-aps-failure | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88899 | 0.98962 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89817 | 0.99075 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87899 | 0.98987 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89817 | 0.99075 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89817 | 0.99075 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83670 | 0.98838 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90257 | 0.99181 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89817 | 0.99075 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89817 | 0.99075 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90290 | 0.99187 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90234 | 0.99187 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90257 | 0.99181 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89817 | 0.99075 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88899 | 0.98962 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88899 | 0.98962 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88899 | 0.98962 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88899 | 0.98962 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49407 | 0.97656 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49407 | 0.97656 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88899 | 0.98962 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88899 | 0.98962 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88756 | 0.98962 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88585 | 0.98956 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88899 | 0.98962 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88899 | 0.98962 |
| 5 | scania-aps-failure | neural_network | 456 | central | identity / 1 | 0.87503 | 0.98913 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89688 | 0.99113 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86262 | 0.98775 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86262 | 0.98775 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86262 | 0.98775 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84713 | 0.98906 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89688 | 0.99113 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89688 | 0.99113 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86262 | 0.98775 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89688 | 0.99113 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89659 | 0.99113 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89688 | 0.99113 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89688 | 0.99113 |
| 7 | scania-aps-failure | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86262 | 0.98775 |
| 8 | scania-aps-failure | neural_network | 42 | central | identity / 1 | 0.88348 | 0.99000 |
| 9 | scania-aps-failure | neural_network | 123 | central | identity / 1 | 0.87966 | 0.98931 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.00449 | -0.00013 |
| 2 | – | 9 | paired | +0.00933 | +0.00031 |
| 3 | backward_elimination | 8 | paired | +0.01469 | +0.00075 |
| 3 | best_party | 8 | paired | -0.00449 | -0.00013 |
| 3 | cost_aware | 8 | paired | +0.01469 | +0.00075 |
| 3 | diversity_selection | 8 | paired | +0.01469 | +0.00075 |
| 3 | dynamic_selection | 8 | paired | -0.04679 | -0.00162 |
| 3 | equal_weights | 8 | paired | +0.01908 | +0.00181 |
| 3 | exhaustive_selection | 8 | paired | +0.01469 | +0.00075 |
| 3 | forward_selection | 8 | paired | +0.01469 | +0.00075 |
| 3 | learned_weights | 8 | paired | +0.01941 | +0.00187 |
| 3 | stacking | 8 | paired | +0.01885 | +0.00187 |
| 3 | threshold | 8 | paired | +0.01908 | +0.00181 |
| 3 | top_k | 8 | paired | +0.01469 | +0.00075 |
| 4 | backward_elimination | 9 | paired | +0.00933 | +0.00031 |
| 4 | best_party | 9 | paired | +0.00933 | +0.00031 |
| 4 | cost_aware | 9 | paired | +0.00933 | +0.00031 |
| 4 | diversity_selection | 9 | paired | +0.00933 | +0.00031 |
| 4 | dynamic_selection | 9 | paired | -0.38559 | -0.01275 |
| 4 | equal_weights | 9 | paired | -0.38559 | -0.01275 |
| 4 | exhaustive_selection | 9 | paired | +0.00933 | +0.00031 |
| 4 | forward_selection | 9 | paired | +0.00933 | +0.00031 |
| 4 | learned_weights | 9 | paired | +0.00790 | +0.00031 |
| 4 | stacking | 9 | paired | +0.00619 | +0.00025 |
| 4 | threshold | 9 | paired | +0.00933 | +0.00031 |
| 4 | top_k | 9 | paired | +0.00933 | +0.00031 |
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
| 7 | – | 5 | paired | -0.01241 | -0.00138 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00387 | -0.00010 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01529 | +0.00102 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00387 | -0.00010 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.15343 | -0.00481 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00387 | -0.00010 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01529 | +0.00102 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00252 | -0.00040 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00252 | -0.00040 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01675 | +0.00137 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01553 | +0.00137 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.11489 | -0.00298 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01529 | +0.00102 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01639 | +0.00140 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0743 | 0.2044 | – | 4505600 | – |
| 2 | – | – | 0.0557 | 0.1321 | – | 4911104 | – |
| 3 | – | – | 268.7633 | – | backward_elimination 0.2343, best_party 0.0945, cost_aware 0.3081, diversity_selection 0.1972, dynamic_selection 0.3161, equal_weights 0.2785, exhaustive_selection 0.1285, forward_selection 0.1234, learned_weights 0.2296, stacking 0.2387, threshold 0.2386, top_k 0.1655 | 23597056 | – |
| 4 | – | – | 72.1504 | – | backward_elimination 0.0763, best_party 0.0827, cost_aware 0.0855, diversity_selection 0.0633, dynamic_selection 0.1811, equal_weights 0.2693, exhaustive_selection 0.1398, forward_selection 0.0800, learned_weights 0.2127, stacking 0.1950, threshold 0.0907, top_k 0.1660 | 22925312 | – |
| 5 | – | – | 34.1376 | 0.2349 | – | – | – |
| 6 | – | – | 210.9571 | – | backward_elimination 0.1895, best_party 0.1833, cost_aware 0.1510, diversity_selection 0.1702, dynamic_selection 0.4849, equal_weights 0.5077, exhaustive_selection 0.4730, forward_selection 0.1771, learned_weights 0.4009, stacking 0.1653, threshold 0.1735, top_k 0.1855 | 23494656 | – |
| 7 | – | – | 0.0561 | 0.1242 | – | 4034560 | – |
| 8 | – | – | 128.1142 | 0.1963 | – | – | – |
| 9 | – | – | 134.9914 | 0.3251 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
