# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 2 | unsw-nb15-binary | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86703 | 0.87692 |
| 3 | unsw-nb15-binary | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87628 | 0.88592 |
| 4 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86938 | 0.87786 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86737 | 0.87659 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86737 | 0.87659 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86938 | 0.87786 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88590 | 0.89504 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86938 | 0.87786 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86938 | 0.87786 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86938 | 0.87786 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87093 | 0.87991 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87816 | 0.88732 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86938 | 0.87786 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86938 | 0.87786 |
| 6 | unsw-nb15-binary | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87985 | 0.88867 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87985 | 0.88867 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87985 | 0.88867 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87985 | 0.88867 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87985 | 0.88867 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88300 | 0.89216 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86648 | 0.87496 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87985 | 0.88867 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87985 | 0.88867 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87985 | 0.88867 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88542 | 0.89441 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86648 | 0.87496 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87985 | 0.88867 |
| 8 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86578 | 0.87434 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87472 | 0.88382 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87472 | 0.88382 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86578 | 0.87434 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88768 | 0.89694 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86578 | 0.87434 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86578 | 0.87434 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86578 | 0.87434 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87970 | 0.88857 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88768 | 0.89694 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86578 | 0.87434 |
| 9 | unsw-nb15-binary | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86578 | 0.87434 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | +0.00114 | +0.00193 |
| 3 | – | 1 | paired | +0.01118 | +0.01171 |
| 5 | backward_elimination | 1 | paired | +0.00428 | +0.00364 |
| 5 | best_party | 1 | paired | +0.00227 | +0.00238 |
| 5 | cost_aware | 1 | paired | +0.00227 | +0.00238 |
| 5 | diversity_selection | 1 | paired | +0.00428 | +0.00364 |
| 5 | dynamic_selection | 1 | paired | +0.02080 | +0.02083 |
| 5 | equal_weights | 1 | paired | +0.00428 | +0.00364 |
| 5 | exhaustive_selection | 1 | paired | +0.00428 | +0.00364 |
| 5 | forward_selection | 1 | paired | +0.00428 | +0.00364 |
| 5 | learned_weights | 1 | paired | +0.00583 | +0.00570 |
| 5 | stacking | 1 | paired | +0.01306 | +0.01311 |
| 5 | threshold | 1 | paired | +0.00428 | +0.00364 |
| 5 | top_k | 1 | paired | +0.00428 | +0.00364 |
| 6 | – | 4 | paired | +0.01420 | +0.01389 |
| 7 | backward_elimination | 4 | paired | +0.01420 | +0.01389 |
| 7 | best_party | 4 | paired | +0.01420 | +0.01389 |
| 7 | cost_aware | 4 | paired | +0.01420 | +0.01389 |
| 7 | diversity_selection | 4 | paired | +0.01420 | +0.01389 |
| 7 | dynamic_selection | 4 | paired | +0.01734 | +0.01738 |
| 7 | equal_weights | 4 | paired | +0.00082 | +0.00018 |
| 7 | exhaustive_selection | 4 | paired | +0.01420 | +0.01389 |
| 7 | forward_selection | 4 | paired | +0.01420 | +0.01389 |
| 7 | learned_weights | 4 | paired | +0.01420 | +0.01389 |
| 7 | stacking | 4 | paired | +0.01976 | +0.01963 |
| 7 | threshold | 4 | paired | +0.00082 | +0.00018 |
| 7 | top_k | 4 | paired | +0.01420 | +0.01389 |
| 9 | backward_elimination | 8 | paired | -0.00011 | -0.00064 |
| 9 | best_party | 8 | paired | +0.00882 | +0.00883 |
| 9 | cost_aware | 8 | paired | +0.00882 | +0.00883 |
| 9 | diversity_selection | 8 | paired | -0.00011 | -0.00064 |
| 9 | dynamic_selection | 8 | paired | +0.02179 | +0.02196 |
| 9 | equal_weights | 8 | paired | -0.00011 | -0.00064 |
| 9 | exhaustive_selection | 8 | paired | -0.00011 | -0.00064 |
| 9 | forward_selection | 8 | paired | -0.00011 | -0.00064 |
| 9 | learned_weights | 8 | paired | +0.01381 | +0.01358 |
| 9 | stacking | 8 | paired | +0.02179 | +0.02196 |
| 9 | threshold | 8 | paired | -0.00011 | -0.00064 |
| 9 | top_k | 8 | paired | -0.00011 | -0.00064 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00612 | +0.00563 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00166 | +0.00106 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00612 | +0.00563 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00843 | +0.00837 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00612 | +0.00563 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00843 | +0.00837 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00612 | +0.00563 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01820 | +0.01823 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00884 | +0.00918 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00612 | +0.00563 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01128 | +0.01106 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00166 | +0.00106 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01998 | +0.02006 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5753 | 196.6440 | – | – | – |
| 2 | – | – | 0.1770 | 116.5195 | – | 4022272 | – |
| 3 | – | – | 0.1961 | 116.4131 | – | 3960832 | – |
| 4 | – | – | 0.4408 | 196.9644 | – | – | – |
| 5 | – | – | 0.9812 | – | backward_elimination 247.3203, best_party 129.0871, cost_aware 109.3573, diversity_selection 229.0153, dynamic_selection 240.3236, equal_weights 249.2673, exhaustive_selection 240.8957, forward_selection 236.1519, learned_weights 240.2330, stacking 229.9878, threshold 231.0837, top_k 238.3518 | 25505792 | – |
| 6 | – | – | 0.1821 | 110.5497 | – | 2879488 | – |
| 7 | – | – | 0.9891 | – | backward_elimination 117.5350, best_party 117.5727, cost_aware 129.7335, diversity_selection 123.6618, dynamic_selection 238.9937, equal_weights 254.9302, exhaustive_selection 114.8751, forward_selection 132.3198, learned_weights 246.7782, stacking 254.0475, threshold 233.8295, top_k 116.9725 | 26345472 | – |
| 8 | – | – | 0.5844 | 201.0031 | – | – | – |
| 9 | – | – | 1.1362 | – | backward_elimination 246.2941, best_party 111.9368, cost_aware 120.7970, diversity_selection 239.8418, dynamic_selection 243.8665, equal_weights 244.5262, exhaustive_selection 239.5525, forward_selection 230.6902, learned_weights 247.8955, stacking 237.8731, threshold 226.4295, top_k 248.9605 | 24002560 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
