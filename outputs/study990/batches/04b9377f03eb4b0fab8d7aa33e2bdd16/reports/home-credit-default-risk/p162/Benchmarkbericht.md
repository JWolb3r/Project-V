# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50873 | 0.91223 |
| 2 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 3 | home-credit-default-risk | neural_network | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50873 | 0.91223 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50873 | 0.91223 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50873 | 0.91223 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50873 | 0.91223 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50873 | 0.91223 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50873 | 0.91223 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50392 | 0.91420 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91924 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50873 | 0.91223 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48742 | 0.91813 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48742 | 0.91813 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48742 | 0.91813 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48742 | 0.91813 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48742 | 0.91813 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48742 | 0.91813 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49186 | 0.91875 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48742 | 0.91813 |
| 6 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48282 | 0.91885 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48282 | 0.91885 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48282 | 0.91885 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48282 | 0.91885 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48282 | 0.91885 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49991 | 0.91882 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48282 | 0.91885 |
| 8 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 9 | home-credit-default-risk | neural_network | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48223 | 0.91822 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | +0.00268 | -0.00597 |
| 3 | – | 6 | paired | -0.02870 | +0.00332 |
| 4 | backward_elimination | 8 | paired | +0.00268 | -0.00597 |
| 4 | best_party | 8 | paired | +0.00268 | -0.00597 |
| 4 | cost_aware | 8 | paired | +0.00268 | -0.00597 |
| 4 | diversity_selection | 8 | paired | +0.00268 | -0.00597 |
| 4 | dynamic_selection | 8 | paired | -0.02708 | +0.00107 |
| 4 | equal_weights | 8 | paired | -0.02708 | +0.00107 |
| 4 | exhaustive_selection | 8 | paired | +0.00268 | -0.00597 |
| 4 | forward_selection | 8 | paired | +0.00268 | -0.00597 |
| 4 | learned_weights | 8 | paired | -0.00213 | -0.00400 |
| 4 | stacking | 8 | paired | -0.02709 | +0.00104 |
| 4 | threshold | 8 | paired | -0.02708 | +0.00107 |
| 4 | top_k | 8 | paired | +0.00268 | -0.00597 |
| 5 | backward_elimination | 2 | paired | -0.02063 | +0.00070 |
| 5 | best_party | 2 | paired | -0.02063 | +0.00070 |
| 5 | cost_aware | 2 | paired | -0.02063 | +0.00070 |
| 5 | diversity_selection | 2 | paired | -0.02063 | +0.00070 |
| 5 | dynamic_selection | 2 | paired | -0.02908 | +0.00184 |
| 5 | equal_weights | 2 | paired | -0.02908 | +0.00184 |
| 5 | exhaustive_selection | 2 | paired | -0.02063 | +0.00070 |
| 5 | forward_selection | 2 | paired | -0.02063 | +0.00070 |
| 5 | learned_weights | 2 | paired | -0.02908 | +0.00184 |
| 5 | stacking | 2 | paired | -0.01619 | +0.00132 |
| 5 | threshold | 2 | paired | -0.02908 | +0.00184 |
| 5 | top_k | 2 | paired | -0.02063 | +0.00070 |
| 7 | backward_elimination | 6 | paired | -0.02870 | +0.00332 |
| 7 | best_party | 6 | paired | -0.02485 | +0.00289 |
| 7 | cost_aware | 6 | paired | -0.02485 | +0.00289 |
| 7 | diversity_selection | 6 | paired | -0.02485 | +0.00289 |
| 7 | dynamic_selection | 6 | paired | -0.02870 | +0.00332 |
| 7 | equal_weights | 6 | paired | -0.02870 | +0.00332 |
| 7 | exhaustive_selection | 6 | paired | -0.02485 | +0.00289 |
| 7 | forward_selection | 6 | paired | -0.02485 | +0.00289 |
| 7 | learned_weights | 6 | paired | -0.02850 | +0.00333 |
| 7 | stacking | 6 | paired | -0.00776 | +0.00286 |
| 7 | threshold | 6 | paired | -0.02870 | +0.00332 |
| 7 | top_k | 6 | paired | -0.02485 | +0.00289 |
| 9 | – | 2 | paired | -0.02582 | +0.00078 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01427 | -0.00079 |
| neural_network | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01427 | -0.00079 |
| neural_network | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01990 | +0.00039 |
| neural_network | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01702 | +0.00174 |
| neural_network | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01728 | -0.00062 |
| neural_network | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01427 | -0.00079 |
| neural_network | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01427 | -0.00079 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01427 | -0.00079 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01427 | -0.00079 |
| neural_network | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01555 | -0.00065 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0806 | 0.6014 | – | 7372800 | – |
| 2 | – | – | 527.8267 | 1.1687 | – | – | – |
| 3 | – | – | 0.1247 | 0.7409 | – | 7376896 | – |
| 4 | – | – | 336.6193 | – | backward_elimination 0.7692, best_party 0.3776, cost_aware 0.5020, diversity_selection 0.3464, dynamic_selection 1.4541, equal_weights 1.1390, exhaustive_selection 0.3562, forward_selection 0.3768, learned_weights 1.2441, stacking 1.9985, threshold 1.2839, top_k 0.3055 | 34746368 | – |
| 5 | – | – | 962.3880 | – | backward_elimination 0.3488, best_party 0.3307, cost_aware 0.3538, diversity_selection 0.5072, dynamic_selection 1.8411, equal_weights 2.3063, exhaustive_selection 0.6742, forward_selection 0.5354, learned_weights 1.8927, stacking 1.1990, threshold 2.0965, top_k 0.2686 | 25333760 | – |
| 6 | – | – | 410.0852 | 1.4007 | – | – | – |
| 7 | – | – | 619.4647 | – | backward_elimination 0.8201, best_party 0.5266, cost_aware 0.2432, diversity_selection 0.5148, dynamic_selection 1.6996, equal_weights 0.9933, exhaustive_selection 0.4907, forward_selection 0.4225, learned_weights 1.6740, stacking 1.4605, threshold 1.6494, top_k 0.3859 | 33595392 | – |
| 8 | – | – | 582.6247 | 1.1523 | – | – | – |
| 9 | – | – | 0.1718 | 1.5702 | – | 8060928 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
