# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86961 | 0.99946 |
| 1 | credit-card-fraud | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86961 | 0.99946 |
| 1 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85883 | 0.99942 |
| 1 | credit-card-fraud | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85330 | 0.99940 |
| 1 | credit-card-fraud | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86961 | 0.99946 |
| 1 | credit-card-fraud | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84767 | 0.99939 |
| 2 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90591 | 0.99956 |
| 2 | credit-card-fraud | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90591 | 0.99956 |
| 2 | credit-card-fraud | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90591 | 0.99956 |
| 2 | credit-card-fraud | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90591 | 0.99956 |
| 2 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89013 | 0.99953 |
| 2 | credit-card-fraud | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89013 | 0.99953 |
| 2 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90591 | 0.99956 |
| 2 | credit-card-fraud | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90591 | 0.99956 |
| 2 | credit-card-fraud | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90447 | 0.99956 |
| 2 | credit-card-fraud | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.91075 | 0.99960 |
| 2 | credit-card-fraud | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89013 | 0.99953 |
| 2 | credit-card-fraud | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90591 | 0.99956 |
| 3 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 4 | credit-card-fraud | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84767 | 0.99939 |
| 5 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 6 | credit-card-fraud | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86427 | 0.99944 |
| 6 | credit-card-fraud | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86427 | 0.99944 |
| 6 | credit-card-fraud | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86427 | 0.99944 |
| 6 | credit-card-fraud | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86427 | 0.99944 |
| 6 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85883 | 0.99942 |
| 6 | credit-card-fraud | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85883 | 0.99942 |
| 6 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86427 | 0.99944 |
| 6 | credit-card-fraud | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86427 | 0.99944 |
| 6 | credit-card-fraud | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87487 | 0.99947 |
| 6 | credit-card-fraud | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85883 | 0.99942 |
| 6 | credit-card-fraud | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85883 | 0.99942 |
| 6 | credit-card-fraud | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86427 | 0.99944 |
| 7 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 8 | credit-card-fraud | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86427 | 0.99944 |
| 9 | credit-card-fraud | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90591 | 0.99956 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.05065 | -0.00016 |
| 1 | best_party | 7 | paired | -0.05065 | -0.00016 |
| 1 | cost_aware | 7 | paired | -0.05065 | -0.00016 |
| 1 | diversity_selection | 7 | paired | -0.05065 | -0.00016 |
| 1 | dynamic_selection | 7 | paired | -0.02871 | -0.00009 |
| 1 | equal_weights | 7 | paired | -0.02871 | -0.00009 |
| 1 | exhaustive_selection | 7 | paired | -0.05065 | -0.00016 |
| 1 | forward_selection | 7 | paired | -0.05065 | -0.00016 |
| 1 | learned_weights | 7 | paired | -0.03949 | -0.00012 |
| 1 | stacking | 7 | paired | -0.04502 | -0.00014 |
| 1 | threshold | 7 | paired | -0.02871 | -0.00009 |
| 1 | top_k | 7 | paired | -0.05065 | -0.00016 |
| 2 | backward_elimination | 3 | paired | +0.00758 | +0.00002 |
| 2 | best_party | 3 | paired | +0.00758 | +0.00002 |
| 2 | cost_aware | 3 | paired | +0.00758 | +0.00002 |
| 2 | diversity_selection | 3 | paired | +0.00758 | +0.00002 |
| 2 | dynamic_selection | 3 | paired | -0.00820 | -0.00002 |
| 2 | equal_weights | 3 | paired | -0.00820 | -0.00002 |
| 2 | exhaustive_selection | 3 | paired | +0.00758 | +0.00002 |
| 2 | forward_selection | 3 | paired | +0.00758 | +0.00002 |
| 2 | learned_weights | 3 | paired | +0.00615 | +0.00002 |
| 2 | stacking | 3 | paired | +0.01243 | +0.00005 |
| 2 | threshold | 3 | paired | -0.00820 | -0.00002 |
| 2 | top_k | 3 | paired | +0.00758 | +0.00002 |
| 4 | – | 7 | paired | -0.05065 | -0.00016 |
| 6 | backward_elimination | 5 | paired | -0.03406 | -0.00011 |
| 6 | best_party | 5 | paired | -0.03406 | -0.00011 |
| 6 | cost_aware | 5 | paired | -0.03406 | -0.00011 |
| 6 | diversity_selection | 5 | paired | -0.03406 | -0.00011 |
| 6 | dynamic_selection | 5 | paired | -0.03949 | -0.00012 |
| 6 | equal_weights | 5 | paired | -0.03949 | -0.00012 |
| 6 | exhaustive_selection | 5 | paired | -0.03406 | -0.00011 |
| 6 | forward_selection | 5 | paired | -0.03406 | -0.00011 |
| 6 | learned_weights | 5 | paired | -0.02346 | -0.00007 |
| 6 | stacking | 5 | paired | -0.03949 | -0.00012 |
| 6 | threshold | 5 | paired | -0.03949 | -0.00012 |
| 6 | top_k | 5 | paired | -0.03406 | -0.00011 |
| 8 | – | 5 | paired | -0.03406 | -0.00011 |
| 9 | – | 3 | paired | +0.00758 | +0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02571 | -0.00008 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02571 | -0.00008 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01893 | -0.00006 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02547 | -0.00008 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02403 | -0.00007 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02571 | -0.00008 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02547 | -0.00008 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02571 | -0.00008 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02571 | -0.00008 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02571 | -0.00008 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02571 | -0.00008 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02547 | -0.00008 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02571 | -0.00008 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.8538 | – | backward_elimination 152.0493, best_party 160.9143, cost_aware 186.0202, diversity_selection 190.5040, dynamic_selection 371.6129, equal_weights 369.4355, exhaustive_selection 189.6156, forward_selection 187.0854, learned_weights 380.3185, stacking 368.1806, threshold 375.2728, top_k 199.3933 | 9641984 | – |
| 2 | – | – | 5.6807 | – | backward_elimination 173.6031, best_party 178.4281, cost_aware 139.5743, diversity_selection 134.6048, dynamic_selection 359.9093, equal_weights 363.5504, exhaustive_selection 174.4299, forward_selection 174.8687, learned_weights 372.0292, stacking 358.8232, threshold 366.7857, top_k 167.4451 | 10248192 | – |
| 3 | – | – | 0.5659 | 43.6614 | – | – | – |
| 4 | – | – | 0.4386 | 156.9606 | – | 5865472 | – |
| 5 | – | – | 0.7366 | 53.5714 | – | – | – |
| 6 | – | – | 6.6830 | – | backward_elimination 192.7419, best_party 185.0001, cost_aware 190.8477, diversity_selection 186.9448, dynamic_selection 383.3367, equal_weights 403.3008, exhaustive_selection 200.5904, forward_selection 199.4774, learned_weights 409.4229, stacking 430.3912, threshold 442.0415, top_k 214.2788 | 8974336 | – |
| 7 | – | – | 0.5819 | 47.5575 | – | – | – |
| 8 | – | – | 0.4083 | 159.5260 | – | 8019968 | – |
| 9 | – | – | 0.4315 | 147.5358 | – | 9498624 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
