# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87484 | 0.99937 |
| 2 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 3 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88623 | 0.99947 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88623 | 0.99947 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88623 | 0.99947 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89838 | 0.99953 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88697 | 0.99951 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89838 | 0.99953 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88623 | 0.99947 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88623 | 0.99947 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88919 | 0.99949 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89838 | 0.99953 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88623 | 0.99947 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89027 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89027 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89027 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89027 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84172 | 0.99935 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89027 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89027 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89027 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89847 | 0.99949 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89027 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.89027 | 0.99944 |
| 6 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 7 | credit-card-fraud | neural_network | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 9 | credit-card-fraud | neural_network | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83604 | 0.99933 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.00911 | -0.00002 |
| 4 | backward_elimination | 2 | paired | +0.00228 | +0.00009 |
| 4 | best_party | 2 | paired | +0.00228 | +0.00009 |
| 4 | cost_aware | 2 | paired | +0.00228 | +0.00009 |
| 4 | diversity_selection | 2 | paired | +0.01443 | +0.00014 |
| 4 | dynamic_selection | 2 | paired | +0.00302 | +0.00012 |
| 4 | equal_weights | 2 | paired | +0.01443 | +0.00014 |
| 4 | exhaustive_selection | 2 | paired | +0.00228 | +0.00009 |
| 4 | forward_selection | 2 | paired | +0.00228 | +0.00009 |
| 4 | learned_weights | 2 | paired | +0.00523 | +0.00011 |
| 4 | stacking | 2 | paired | -0.00197 | +0.00011 |
| 4 | threshold | 2 | paired | +0.01443 | +0.00014 |
| 4 | top_k | 2 | paired | +0.00228 | +0.00009 |
| 5 | backward_elimination | 3 | paired | -0.01439 | -0.00014 |
| 5 | best_party | 3 | paired | -0.01439 | -0.00014 |
| 5 | cost_aware | 3 | paired | -0.01439 | -0.00014 |
| 5 | diversity_selection | 3 | paired | -0.01439 | -0.00014 |
| 5 | dynamic_selection | 3 | paired | -0.06569 | -0.00023 |
| 5 | equal_weights | 3 | paired | -0.06294 | -0.00023 |
| 5 | exhaustive_selection | 3 | paired | -0.01439 | -0.00014 |
| 5 | forward_selection | 3 | paired | -0.01439 | -0.00014 |
| 5 | learned_weights | 3 | paired | -0.01439 | -0.00014 |
| 5 | stacking | 3 | paired | -0.00618 | -0.00009 |
| 5 | threshold | 3 | paired | -0.01439 | -0.00014 |
| 5 | top_k | 3 | paired | -0.01439 | -0.00014 |
| 7 | – | 6 | paired | -0.06806 | -0.00019 |
| 8 | backward_elimination | 6 | paired | -0.05936 | -0.00016 |
| 8 | best_party | 6 | paired | -0.06806 | -0.00019 |
| 8 | cost_aware | 6 | paired | -0.06806 | -0.00019 |
| 8 | diversity_selection | 6 | paired | -0.05936 | -0.00016 |
| 8 | dynamic_selection | 6 | paired | -0.06508 | -0.00018 |
| 8 | equal_weights | 6 | paired | -0.05936 | -0.00016 |
| 8 | exhaustive_selection | 6 | paired | -0.05936 | -0.00016 |
| 8 | forward_selection | 6 | paired | -0.05936 | -0.00016 |
| 8 | learned_weights | 6 | paired | -0.06806 | -0.00019 |
| 8 | stacking | 6 | paired | -0.06508 | -0.00018 |
| 8 | threshold | 6 | paired | -0.05936 | -0.00016 |
| 8 | top_k | 6 | paired | -0.05936 | -0.00016 |
| 9 | – | 3 | paired | -0.06862 | -0.00025 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02382 | -0.00007 |
| neural_network | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03596 | -0.00008 |
| neural_network | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01977 | -0.00005 |
| neural_network | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02382 | -0.00007 |
| neural_network | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04860 | -0.00015 |
| neural_network | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02672 | -0.00008 |
| neural_network | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02382 | -0.00007 |
| neural_network | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02672 | -0.00008 |
| neural_network | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02382 | -0.00007 |
| neural_network | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02441 | -0.00005 |
| neural_network | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02574 | -0.00008 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04258 | -0.00009 |
| neural_network | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01977 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0280 | 0.2570 | – | 9506816 | – |
| 2 | – | – | 12.0822 | 0.2959 | – | – | – |
| 3 | – | – | 15.5098 | 0.2864 | – | – | – |
| 4 | – | – | 43.4673 | – | backward_elimination 0.1853, best_party 0.1453, cost_aware 0.1083, diversity_selection 0.2424, dynamic_selection 0.2480, equal_weights 0.2248, exhaustive_selection 0.1079, forward_selection 0.1209, learned_weights 0.2272, stacking 0.2486, threshold 0.1985, top_k 0.1012 | 9502720 | – |
| 5 | – | – | 254.6062 | – | backward_elimination 0.1148, best_party 0.1379, cost_aware 0.1046, diversity_selection 0.1084, dynamic_selection 0.2715, equal_weights 0.2228, exhaustive_selection 0.1064, forward_selection 0.1068, learned_weights 0.2186, stacking 0.1828, threshold 0.0890, top_k 0.1041 | 9863168 | – |
| 6 | – | – | 44.0799 | 0.2741 | – | – | – |
| 7 | – | – | 0.0466 | 0.2787 | – | 8024064 | – |
| 8 | – | – | 415.8212 | – | backward_elimination 0.2065, best_party 0.1042, cost_aware 0.1129, diversity_selection 0.2362, dynamic_selection 0.2183, equal_weights 0.2359, exhaustive_selection 0.2066, forward_selection 0.2292, learned_weights 0.2178, stacking 0.2164, threshold 0.2152, top_k 0.2048 | 9289728 | – |
| 9 | – | – | 0.0414 | 0.2857 | – | 6610944 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
