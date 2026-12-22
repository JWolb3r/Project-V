# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | random_forest | 42 | central | identity / 1 | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49166 | 0.91917 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | random_forest | 456 | central | identity / 1 | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | random_forest | 123 | central | identity / 1 | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49837 | 0.91904 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49602 | 0.91919 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00000 | +0.00000 |
| 3 | backward_elimination | 5 | paired | +0.00000 | +0.00000 |
| 3 | best_party | 5 | paired | +0.00000 | +0.00000 |
| 3 | cost_aware | 5 | paired | +0.00000 | +0.00000 |
| 3 | diversity_selection | 5 | paired | +0.00000 | +0.00000 |
| 3 | dynamic_selection | 5 | paired | +0.00000 | +0.00000 |
| 3 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 3 | exhaustive_selection | 5 | paired | +0.00000 | +0.00000 |
| 3 | forward_selection | 5 | paired | +0.00000 | +0.00000 |
| 3 | learned_weights | 5 | paired | +0.00000 | +0.00000 |
| 3 | stacking | 5 | paired | +0.01269 | -0.00010 |
| 3 | threshold | 5 | paired | +0.00000 | +0.00000 |
| 3 | top_k | 5 | paired | +0.00000 | +0.00000 |
| 4 | – | 5 | paired | +0.00000 | +0.00000 |
| 7 | backward_elimination | 6 | paired | +0.00000 | +0.00000 |
| 7 | best_party | 6 | paired | +0.00000 | +0.00000 |
| 7 | cost_aware | 6 | paired | +0.00000 | +0.00000 |
| 7 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 7 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 7 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 7 | exhaustive_selection | 6 | paired | +0.00000 | +0.00000 |
| 7 | forward_selection | 6 | paired | +0.00000 | +0.00000 |
| 7 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 7 | stacking | 6 | paired | +0.01940 | -0.00023 |
| 7 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 7 | top_k | 6 | paired | +0.00000 | +0.00000 |
| 8 | – | 6 | paired | +0.00000 | +0.00000 |
| 9 | backward_elimination | 1 | paired | +0.00000 | +0.00000 |
| 9 | best_party | 1 | paired | +0.00000 | +0.00000 |
| 9 | cost_aware | 1 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 1 | paired | +0.00000 | +0.00000 |
| 9 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 9 | equal_weights | 1 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 1 | paired | +0.00000 | +0.00000 |
| 9 | forward_selection | 1 | paired | +0.00000 | +0.00000 |
| 9 | learned_weights | 1 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 1 | paired | +0.01705 | -0.00008 |
| 9 | threshold | 1 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 1 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01638 | -0.00014 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00000 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 22.2344 | 0.6663 | – | – | – |
| 2 | – | – | 0.0686 | 0.5984 | – | – | – |
| 3 | – | – | 36.4557 | – | backward_elimination 0.4551, best_party 0.4370, cost_aware 0.4354, diversity_selection 0.4396, dynamic_selection 1.2824, equal_weights 1.2908, exhaustive_selection 0.4481, forward_selection 0.4438, learned_weights 1.2576, stacking 1.2599, threshold 1.2983, top_k 0.5007 | – | – |
| 4 | – | – | 0.0457 | 0.5087 | – | – | – |
| 5 | – | – | 22.6711 | 0.7437 | – | – | – |
| 6 | – | – | 22.5491 | 0.8259 | – | – | – |
| 7 | – | – | 38.4749 | – | backward_elimination 0.7575, best_party 0.5302, cost_aware 0.4702, diversity_selection 0.4720, dynamic_selection 1.4457, equal_weights 1.6272, exhaustive_selection 0.4795, forward_selection 0.4544, learned_weights 1.3159, stacking 1.2886, threshold 1.2696, top_k 0.4595 | – | – |
| 8 | – | – | 0.0622 | 0.5829 | – | – | – |
| 9 | – | – | 37.7039 | – | backward_elimination 0.4158, best_party 0.4298, cost_aware 0.4288, diversity_selection 0.4441, dynamic_selection 1.2818, equal_weights 1.2465, exhaustive_selection 0.4591, forward_selection 0.4300, learned_weights 1.2584, stacking 1.2561, threshold 1.2616, top_k 0.4199 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
