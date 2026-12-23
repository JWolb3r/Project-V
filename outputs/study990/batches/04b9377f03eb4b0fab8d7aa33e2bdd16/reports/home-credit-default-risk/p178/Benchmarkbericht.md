# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 2 | home-credit-default-risk | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48792 | 0.91794 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47896 | 0.91926 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48220 | 0.91875 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48220 | 0.91875 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48220 | 0.91875 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48220 | 0.91875 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48220 | 0.91875 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47998 | 0.91929 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48220 | 0.91875 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48626 | 0.91809 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48626 | 0.91809 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48626 | 0.91809 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48626 | 0.91809 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48626 | 0.91809 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49174 | 0.91848 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48626 | 0.91809 |
| 5 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48792 | 0.91794 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48792 | 0.91794 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48792 | 0.91794 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48792 | 0.91794 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48792 | 0.91794 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48792 | 0.91794 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48964 | 0.91796 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48792 | 0.91794 |
| 7 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 8 | home-credit-default-risk | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47896 | 0.91926 |
| 9 | home-credit-default-risk | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.01975 | +0.00198 |
| 3 | backward_elimination | 7 | paired | -0.02709 | +0.00106 |
| 3 | best_party | 7 | paired | -0.02385 | +0.00055 |
| 3 | cost_aware | 7 | paired | -0.02385 | +0.00055 |
| 3 | diversity_selection | 7 | paired | -0.02385 | +0.00055 |
| 3 | dynamic_selection | 7 | paired | -0.02708 | +0.00107 |
| 3 | equal_weights | 7 | paired | -0.02708 | +0.00107 |
| 3 | exhaustive_selection | 7 | paired | -0.02385 | +0.00055 |
| 3 | forward_selection | 7 | paired | -0.02385 | +0.00055 |
| 3 | learned_weights | 7 | paired | -0.02708 | +0.00107 |
| 3 | stacking | 7 | paired | -0.02608 | +0.00109 |
| 3 | threshold | 7 | paired | -0.02708 | +0.00107 |
| 3 | top_k | 7 | paired | -0.02385 | +0.00055 |
| 4 | backward_elimination | 1 | paired | -0.02908 | +0.00184 |
| 4 | best_party | 1 | paired | -0.02180 | +0.00065 |
| 4 | cost_aware | 1 | paired | -0.02180 | +0.00065 |
| 4 | diversity_selection | 1 | paired | -0.02180 | +0.00065 |
| 4 | dynamic_selection | 1 | paired | -0.02908 | +0.00184 |
| 4 | equal_weights | 1 | paired | -0.02908 | +0.00184 |
| 4 | exhaustive_selection | 1 | paired | -0.02180 | +0.00065 |
| 4 | forward_selection | 1 | paired | -0.02180 | +0.00065 |
| 4 | learned_weights | 1 | paired | -0.02908 | +0.00184 |
| 4 | stacking | 1 | paired | -0.01631 | +0.00104 |
| 4 | threshold | 1 | paired | -0.02908 | +0.00184 |
| 4 | top_k | 1 | paired | -0.02180 | +0.00065 |
| 6 | backward_elimination | 5 | paired | -0.01975 | +0.00198 |
| 6 | best_party | 5 | paired | -0.01975 | +0.00198 |
| 6 | cost_aware | 5 | paired | -0.01975 | +0.00198 |
| 6 | diversity_selection | 5 | paired | -0.01975 | +0.00198 |
| 6 | dynamic_selection | 5 | paired | -0.02870 | +0.00332 |
| 6 | equal_weights | 5 | paired | -0.02870 | +0.00332 |
| 6 | exhaustive_selection | 5 | paired | -0.01975 | +0.00198 |
| 6 | forward_selection | 5 | paired | -0.01975 | +0.00198 |
| 6 | learned_weights | 5 | paired | -0.02870 | +0.00332 |
| 6 | stacking | 5 | paired | -0.01803 | +0.00200 |
| 6 | threshold | 5 | paired | -0.02870 | +0.00332 |
| 6 | top_k | 5 | paired | -0.01975 | +0.00198 |
| 8 | – | 7 | paired | -0.02709 | +0.00106 |
| 9 | – | 1 | paired | -0.02908 | +0.00184 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02180 | +0.00106 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02180 | +0.00106 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02180 | +0.00106 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02014 | +0.00138 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02180 | +0.00106 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02531 | +0.00163 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02180 | +0.00106 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02531 | +0.00163 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02180 | +0.00106 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 520.8048 | 1.2620 | – | – | – |
| 2 | – | – | 0.1131 | 0.8610 | – | 7368704 | – |
| 3 | – | – | 635.5156 | – | backward_elimination 0.5300, best_party 0.3726, cost_aware 0.4142, diversity_selection 0.5131, dynamic_selection 1.5628, equal_weights 1.9887, exhaustive_selection 0.6387, forward_selection 0.3124, learned_weights 1.4471, stacking 1.6488, threshold 1.2640, top_k 0.7007 | 34078720 | – |
| 4 | – | – | 925.4444 | – | backward_elimination 0.4990, best_party 0.5862, cost_aware 0.2183, diversity_selection 0.2205, dynamic_selection 1.1727, equal_weights 1.3766, exhaustive_selection 0.5047, forward_selection 0.2517, learned_weights 1.6101, stacking 1.7705, threshold 2.0372, top_k 0.6253 | 22241280 | – |
| 5 | – | – | 551.0793 | 1.8325 | – | – | – |
| 6 | – | – | 685.6378 | – | backward_elimination 0.5274, best_party 0.4084, cost_aware 0.2238, diversity_selection 0.3876, dynamic_selection 2.3820, equal_weights 2.7535, exhaustive_selection 0.4646, forward_selection 0.4473, learned_weights 2.4964, stacking 2.3110, threshold 1.6704, top_k 0.5048 | 35581952 | – |
| 7 | – | – | 589.6398 | 1.2363 | – | – | – |
| 8 | – | – | 0.1204 | 0.7692 | – | 6647808 | – |
| 9 | – | – | 0.1538 | 0.9264 | – | 6328320 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
