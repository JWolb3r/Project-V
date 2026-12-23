# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88151 | 0.88998 |
| 2 | unsw-nb15-binary | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88993 | 0.89889 |
| 3 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87480 | 0.88342 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87216 | 0.88070 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87216 | 0.88070 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87480 | 0.88342 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87216 | 0.88070 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87480 | 0.88342 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87480 | 0.88342 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87480 | 0.88342 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87216 | 0.88070 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87373 | 0.88230 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87216 | 0.88070 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87480 | 0.88342 |
| 5 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88151 | 0.88998 |
| 5 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88151 | 0.88998 |
| 5 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88151 | 0.88998 |
| 5 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87952 | 0.88803 |
| 5 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88239 | 0.89101 |
| 5 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87952 | 0.88803 |
| 5 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88151 | 0.88998 |
| 5 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88151 | 0.88998 |
| 5 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88093 | 0.88939 |
| 5 | unsw-nb15-binary | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88278 | 0.89131 |
| 5 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87952 | 0.88803 |
| 5 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88151 | 0.88998 |
| 6 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88135 | 0.88984 |
| 6 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88135 | 0.88984 |
| 6 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88135 | 0.88984 |
| 6 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89006 | 0.89850 |
| 6 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89189 | 0.90038 |
| 6 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89006 | 0.89850 |
| 6 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88135 | 0.88984 |
| 6 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88135 | 0.88984 |
| 6 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88349 | 0.89194 |
| 6 | unsw-nb15-binary | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88886 | 0.89728 |
| 6 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89006 | 0.89850 |
| 6 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88135 | 0.88984 |
| 7 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 8 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |
| 9 | unsw-nb15-binary | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40498 | 0.68062 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | +0.00848 | +0.00853 |
| 2 | – | 7 | paired | +0.01299 | +0.01340 |
| 4 | backward_elimination | 3 | paired | -0.00462 | -0.00459 |
| 4 | best_party | 3 | paired | -0.00725 | -0.00730 |
| 4 | cost_aware | 3 | paired | -0.00725 | -0.00730 |
| 4 | diversity_selection | 3 | paired | -0.00462 | -0.00459 |
| 4 | dynamic_selection | 3 | paired | -0.00725 | -0.00730 |
| 4 | equal_weights | 3 | paired | -0.00462 | -0.00459 |
| 4 | exhaustive_selection | 3 | paired | -0.00462 | -0.00459 |
| 4 | forward_selection | 3 | paired | -0.00462 | -0.00459 |
| 4 | learned_weights | 3 | paired | -0.00725 | -0.00730 |
| 4 | stacking | 3 | paired | -0.00568 | -0.00570 |
| 4 | threshold | 3 | paired | -0.00725 | -0.00730 |
| 4 | top_k | 3 | paired | -0.00462 | -0.00459 |
| 5 | backward_elimination | 8 | paired | +0.00848 | +0.00853 |
| 5 | best_party | 8 | paired | +0.00848 | +0.00853 |
| 5 | cost_aware | 8 | paired | +0.00848 | +0.00853 |
| 5 | diversity_selection | 8 | paired | +0.00648 | +0.00658 |
| 5 | dynamic_selection | 8 | paired | +0.00936 | +0.00956 |
| 5 | equal_weights | 8 | paired | +0.00648 | +0.00658 |
| 5 | exhaustive_selection | 8 | paired | +0.00848 | +0.00853 |
| 5 | forward_selection | 8 | paired | +0.00848 | +0.00853 |
| 5 | learned_weights | 8 | paired | +0.00790 | +0.00794 |
| 5 | stacking | 8 | paired | +0.00975 | +0.00987 |
| 5 | threshold | 8 | paired | +0.00648 | +0.00658 |
| 5 | top_k | 8 | paired | +0.00848 | +0.00853 |
| 6 | backward_elimination | 7 | paired | +0.00441 | +0.00435 |
| 6 | best_party | 7 | paired | +0.00441 | +0.00435 |
| 6 | cost_aware | 7 | paired | +0.00441 | +0.00435 |
| 6 | diversity_selection | 7 | paired | +0.01312 | +0.01301 |
| 6 | dynamic_selection | 7 | paired | +0.01495 | +0.01489 |
| 6 | equal_weights | 7 | paired | +0.01312 | +0.01301 |
| 6 | exhaustive_selection | 7 | paired | +0.00441 | +0.00435 |
| 6 | forward_selection | 7 | paired | +0.00441 | +0.00435 |
| 6 | learned_weights | 7 | paired | +0.00655 | +0.00644 |
| 6 | stacking | 7 | paired | +0.01192 | +0.01179 |
| 6 | threshold | 7 | paired | +0.01312 | +0.01301 |
| 6 | top_k | 7 | paired | +0.00441 | +0.00435 |
| 9 | – | 3 | paired | -0.47443 | -0.20738 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00499 | +0.00500 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00188 | +0.00186 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00276 | +0.00277 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00276 | +0.00277 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00412 | +0.00410 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00188 | +0.00186 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00276 | +0.00277 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00533 | +0.00532 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00276 | +0.00277 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00499 | +0.00500 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00568 | +0.00571 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.15099 | -0.06182 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00240 | +0.00236 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1275 | 1.2779 | – | 4149248 | – |
| 2 | – | – | 0.0603 | 1.3171 | – | 4075520 | – |
| 3 | – | – | 133.2599 | 1.7173 | – | – | – |
| 4 | – | – | 136.4982 | – | backward_elimination 3.9763, best_party 1.6689, cost_aware 1.9217, diversity_selection 4.1757, dynamic_selection 3.1316, equal_weights 3.4223, exhaustive_selection 3.1903, forward_selection 3.0897, learned_weights 3.9821, stacking 2.8685, threshold 2.0089, top_k 3.6919 | 23633920 | – |
| 5 | – | – | 271.8735 | – | backward_elimination 1.7185, best_party 1.6761, cost_aware 1.7376, diversity_selection 3.7096, dynamic_selection 3.7381, equal_weights 3.2396, exhaustive_selection 1.8974, forward_selection 1.6401, learned_weights 3.8719, stacking 3.2442, threshold 4.2461, top_k 1.7876 | 26140672 | – |
| 6 | – | – | 172.9223 | – | backward_elimination 1.8737, best_party 1.3073, cost_aware 1.6003, diversity_selection 4.0476, dynamic_selection 4.5285, equal_weights 3.5114, exhaustive_selection 1.8134, forward_selection 1.3735, learned_weights 3.6074, stacking 3.2609, threshold 2.8939, top_k 1.5911 | 24252416 | – |
| 7 | – | – | 157.5939 | 1.7082 | – | – | – |
| 8 | – | – | 156.2401 | 2.7908 | – | – | – |
| 9 | – | – | 0.1015 | 1.5758 | – | 4063232 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
