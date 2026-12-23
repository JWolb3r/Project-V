# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 3 | home-credit-default-risk | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47935 | 0.91919 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49153 | 0.91843 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49153 | 0.91843 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49153 | 0.91843 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49153 | 0.91843 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49153 | 0.91843 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48032 | 0.91909 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49525 | 0.91797 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49153 | 0.91843 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48632 | 0.91721 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48632 | 0.91721 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48632 | 0.91721 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48632 | 0.91721 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48632 | 0.91721 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48632 | 0.91721 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91922 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48094 | 0.91849 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48632 | 0.91721 |
| 6 | home-credit-default-risk | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48632 | 0.91721 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47935 | 0.91919 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48581 | 0.91791 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48581 | 0.91791 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48581 | 0.91791 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48581 | 0.91791 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48581 | 0.91791 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49011 | 0.91911 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.48581 | 0.91791 |
| 8 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 9 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.02908 | +0.00184 |
| 3 | – | 8 | paired | -0.02832 | +0.00324 |
| 4 | backward_elimination | 2 | paired | -0.02908 | +0.00184 |
| 4 | best_party | 2 | paired | -0.01652 | +0.00099 |
| 4 | cost_aware | 2 | paired | -0.01652 | +0.00099 |
| 4 | diversity_selection | 2 | paired | -0.01652 | +0.00099 |
| 4 | dynamic_selection | 2 | paired | -0.02908 | +0.00184 |
| 4 | equal_weights | 2 | paired | -0.02908 | +0.00184 |
| 4 | exhaustive_selection | 2 | paired | -0.01652 | +0.00099 |
| 4 | forward_selection | 2 | paired | -0.01652 | +0.00099 |
| 4 | learned_weights | 2 | paired | -0.02773 | +0.00166 |
| 4 | stacking | 2 | paired | -0.01280 | +0.00054 |
| 4 | threshold | 2 | paired | -0.02908 | +0.00184 |
| 4 | top_k | 2 | paired | -0.01652 | +0.00099 |
| 5 | backward_elimination | 9 | paired | -0.01974 | -0.00099 |
| 5 | best_party | 9 | paired | -0.01974 | -0.00099 |
| 5 | cost_aware | 9 | paired | -0.01974 | -0.00099 |
| 5 | diversity_selection | 9 | paired | -0.01974 | -0.00099 |
| 5 | dynamic_selection | 9 | paired | -0.02708 | +0.00107 |
| 5 | equal_weights | 9 | paired | -0.02708 | +0.00107 |
| 5 | exhaustive_selection | 9 | paired | -0.01974 | -0.00099 |
| 5 | forward_selection | 9 | paired | -0.01974 | -0.00099 |
| 5 | learned_weights | 9 | paired | -0.02710 | +0.00102 |
| 5 | stacking | 9 | paired | -0.02511 | +0.00029 |
| 5 | threshold | 9 | paired | -0.02708 | +0.00107 |
| 5 | top_k | 9 | paired | -0.01974 | -0.00099 |
| 6 | – | 9 | paired | -0.01974 | -0.00099 |
| 7 | backward_elimination | 8 | paired | -0.02832 | +0.00324 |
| 7 | best_party | 8 | paired | -0.02186 | +0.00195 |
| 7 | cost_aware | 8 | paired | -0.02186 | +0.00195 |
| 7 | diversity_selection | 8 | paired | -0.02186 | +0.00195 |
| 7 | dynamic_selection | 8 | paired | -0.02870 | +0.00332 |
| 7 | equal_weights | 8 | paired | -0.02870 | +0.00332 |
| 7 | exhaustive_selection | 8 | paired | -0.02186 | +0.00195 |
| 7 | forward_selection | 8 | paired | -0.02186 | +0.00195 |
| 7 | learned_weights | 8 | paired | -0.02870 | +0.00332 |
| 7 | stacking | 8 | paired | -0.01756 | +0.00315 |
| 7 | threshold | 8 | paired | -0.02870 | +0.00332 |
| 7 | top_k | 8 | paired | -0.02186 | +0.00195 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01937 | +0.00065 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01849 | +0.00133 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01937 | +0.00065 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02784 | +0.00200 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02571 | +0.00136 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01937 | +0.00065 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01937 | +0.00065 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02571 | +0.00136 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01937 | +0.00065 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01937 | +0.00065 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1459 | 0.8285 | – | 7741440 | – |
| 2 | – | – | 572.5476 | 1.3077 | – | – | – |
| 3 | – | – | 0.1114 | 1.3051 | – | 7372800 | – |
| 4 | – | – | 865.4568 | – | backward_elimination 0.5273, best_party 0.4576, cost_aware 0.4402, diversity_selection 0.4607, dynamic_selection 1.9505, equal_weights 1.5109, exhaustive_selection 0.4927, forward_selection 0.3086, learned_weights 1.9085, stacking 1.6874, threshold 1.8072, top_k 0.1610 | 25223168 | – |
| 5 | – | – | 402.4296 | – | backward_elimination 0.7158, best_party 0.7574, cost_aware 0.6732, diversity_selection 0.6293, dynamic_selection 1.9566, equal_weights 1.7916, exhaustive_selection 0.6345, forward_selection 0.4754, learned_weights 2.1270, stacking 1.9925, threshold 1.6487, top_k 0.4726 | 34906112 | – |
| 6 | – | – | 0.1268 | 0.7580 | – | 7372800 | – |
| 7 | – | – | 973.6913 | – | backward_elimination 0.8586, best_party 0.4121, cost_aware 0.1757, diversity_selection 0.3483, dynamic_selection 1.6693, equal_weights 1.6758, exhaustive_selection 0.4744, forward_selection 0.2659, learned_weights 2.4284, stacking 1.8698, threshold 1.6825, top_k 0.3360 | 36556800 | – |
| 8 | – | – | 429.9262 | 1.2210 | – | – | – |
| 9 | – | – | 593.1071 | 1.2236 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
