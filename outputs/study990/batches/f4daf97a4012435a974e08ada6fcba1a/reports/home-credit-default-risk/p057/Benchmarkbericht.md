# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50775 | 0.69284 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50775 | 0.69284 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50775 | 0.69284 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50775 | 0.69284 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49790 | 0.67172 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.13156 | 0.13209 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50775 | 0.69284 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50775 | 0.69284 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49930 | 0.67185 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50775 | 0.69284 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50775 | 0.69284 |
| 2 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 3 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.14841 | 0.14843 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48901 | 0.65403 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48532 | 0.66379 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48532 | 0.66379 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48901 | 0.65403 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52204 | 0.74000 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23987 | 0.24760 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48901 | 0.65403 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48901 | 0.65403 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49158 | 0.66894 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48532 | 0.66379 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48901 | 0.65403 |
| 5 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 6 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43034 | 0.53527 |
| 7 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52256 | 0.78608 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52397 | 0.77284 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52256 | 0.78608 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52256 | 0.78608 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52397 | 0.77284 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53888 | 0.85116 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.15573 | 0.15573 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52397 | 0.77284 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52397 | 0.77284 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52418 | 0.77295 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52397 | 0.77284 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52397 | 0.77284 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.37045 | +0.55529 |
| 1 | best_party | 2 | paired | +0.37045 | +0.55529 |
| 1 | cost_aware | 2 | paired | +0.37045 | +0.55529 |
| 1 | diversity_selection | 2 | paired | +0.37045 | +0.55529 |
| 1 | dynamic_selection | 2 | paired | +0.36061 | +0.53417 |
| 1 | equal_weights | 2 | paired | -0.00574 | -0.00546 |
| 1 | exhaustive_selection | 2 | paired | +0.37045 | +0.55529 |
| 1 | forward_selection | 2 | paired | +0.37045 | +0.55529 |
| 1 | learned_weights | 2 | paired | +0.36201 | +0.53430 |
| 1 | stacking | 2 | paired | +0.34168 | +0.78172 |
| 1 | threshold | 2 | paired | +0.37045 | +0.55529 |
| 1 | top_k | 2 | paired | +0.37045 | +0.55529 |
| 3 | – | 2 | paired | +0.01112 | +0.01088 |
| 4 | backward_elimination | 9 | paired | +0.34595 | +0.51085 |
| 4 | best_party | 9 | paired | +0.34225 | +0.52061 |
| 4 | cost_aware | 9 | paired | +0.34225 | +0.52061 |
| 4 | diversity_selection | 9 | paired | +0.34595 | +0.51085 |
| 4 | dynamic_selection | 9 | paired | +0.37898 | +0.59682 |
| 4 | equal_weights | 9 | paired | +0.09680 | +0.10442 |
| 4 | exhaustive_selection | 9 | paired | +0.34595 | +0.51085 |
| 4 | forward_selection | 9 | paired | +0.34595 | +0.51085 |
| 4 | learned_weights | 9 | paired | +0.34851 | +0.52576 |
| 4 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 4 | threshold | 9 | paired | +0.34225 | +0.52061 |
| 4 | top_k | 9 | paired | +0.34595 | +0.51085 |
| 6 | – | 9 | paired | +0.28727 | +0.39209 |
| 7 | – | 5 | paired | +0.38764 | +0.65077 |
| 8 | backward_elimination | 5 | paired | +0.38904 | +0.63753 |
| 8 | best_party | 5 | paired | +0.38764 | +0.65077 |
| 8 | cost_aware | 5 | paired | +0.38764 | +0.65077 |
| 8 | diversity_selection | 5 | paired | +0.38904 | +0.63753 |
| 8 | dynamic_selection | 5 | paired | +0.40396 | +0.71585 |
| 8 | equal_weights | 5 | paired | +0.02081 | +0.02042 |
| 8 | exhaustive_selection | 5 | paired | +0.38904 | +0.63753 |
| 8 | forward_selection | 5 | paired | +0.38904 | +0.63753 |
| 8 | learned_weights | 5 | paired | +0.38926 | +0.63764 |
| 8 | stacking | 5 | paired | +0.34405 | +0.78396 |
| 8 | threshold | 5 | paired | +0.38904 | +0.63753 |
| 8 | top_k | 5 | paired | +0.38904 | +0.63753 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.36848 | +0.56789 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.38118 | +0.61561 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.36848 | +0.56789 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.36848 | +0.56789 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.36678 | +0.57555 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.22867 | +0.35125 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.36848 | +0.56789 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.36659 | +0.56590 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.36678 | +0.57555 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.03729 | +0.03979 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.36725 | +0.57114 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.36848 | +0.56789 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.3485 | – | backward_elimination 0.4634, best_party 0.4373, cost_aware 0.5262, diversity_selection 0.5120, dynamic_selection 2.4816, equal_weights 1.8824, exhaustive_selection 0.4119, forward_selection 0.3327, learned_weights 1.9874, stacking 2.4826, threshold 0.4373, top_k 0.3523 | 14401536 | – |
| 2 | – | – | 9.0928 | 2.6196 | – | – | – |
| 3 | – | – | 0.1667 | 0.9635 | – | 8413184 | – |
| 4 | – | – | 2.5121 | – | backward_elimination 0.8535, best_party 0.3480, cost_aware 0.4747, diversity_selection 0.7896, dynamic_selection 2.2560, equal_weights 2.0203, exhaustive_selection 0.6928, forward_selection 0.7532, learned_weights 2.1079, stacking 2.1196, threshold 0.3680, top_k 0.8143 | 33419264 | – |
| 5 | – | – | 11.1944 | 2.4685 | – | – | – |
| 6 | – | – | 0.0927 | 0.7209 | – | 6639616 | – |
| 7 | – | – | 0.1971 | 1.1419 | – | 8916992 | – |
| 8 | – | – | 4.9357 | – | backward_elimination 0.9681, best_party 0.4283, cost_aware 0.4071, diversity_selection 0.9500, dynamic_selection 2.0326, equal_weights 1.4780, exhaustive_selection 0.5569, forward_selection 0.6375, learned_weights 1.5255, stacking 1.4061, threshold 0.6264, top_k 0.6541 | 22220800 | – |
| 9 | – | – | 5.9513 | 1.3969 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
