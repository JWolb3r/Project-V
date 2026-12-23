# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37616 | 0.70673 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36206 | 0.68576 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37616 | 0.70673 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37616 | 0.70673 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35504 | 0.70204 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37616 | 0.70673 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37616 | 0.70673 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37616 | 0.70673 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38482 | 0.70401 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37399 | 0.72926 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37616 | 0.70673 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37616 | 0.70673 |
| 3 | unsw-nb15-multiclass | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40585 | 0.72668 |
| 4 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 5 | unsw-nb15-multiclass | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38932 | 0.70837 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40585 | 0.72668 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40585 | 0.72668 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40585 | 0.72668 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40585 | 0.72668 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36057 | 0.71456 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37178 | 0.72266 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40585 | 0.72668 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40585 | 0.72668 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.39575 | 0.72900 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38864 | 0.73453 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40585 | 0.72668 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40585 | 0.72668 |
| 7 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 8 | unsw-nb15-multiclass | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.39974 | 0.72841 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.39974 | 0.72841 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.39974 | 0.72841 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.39974 | 0.72841 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.39974 | 0.72841 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.33848 | 0.70093 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35888 | 0.70913 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.39974 | 0.72841 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.39974 | 0.72841 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.39983 | 0.73137 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37744 | 0.73909 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.39974 | 0.72841 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.39974 | 0.72841 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.01514 | -0.01207 |
| 2 | best_party | 1 | paired | -0.02923 | -0.03304 |
| 2 | cost_aware | 1 | paired | -0.01514 | -0.01207 |
| 2 | diversity_selection | 1 | paired | -0.01514 | -0.01207 |
| 2 | dynamic_selection | 1 | paired | -0.03625 | -0.01676 |
| 2 | equal_weights | 1 | paired | -0.01514 | -0.01207 |
| 2 | exhaustive_selection | 1 | paired | -0.01514 | -0.01207 |
| 2 | forward_selection | 1 | paired | -0.01514 | -0.01207 |
| 2 | learned_weights | 1 | paired | -0.00647 | -0.01479 |
| 2 | stacking | 1 | paired | -0.01730 | +0.01046 |
| 2 | threshold | 1 | paired | -0.01514 | -0.01207 |
| 2 | top_k | 1 | paired | -0.01514 | -0.01207 |
| 3 | – | 7 | paired | +0.02130 | +0.00841 |
| 5 | – | 1 | paired | -0.00197 | -0.01043 |
| 6 | backward_elimination | 7 | paired | +0.02130 | +0.00841 |
| 6 | best_party | 7 | paired | +0.02130 | +0.00841 |
| 6 | cost_aware | 7 | paired | +0.02130 | +0.00841 |
| 6 | diversity_selection | 7 | paired | +0.02130 | +0.00841 |
| 6 | dynamic_selection | 7 | paired | -0.02398 | -0.00371 |
| 6 | equal_weights | 7 | paired | -0.01277 | +0.00440 |
| 6 | exhaustive_selection | 7 | paired | +0.02130 | +0.00841 |
| 6 | forward_selection | 7 | paired | +0.02130 | +0.00841 |
| 6 | learned_weights | 7 | paired | +0.01120 | +0.01073 |
| 6 | stacking | 7 | paired | +0.00409 | +0.01627 |
| 6 | threshold | 7 | paired | +0.02130 | +0.00841 |
| 6 | top_k | 7 | paired | +0.02130 | +0.00841 |
| 8 | – | 4 | paired | +0.01307 | +0.00958 |
| 9 | backward_elimination | 4 | paired | +0.01307 | +0.00958 |
| 9 | best_party | 4 | paired | +0.01307 | +0.00958 |
| 9 | cost_aware | 4 | paired | +0.01307 | +0.00958 |
| 9 | diversity_selection | 4 | paired | +0.01307 | +0.00958 |
| 9 | dynamic_selection | 4 | paired | -0.04819 | -0.01791 |
| 9 | equal_weights | 4 | paired | -0.02780 | -0.00971 |
| 9 | exhaustive_selection | 4 | paired | +0.01307 | +0.00958 |
| 9 | forward_selection | 4 | paired | +0.01307 | +0.00958 |
| 9 | learned_weights | 4 | paired | +0.01316 | +0.01254 |
| 9 | stacking | 4 | paired | -0.00923 | +0.02025 |
| 9 | threshold | 4 | paired | +0.01307 | +0.00958 |
| 9 | top_k | 4 | paired | +0.01307 | +0.00958 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00641 | +0.00198 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00641 | +0.00198 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01080 | +0.00252 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00641 | +0.00198 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00641 | +0.00198 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01857 | -0.00579 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00171 | -0.00502 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00641 | +0.00198 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03614 | -0.01279 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00596 | +0.00283 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00748 | +0.01566 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00641 | +0.00198 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00641 | +0.00198 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6528 | 213.3154 | – | – | – |
| 2 | – | – | 1.3088 | – | backward_elimination 236.0247, best_party 119.4704, cost_aware 242.4855, diversity_selection 235.2895, dynamic_selection 243.0147, equal_weights 239.3722, exhaustive_selection 240.4415, forward_selection 242.0125, learned_weights 232.1469, stacking 230.5650, threshold 225.9053, top_k 198.9412 | 24772608 | – |
| 3 | – | – | 0.2521 | 122.0384 | – | 3588096 | – |
| 4 | – | – | 0.8143 | 202.4894 | – | – | – |
| 5 | – | – | 0.3282 | 121.0938 | – | 3825664 | – |
| 6 | – | – | 1.3223 | – | backward_elimination 85.6794, best_party 88.9356, cost_aware 108.2223, diversity_selection 111.5063, dynamic_selection 220.1082, equal_weights 228.0677, exhaustive_selection 113.8424, forward_selection 117.1756, learned_weights 221.9137, stacking 222.0737, threshold 109.8286, top_k 111.4350 | 25477120 | – |
| 7 | – | – | 0.7934 | 208.3790 | – | – | – |
| 8 | – | – | 0.2624 | 121.1081 | – | 3133440 | – |
| 9 | – | – | 1.2449 | – | backward_elimination 110.0982, best_party 110.3777, cost_aware 109.2260, diversity_selection 111.7724, dynamic_selection 220.9770, equal_weights 219.3624, exhaustive_selection 106.1977, forward_selection 97.6467, learned_weights 161.0679, stacking 178.8927, threshold 105.1906, top_k 103.5464 | 25669632 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
