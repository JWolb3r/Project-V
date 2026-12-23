# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47946 | 0.91888 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47946 | 0.91888 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47946 | 0.91888 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47946 | 0.91888 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47946 | 0.91888 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47953 | 0.91911 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47946 | 0.91888 |
| 2 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 3 | home-credit-default-risk | neural_network | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 7 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48912 | 0.91856 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48912 | 0.91856 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48912 | 0.91856 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48912 | 0.91856 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48912 | 0.91856 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48912 | 0.91856 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48668 | 0.91872 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48912 | 0.91856 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48104 | 0.91885 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48104 | 0.91885 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48104 | 0.91885 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48104 | 0.91885 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48104 | 0.91885 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48104 | 0.91885 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48501 | 0.91893 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48104 | 0.91885 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.02870 | +0.00332 |
| 1 | best_party | 6 | paired | -0.02821 | +0.00293 |
| 1 | cost_aware | 6 | paired | -0.02821 | +0.00293 |
| 1 | diversity_selection | 6 | paired | -0.02821 | +0.00293 |
| 1 | dynamic_selection | 6 | paired | -0.02870 | +0.00332 |
| 1 | equal_weights | 6 | paired | -0.02870 | +0.00332 |
| 1 | exhaustive_selection | 6 | paired | -0.02821 | +0.00293 |
| 1 | forward_selection | 6 | paired | -0.02821 | +0.00293 |
| 1 | learned_weights | 6 | paired | -0.02870 | +0.00332 |
| 1 | stacking | 6 | paired | -0.02814 | +0.00315 |
| 1 | threshold | 6 | paired | -0.02870 | +0.00332 |
| 1 | top_k | 6 | paired | -0.02821 | +0.00293 |
| 3 | – | 7 | paired | -0.02708 | +0.00107 |
| 4 | – | 2 | paired | -0.02908 | +0.00184 |
| 5 | – | 6 | paired | -0.02870 | +0.00332 |
| 8 | backward_elimination | 7 | paired | -0.01694 | +0.00036 |
| 8 | best_party | 7 | paired | -0.01694 | +0.00036 |
| 8 | cost_aware | 7 | paired | -0.01694 | +0.00036 |
| 8 | diversity_selection | 7 | paired | -0.01694 | +0.00036 |
| 8 | dynamic_selection | 7 | paired | -0.02708 | +0.00107 |
| 8 | equal_weights | 7 | paired | -0.02708 | +0.00107 |
| 8 | exhaustive_selection | 7 | paired | -0.01694 | +0.00036 |
| 8 | forward_selection | 7 | paired | -0.01694 | +0.00036 |
| 8 | learned_weights | 7 | paired | -0.02708 | +0.00107 |
| 8 | stacking | 7 | paired | -0.01937 | +0.00052 |
| 8 | threshold | 7 | paired | -0.02708 | +0.00107 |
| 8 | top_k | 7 | paired | -0.01694 | +0.00036 |
| 9 | backward_elimination | 2 | paired | -0.02701 | +0.00141 |
| 9 | best_party | 2 | paired | -0.02701 | +0.00141 |
| 9 | cost_aware | 2 | paired | -0.02701 | +0.00141 |
| 9 | diversity_selection | 2 | paired | -0.02701 | +0.00141 |
| 9 | dynamic_selection | 2 | paired | -0.02908 | +0.00184 |
| 9 | equal_weights | 2 | paired | -0.02908 | +0.00184 |
| 9 | exhaustive_selection | 2 | paired | -0.02701 | +0.00141 |
| 9 | forward_selection | 2 | paired | -0.02701 | +0.00141 |
| 9 | learned_weights | 2 | paired | -0.02908 | +0.00184 |
| 9 | stacking | 2 | paired | -0.02305 | +0.00150 |
| 9 | threshold | 2 | paired | -0.02908 | +0.00184 |
| 9 | top_k | 2 | paired | -0.02701 | +0.00141 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02405 | +0.00157 |
| neural_network | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02405 | +0.00157 |
| neural_network | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02405 | +0.00157 |
| neural_network | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02405 | +0.00157 |
| neural_network | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02405 | +0.00157 |
| neural_network | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02405 | +0.00157 |
| neural_network | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02421 | +0.00170 |
| neural_network | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02352 | +0.00172 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 868.3043 | – | backward_elimination 0.7918, best_party 0.6674, cost_aware 0.6208, diversity_selection 0.2889, dynamic_selection 2.4552, equal_weights 2.0213, exhaustive_selection 0.5378, forward_selection 0.2397, learned_weights 2.7377, stacking 2.3900, threshold 2.0419, top_k 0.3071 | 34603008 | – |
| 2 | – | – | 546.4745 | 1.3326 | – | – | – |
| 3 | – | – | 0.1094 | 0.4634 | – | 6279168 | – |
| 4 | – | – | 0.0907 | 0.5232 | – | 7413760 | – |
| 5 | – | – | 0.1183 | 1.0414 | – | 6619136 | – |
| 6 | – | – | 447.5604 | 1.0578 | – | – | – |
| 7 | – | – | 562.4998 | 0.9165 | – | – | – |
| 8 | – | – | 814.2215 | – | backward_elimination 0.3278, best_party 0.2154, cost_aware 0.2202, diversity_selection 0.2827, dynamic_selection 1.4391, equal_weights 1.5931, exhaustive_selection 0.2516, forward_selection 0.2804, learned_weights 1.7682, stacking 2.2301, threshold 1.7654, top_k 0.2687 | 34623488 | – |
| 9 | – | – | 840.3221 | – | backward_elimination 0.3177, best_party 0.5446, cost_aware 0.2967, diversity_selection 0.2519, dynamic_selection 2.8709, equal_weights 2.2290, exhaustive_selection 0.3576, forward_selection 0.4598, learned_weights 1.7584, stacking 1.4578, threshold 1.3495, top_k 0.2326 | 25100288 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
