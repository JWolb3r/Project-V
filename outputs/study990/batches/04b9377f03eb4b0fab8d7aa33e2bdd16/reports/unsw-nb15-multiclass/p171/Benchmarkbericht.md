# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24371 | 0.69777 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24687 | 0.68460 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24687 | 0.68460 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24687 | 0.68460 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23367 | 0.67170 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24371 | 0.69777 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24687 | 0.68460 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24687 | 0.68460 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24421 | 0.69715 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33145 | 0.73015 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24687 | 0.68460 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24687 | 0.68460 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24301 | 0.69774 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24345 | 0.70107 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24345 | 0.70107 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24301 | 0.69774 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.22444 | 0.65849 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24175 | 0.69475 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24301 | 0.69774 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24301 | 0.69774 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24305 | 0.69891 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35121 | 0.72481 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24301 | 0.69774 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24301 | 0.69774 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23715 | 0.67946 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23715 | 0.67946 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23715 | 0.67946 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.22744 | 0.65607 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.15394 | 0.54714 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.17611 | 0.56940 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23715 | 0.67946 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23715 | 0.67946 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23715 | 0.67956 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31369 | 0.69885 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23068 | 0.66979 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23715 | 0.67946 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23241 | 0.66674 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 7 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24325 | 0.69616 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23715 | 0.67946 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.00128 | -0.00321 |
| 2 | best_party | 8 | paired | +0.00188 | -0.01637 |
| 2 | cost_aware | 8 | paired | +0.00188 | -0.01637 |
| 2 | diversity_selection | 8 | paired | +0.00188 | -0.01637 |
| 2 | dynamic_selection | 8 | paired | -0.01132 | -0.02927 |
| 2 | equal_weights | 8 | paired | -0.00128 | -0.00321 |
| 2 | exhaustive_selection | 8 | paired | +0.00188 | -0.01637 |
| 2 | forward_selection | 8 | paired | +0.00188 | -0.01637 |
| 2 | learned_weights | 8 | paired | -0.00078 | -0.00383 |
| 2 | stacking | 8 | paired | +0.08646 | +0.02918 |
| 2 | threshold | 8 | paired | +0.00188 | -0.01637 |
| 2 | top_k | 8 | paired | +0.00188 | -0.01637 |
| 3 | backward_elimination | 1 | paired | -0.09332 | -0.03922 |
| 3 | best_party | 1 | paired | -0.09289 | -0.03588 |
| 3 | cost_aware | 1 | paired | -0.09289 | -0.03588 |
| 3 | diversity_selection | 1 | paired | -0.09332 | -0.03922 |
| 3 | dynamic_selection | 1 | paired | -0.11189 | -0.07846 |
| 3 | equal_weights | 1 | paired | -0.09458 | -0.04220 |
| 3 | exhaustive_selection | 1 | paired | -0.09332 | -0.03922 |
| 3 | forward_selection | 1 | paired | -0.09332 | -0.03922 |
| 3 | learned_weights | 1 | paired | -0.09328 | -0.03805 |
| 3 | stacking | 1 | paired | +0.01488 | -0.01215 |
| 3 | threshold | 1 | paired | -0.09332 | -0.03922 |
| 3 | top_k | 1 | paired | -0.09332 | -0.03922 |
| 4 | backward_elimination | 6 | paired | -0.02875 | -0.03680 |
| 4 | best_party | 6 | paired | -0.02875 | -0.03680 |
| 4 | cost_aware | 6 | paired | -0.02875 | -0.03680 |
| 4 | diversity_selection | 6 | paired | -0.03846 | -0.06019 |
| 4 | dynamic_selection | 6 | paired | -0.11197 | -0.16912 |
| 4 | equal_weights | 6 | paired | -0.08980 | -0.14686 |
| 4 | exhaustive_selection | 6 | paired | -0.02875 | -0.03680 |
| 4 | forward_selection | 6 | paired | -0.02875 | -0.03680 |
| 4 | learned_weights | 6 | paired | -0.02876 | -0.03671 |
| 4 | stacking | 6 | paired | +0.04778 | -0.01741 |
| 4 | threshold | 6 | paired | -0.03523 | -0.04647 |
| 4 | top_k | 6 | paired | -0.02875 | -0.03680 |
| 5 | – | 1 | paired | -0.10392 | -0.07022 |
| 7 | – | 8 | paired | -0.00174 | -0.00482 |
| 9 | – | 6 | paired | -0.02875 | -0.03680 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03992 | -0.02969 |
| neural_network | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04970 | -0.00013 |
| neural_network | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04480 | -0.03728 |
| neural_network | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03992 | -0.02969 |
| neural_network | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04330 | -0.03860 |
| neural_network | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04094 | -0.02619 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04007 | -0.03080 |
| neural_network | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04222 | -0.03402 |
| neural_network | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04007 | -0.03080 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07839 | -0.09229 |
| neural_network | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04112 | -0.02641 |
| neural_network | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04007 | -0.03080 |
| neural_network | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06189 | -0.06409 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 184.1489 | 2.3563 | – | – | – |
| 2 | – | – | 587.0134 | – | backward_elimination 3.9343, best_party 0.7421, cost_aware 0.9066, diversity_selection 0.7597, dynamic_selection 4.0779, equal_weights 4.0546, exhaustive_selection 0.8437, forward_selection 0.8576, learned_weights 3.8523, stacking 4.0810, threshold 0.8201, top_k 0.8058 | 23867392 | – |
| 3 | – | – | 600.1478 | – | backward_elimination 3.2429, best_party 0.8649, cost_aware 0.8301, diversity_selection 3.2459, dynamic_selection 4.2955, equal_weights 4.1284, exhaustive_selection 3.2024, forward_selection 3.6297, learned_weights 4.0725, stacking 4.0466, threshold 3.2973, top_k 3.0813 | 25669632 | – |
| 4 | – | – | 368.4907 | – | backward_elimination 0.8561, best_party 0.8729, cost_aware 0.8560, diversity_selection 1.6399, dynamic_selection 4.0396, equal_weights 3.8177, exhaustive_selection 0.8468, forward_selection 0.8635, learned_weights 3.8961, stacking 3.8459, threshold 1.5877, top_k 0.8581 | 25157632 | – |
| 5 | – | – | 0.0363 | 1.4823 | – | 3190784 | – |
| 6 | – | – | 139.8188 | 1.5811 | – | – | – |
| 7 | – | – | 0.0431 | 1.1292 | – | 3678208 | – |
| 8 | – | – | 183.2755 | 1.9541 | – | – | – |
| 9 | – | – | 0.0444 | 1.0634 | – | 3219456 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
