# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.39835 | 0.73639 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.39835 | 0.73639 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.39835 | 0.73639 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.39835 | 0.73639 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36434 | 0.73524 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37216 | 0.74004 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.39835 | 0.73639 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.39835 | 0.73639 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.39835 | 0.73639 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.43156 | 0.75280 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.39835 | 0.73639 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.39835 | 0.73639 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34916 | 0.74324 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34168 | 0.73335 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.41555 | 0.75028 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.41555 | 0.75028 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.41555 | 0.75028 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.41555 | 0.75028 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36099 | 0.73947 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37848 | 0.74655 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.41555 | 0.75028 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.41555 | 0.75028 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.41555 | 0.75028 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.43459 | 0.75890 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.41555 | 0.75028 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.41555 | 0.75028 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38222 | 0.73804 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38584 | 0.74403 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37582 | 0.74523 |
| 8 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.38038 | 0.74496 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36080 | 0.72834 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38222 | 0.73804 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38222 | 0.73804 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36080 | 0.72834 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34182 | 0.70610 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36080 | 0.72834 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36080 | 0.72834 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36080 | 0.72834 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36770 | 0.73393 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.41891 | 0.75804 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36080 | 0.72834 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36080 | 0.72834 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | +0.01796 | -0.00857 |
| 1 | best_party | 8 | paired | +0.01796 | -0.00857 |
| 1 | cost_aware | 8 | paired | +0.01796 | -0.00857 |
| 1 | diversity_selection | 8 | paired | +0.01796 | -0.00857 |
| 1 | dynamic_selection | 8 | paired | -0.01605 | -0.00972 |
| 1 | equal_weights | 8 | paired | -0.00822 | -0.00492 |
| 1 | exhaustive_selection | 8 | paired | +0.01796 | -0.00857 |
| 1 | forward_selection | 8 | paired | +0.01796 | -0.00857 |
| 1 | learned_weights | 8 | paired | +0.01796 | -0.00857 |
| 1 | stacking | 8 | paired | +0.05118 | +0.00784 |
| 1 | threshold | 8 | paired | +0.01796 | -0.00857 |
| 1 | top_k | 8 | paired | +0.01796 | -0.00857 |
| 2 | – | 7 | paired | -0.02666 | -0.00200 |
| 3 | – | 8 | paired | -0.03870 | -0.01161 |
| 4 | backward_elimination | 7 | paired | +0.03973 | +0.00505 |
| 4 | best_party | 7 | paired | +0.03973 | +0.00505 |
| 4 | cost_aware | 7 | paired | +0.03973 | +0.00505 |
| 4 | diversity_selection | 7 | paired | +0.03973 | +0.00505 |
| 4 | dynamic_selection | 7 | paired | -0.01483 | -0.00577 |
| 4 | equal_weights | 7 | paired | +0.00266 | +0.00131 |
| 4 | exhaustive_selection | 7 | paired | +0.03973 | +0.00505 |
| 4 | forward_selection | 7 | paired | +0.03973 | +0.00505 |
| 4 | learned_weights | 7 | paired | +0.03973 | +0.00505 |
| 4 | stacking | 7 | paired | +0.05877 | +0.01367 |
| 4 | threshold | 7 | paired | +0.03973 | +0.00505 |
| 4 | top_k | 7 | paired | +0.03973 | +0.00505 |
| 5 | – | 6 | paired | -0.00362 | -0.00599 |
| 9 | backward_elimination | 6 | paired | -0.02505 | -0.01569 |
| 9 | best_party | 6 | paired | -0.00362 | -0.00599 |
| 9 | cost_aware | 6 | paired | -0.00362 | -0.00599 |
| 9 | diversity_selection | 6 | paired | -0.02505 | -0.01569 |
| 9 | dynamic_selection | 6 | paired | -0.04402 | -0.03793 |
| 9 | equal_weights | 6 | paired | -0.02505 | -0.01569 |
| 9 | exhaustive_selection | 6 | paired | -0.02505 | -0.01569 |
| 9 | forward_selection | 6 | paired | -0.02505 | -0.01569 |
| 9 | learned_weights | 6 | paired | -0.01814 | -0.01010 |
| 9 | stacking | 6 | paired | +0.03307 | +0.01401 |
| 9 | threshold | 6 | paired | -0.02505 | -0.01569 |
| 9 | top_k | 6 | paired | -0.02505 | -0.01569 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01088 | -0.00640 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01088 | -0.00640 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01802 | -0.00317 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01318 | -0.00454 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02497 | -0.01781 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01020 | -0.00643 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02299 | -0.00653 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01088 | -0.00640 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01802 | -0.00317 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.04767 | +0.01184 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01088 | -0.00640 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01088 | -0.00640 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01088 | -0.00640 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 21.0414 | – | backward_elimination 3.8347, best_party 2.8547, cost_aware 2.8521, diversity_selection 2.3643, dynamic_selection 8.5355, equal_weights 6.7038, exhaustive_selection 2.5214, forward_selection 2.9817, learned_weights 6.1121, stacking 6.4157, threshold 2.8731, top_k 2.6428 | 24408064 | – |
| 2 | – | – | 0.2836 | 4.6505 | – | 4177920 | – |
| 3 | – | – | 0.2680 | 4.4411 | – | 5001216 | – |
| 4 | – | – | 23.0260 | – | backward_elimination 2.6016, best_party 2.3063, cost_aware 2.8364, diversity_selection 2.4818, dynamic_selection 5.6696, equal_weights 5.0975, exhaustive_selection 2.1568, forward_selection 2.2192, learned_weights 5.2242, stacking 4.8854, threshold 2.0923, top_k 2.1421 | 25718784 | – |
| 5 | – | – | 0.2346 | 3.9774 | – | 3747840 | – |
| 6 | – | – | 11.6280 | 6.0034 | – | – | – |
| 7 | – | – | 12.5452 | 5.6556 | – | – | – |
| 8 | – | – | 12.2520 | 4.3744 | – | – | – |
| 9 | – | – | 18.7084 | – | backward_elimination 4.5113, best_party 2.4684, cost_aware 2.7458, diversity_selection 4.8645, dynamic_selection 4.5059, equal_weights 4.2874, exhaustive_selection 4.3837, forward_selection 4.1762, learned_weights 4.1223, stacking 4.7880, threshold 4.0772, top_k 4.3768 | 24903680 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
