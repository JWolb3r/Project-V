# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50181 | 0.91729 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50181 | 0.91729 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50181 | 0.91729 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50181 | 0.91729 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50181 | 0.91729 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50181 | 0.91729 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48019 | 0.91934 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49715 | 0.91921 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50181 | 0.91729 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48834 | 0.91804 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48834 | 0.91804 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48834 | 0.91804 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48834 | 0.91804 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48834 | 0.91804 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48834 | 0.91804 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48035 | 0.91921 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48520 | 0.91838 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48834 | 0.91804 |
| 3 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 4 | home-credit-default-risk | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48834 | 0.91804 |
| 5 | home-credit-default-risk | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50877 | 0.91472 |
| 6 | home-credit-default-risk | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 8 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50877 | 0.91472 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50877 | 0.91472 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50877 | 0.91472 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50877 | 0.91472 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50877 | 0.91472 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50877 | 0.91472 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48080 | 0.91935 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49452 | 0.91799 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50877 | 0.91472 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.00425 | -0.00091 |
| 1 | best_party | 8 | paired | -0.00425 | -0.00091 |
| 1 | cost_aware | 8 | paired | -0.00425 | -0.00091 |
| 1 | diversity_selection | 8 | paired | -0.00425 | -0.00091 |
| 1 | dynamic_selection | 8 | paired | -0.02708 | +0.00107 |
| 1 | equal_weights | 8 | paired | -0.02708 | +0.00107 |
| 1 | exhaustive_selection | 8 | paired | -0.00425 | -0.00091 |
| 1 | forward_selection | 8 | paired | -0.00425 | -0.00091 |
| 1 | learned_weights | 8 | paired | -0.02586 | +0.00114 |
| 1 | stacking | 8 | paired | -0.00891 | +0.00101 |
| 1 | threshold | 8 | paired | -0.02708 | +0.00107 |
| 1 | top_k | 8 | paired | -0.00425 | -0.00091 |
| 2 | backward_elimination | 7 | paired | -0.01933 | +0.00208 |
| 2 | best_party | 7 | paired | -0.01933 | +0.00208 |
| 2 | cost_aware | 7 | paired | -0.01933 | +0.00208 |
| 2 | diversity_selection | 7 | paired | -0.01933 | +0.00208 |
| 2 | dynamic_selection | 7 | paired | -0.02870 | +0.00332 |
| 2 | equal_weights | 7 | paired | -0.02870 | +0.00332 |
| 2 | exhaustive_selection | 7 | paired | -0.01933 | +0.00208 |
| 2 | forward_selection | 7 | paired | -0.01933 | +0.00208 |
| 2 | learned_weights | 7 | paired | -0.02732 | +0.00325 |
| 2 | stacking | 7 | paired | -0.02247 | +0.00242 |
| 2 | threshold | 7 | paired | -0.02870 | +0.00332 |
| 2 | top_k | 7 | paired | -0.01933 | +0.00208 |
| 4 | – | 7 | paired | -0.01933 | +0.00208 |
| 5 | – | 3 | paired | +0.00072 | -0.00272 |
| 6 | – | 8 | paired | -0.02708 | +0.00107 |
| 9 | backward_elimination | 3 | paired | +0.00072 | -0.00272 |
| 9 | best_party | 3 | paired | +0.00072 | -0.00272 |
| 9 | cost_aware | 3 | paired | +0.00072 | -0.00272 |
| 9 | diversity_selection | 3 | paired | +0.00072 | -0.00272 |
| 9 | dynamic_selection | 3 | paired | -0.02908 | +0.00184 |
| 9 | equal_weights | 3 | paired | -0.02908 | +0.00184 |
| 9 | exhaustive_selection | 3 | paired | +0.00072 | -0.00272 |
| 9 | forward_selection | 3 | paired | +0.00072 | -0.00272 |
| 9 | learned_weights | 3 | paired | -0.02726 | +0.00192 |
| 9 | stacking | 3 | paired | -0.01353 | +0.00055 |
| 9 | threshold | 3 | paired | -0.02908 | +0.00184 |
| 9 | top_k | 3 | paired | +0.00072 | -0.00272 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02681 | +0.00210 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00762 | -0.00051 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00762 | -0.00051 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00762 | -0.00051 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00762 | -0.00051 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01497 | +0.00133 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00762 | -0.00051 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00762 | -0.00051 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02829 | +0.00208 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01523 | +0.00015 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00762 | -0.00051 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02829 | +0.00208 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 700.9581 | – | backward_elimination 0.5731, best_party 0.4068, cost_aware 0.3794, diversity_selection 0.6597, dynamic_selection 1.9954, equal_weights 1.6249, exhaustive_selection 0.3077, forward_selection 0.3750, learned_weights 2.2163, stacking 1.1559, threshold 1.4345, top_k 0.3551 | 13090816 | – |
| 2 | – | – | 698.1137 | – | backward_elimination 0.5783, best_party 0.4127, cost_aware 0.3159, diversity_selection 0.6850, dynamic_selection 2.3415, equal_weights 1.3761, exhaustive_selection 0.3841, forward_selection 0.7732, learned_weights 1.3564, stacking 1.1527, threshold 1.4468, top_k 0.6827 | 35385344 | – |
| 3 | – | – | 558.4343 | 1.6155 | – | – | – |
| 4 | – | – | 0.1420 | 0.8075 | – | 8024064 | – |
| 5 | – | – | 0.2106 | 0.6812 | – | 7974912 | – |
| 6 | – | – | 0.1229 | 0.6803 | – | 6799360 | – |
| 7 | – | – | 419.5138 | 0.9993 | – | – | – |
| 8 | – | – | 612.5124 | 0.9063 | – | – | – |
| 9 | – | – | 608.4464 | – | backward_elimination 0.4797, best_party 0.2499, cost_aware 0.6499, diversity_selection 0.6036, dynamic_selection 1.5228, equal_weights 0.9677, exhaustive_selection 0.3566, forward_selection 0.4511, learned_weights 1.8989, stacking 1.9313, threshold 1.7842, top_k 0.5072 | 23347200 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
