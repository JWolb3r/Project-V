# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 2 | unsw-nb15-binary | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81747 | 0.82571 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88299 | 0.89552 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88016 | 0.89268 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88016 | 0.89268 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88299 | 0.89552 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88341 | 0.89595 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89626 | 0.90874 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88299 | 0.89552 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88299 | 0.89552 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88016 | 0.89268 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87686 | 0.88937 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88016 | 0.89268 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88299 | 0.89552 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87189 | 0.88112 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86501 | 0.87592 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86771 | 0.87679 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87189 | 0.88112 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87946 | 0.89011 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87726 | 0.88790 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87189 | 0.88112 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87189 | 0.88112 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86202 | 0.87209 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87355 | 0.88289 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87275 | 0.88332 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86771 | 0.87679 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86616 | 0.87536 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87420 | 0.88458 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87420 | 0.88458 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86616 | 0.87536 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86025 | 0.86993 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.77172 | 0.77750 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86616 | 0.87536 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86616 | 0.87536 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87411 | 0.88438 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87743 | 0.88649 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87420 | 0.88458 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87420 | 0.88458 |
| 6 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 7 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |
| 8 | unsw-nb15-binary | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.77058 | 0.77825 |
| 9 | unsw-nb15-binary | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88016 | 0.89268 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.06195 | -0.06230 |
| 3 | backward_elimination | 7 | paired | +0.00996 | +0.01407 |
| 3 | best_party | 7 | paired | +0.00713 | +0.01124 |
| 3 | cost_aware | 7 | paired | +0.00713 | +0.01124 |
| 3 | diversity_selection | 7 | paired | +0.00996 | +0.01407 |
| 3 | dynamic_selection | 7 | paired | +0.01038 | +0.01450 |
| 3 | equal_weights | 7 | paired | +0.02322 | +0.02729 |
| 3 | exhaustive_selection | 7 | paired | +0.00996 | +0.01407 |
| 3 | forward_selection | 7 | paired | +0.00996 | +0.01407 |
| 3 | learned_weights | 7 | paired | +0.00713 | +0.01124 |
| 3 | stacking | 7 | paired | +0.00383 | +0.00792 |
| 3 | threshold | 7 | paired | +0.00713 | +0.01124 |
| 3 | top_k | 7 | paired | +0.00996 | +0.01407 |
| 4 | backward_elimination | 1 | paired | -0.00753 | -0.00688 |
| 4 | best_party | 1 | paired | -0.01440 | -0.01209 |
| 4 | cost_aware | 1 | paired | -0.01170 | -0.01121 |
| 4 | diversity_selection | 1 | paired | -0.00753 | -0.00688 |
| 4 | dynamic_selection | 1 | paired | +0.00004 | +0.00210 |
| 4 | equal_weights | 1 | paired | -0.00215 | -0.00010 |
| 4 | exhaustive_selection | 1 | paired | -0.00753 | -0.00688 |
| 4 | forward_selection | 1 | paired | -0.00753 | -0.00688 |
| 4 | learned_weights | 1 | paired | -0.01740 | -0.01591 |
| 4 | stacking | 1 | paired | -0.00587 | -0.00511 |
| 4 | threshold | 1 | paired | -0.00667 | -0.00468 |
| 4 | top_k | 1 | paired | -0.01170 | -0.01121 |
| 5 | backward_elimination | 6 | paired | -0.01078 | -0.01013 |
| 5 | best_party | 6 | paired | -0.00274 | -0.00091 |
| 5 | cost_aware | 6 | paired | -0.00274 | -0.00091 |
| 5 | diversity_selection | 6 | paired | -0.01078 | -0.01013 |
| 5 | dynamic_selection | 6 | paired | -0.01669 | -0.01556 |
| 5 | equal_weights | 6 | paired | -0.10522 | -0.10800 |
| 5 | exhaustive_selection | 6 | paired | -0.01078 | -0.01013 |
| 5 | forward_selection | 6 | paired | -0.01078 | -0.01013 |
| 5 | learned_weights | 6 | paired | -0.00283 | -0.00111 |
| 5 | stacking | 6 | paired | +0.00049 | +0.00100 |
| 5 | threshold | 6 | paired | -0.00274 | -0.00091 |
| 5 | top_k | 6 | paired | -0.00274 | -0.00091 |
| 8 | – | 6 | paired | -0.10636 | -0.10724 |
| 9 | – | 7 | paired | +0.00713 | +0.01124 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00244 | -0.00029 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00278 | -0.00098 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00334 | -0.00059 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00052 | +0.00127 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00437 | -0.00193 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00150 | +0.00065 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02805 | -0.02693 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00076 | +0.00188 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00278 | -0.00098 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00278 | -0.00098 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05373 | -0.05277 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00209 | +0.00035 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00278 | -0.00098 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 174.3647 | 2.0435 | – | – | – |
| 2 | – | – | 0.0644 | 1.9656 | – | 3993600 | – |
| 3 | – | – | 126.3037 | – | backward_elimination 3.5678, best_party 1.7977, cost_aware 1.7047, diversity_selection 2.3757, dynamic_selection 7.0850, equal_weights 6.5077, exhaustive_selection 2.4519, forward_selection 3.7060, learned_weights 7.6212, stacking 6.3444, threshold 1.1991, top_k 2.8451 | 26554368 | – |
| 4 | – | – | 514.0107 | – | backward_elimination 6.5648, best_party 1.6299, cost_aware 6.0973, diversity_selection 6.5877, dynamic_selection 7.6802, equal_weights 6.6454, exhaustive_selection 6.2624, forward_selection 5.0750, learned_weights 5.8597, stacking 7.7643, threshold 5.3506, top_k 5.2360 | 24932352 | – |
| 5 | – | – | 475.3350 | – | backward_elimination 3.2037, best_party 1.0227, cost_aware 1.0518, diversity_selection 3.6800, dynamic_selection 8.1287, equal_weights 7.5915, exhaustive_selection 1.8552, forward_selection 2.9110, learned_weights 6.6012, stacking 8.1373, threshold 1.0365, top_k 1.1472 | 24952832 | – |
| 6 | – | – | 167.8542 | 1.9720 | – | – | – |
| 7 | – | – | 169.1636 | 2.1707 | – | – | – |
| 8 | – | – | 0.0478 | 1.5206 | – | 3960832 | – |
| 9 | – | – | 0.1016 | 1.8326 | – | 4698112 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
