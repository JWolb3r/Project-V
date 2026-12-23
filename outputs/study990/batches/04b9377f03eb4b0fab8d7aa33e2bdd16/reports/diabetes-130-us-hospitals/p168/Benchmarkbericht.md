# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35504 | 0.54761 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34041 | 0.52761 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34041 | 0.52761 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34041 | 0.52761 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34017 | 0.55555 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26387 | 0.54943 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.30090 | 0.55441 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34041 | 0.52761 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34041 | 0.52761 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33677 | 0.55989 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34317 | 0.55965 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34017 | 0.55555 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34041 | 0.52761 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39025 | 0.57888 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39025 | 0.57888 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39025 | 0.57888 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39025 | 0.57888 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.32662 | 0.57046 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35153 | 0.57986 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39025 | 0.57888 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39025 | 0.57888 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37630 | 0.58563 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.40106 | 0.58891 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39025 | 0.57888 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39025 | 0.57888 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34020 | 0.55461 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.23448 | 0.54254 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37136 | 0.56146 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37136 | 0.56146 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37136 | 0.56146 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37136 | 0.56146 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25784 | 0.54623 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26583 | 0.54884 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37136 | 0.56146 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37136 | 0.56146 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34471 | 0.56032 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35117 | 0.56170 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37136 | 0.56146 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37136 | 0.56146 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | +0.12144 | +0.00817 |
| 4 | backward_elimination | 6 | paired | -0.04636 | -0.05311 |
| 4 | best_party | 6 | paired | -0.04636 | -0.05311 |
| 4 | cost_aware | 6 | paired | -0.04636 | -0.05311 |
| 4 | diversity_selection | 6 | paired | -0.04661 | -0.02517 |
| 4 | dynamic_selection | 6 | paired | -0.12291 | -0.03129 |
| 4 | equal_weights | 6 | paired | -0.08588 | -0.02631 |
| 4 | exhaustive_selection | 6 | paired | -0.04636 | -0.05311 |
| 4 | forward_selection | 6 | paired | -0.04636 | -0.05311 |
| 4 | learned_weights | 6 | paired | -0.05001 | -0.02083 |
| 4 | stacking | 6 | paired | -0.04361 | -0.02107 |
| 4 | threshold | 6 | paired | -0.04661 | -0.02517 |
| 4 | top_k | 6 | paired | -0.04636 | -0.05311 |
| 5 | backward_elimination | 3 | paired | +0.15664 | +0.03944 |
| 5 | best_party | 3 | paired | +0.15664 | +0.03944 |
| 5 | cost_aware | 3 | paired | +0.15664 | +0.03944 |
| 5 | diversity_selection | 3 | paired | +0.15664 | +0.03944 |
| 5 | dynamic_selection | 3 | paired | +0.09301 | +0.03102 |
| 5 | equal_weights | 3 | paired | +0.11792 | +0.04042 |
| 5 | exhaustive_selection | 3 | paired | +0.15664 | +0.03944 |
| 5 | forward_selection | 3 | paired | +0.15664 | +0.03944 |
| 5 | learned_weights | 3 | paired | +0.14269 | +0.04619 |
| 5 | stacking | 3 | paired | +0.16745 | +0.04947 |
| 5 | threshold | 3 | paired | +0.15664 | +0.03944 |
| 5 | top_k | 3 | paired | +0.15664 | +0.03944 |
| 7 | – | 6 | paired | -0.04658 | -0.02611 |
| 8 | – | 1 | paired | +0.00000 | +0.00000 |
| 9 | backward_elimination | 1 | paired | +0.13688 | +0.01892 |
| 9 | best_party | 1 | paired | +0.13688 | +0.01892 |
| 9 | cost_aware | 1 | paired | +0.13688 | +0.01892 |
| 9 | diversity_selection | 1 | paired | +0.13688 | +0.01892 |
| 9 | dynamic_selection | 1 | paired | +0.02336 | +0.00369 |
| 9 | equal_weights | 1 | paired | +0.03136 | +0.00631 |
| 9 | exhaustive_selection | 1 | paired | +0.13688 | +0.01892 |
| 9 | forward_selection | 1 | paired | +0.13688 | +0.01892 |
| 9 | learned_weights | 1 | paired | +0.11023 | +0.01778 |
| 9 | stacking | 1 | paired | +0.11669 | +0.01916 |
| 9 | threshold | 1 | paired | +0.13688 | +0.01892 |
| 9 | top_k | 1 | paired | +0.13688 | +0.01892 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.08239 | +0.00175 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.08230 | +0.01106 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.06764 | +0.01438 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00218 | +0.00114 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02113 | +0.00681 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.08239 | +0.00175 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02495 | -0.00598 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.08239 | +0.00175 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.08230 | +0.01106 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.08239 | +0.00175 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.08239 | +0.00175 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.08018 | +0.01585 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.08239 | +0.00175 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.6772 | 0.6240 | – | – | – |
| 2 | – | – | 0.0354 | 0.2423 | – | 12374016 | – |
| 3 | – | – | 5.1486 | 0.5554 | – | – | – |
| 4 | – | – | 286.4077 | – | backward_elimination 0.2515, best_party 0.2006, cost_aware 0.1974, diversity_selection 0.3914, dynamic_selection 0.5554, equal_weights 0.5520, exhaustive_selection 0.1807, forward_selection 0.1998, learned_weights 0.5703, stacking 0.5823, threshold 0.3783, top_k 0.2049 | 92561408 | – |
| 5 | – | – | 392.3983 | – | backward_elimination 0.1448, best_party 0.1552, cost_aware 0.1368, diversity_selection 0.1481, dynamic_selection 0.5713, equal_weights 0.6031, exhaustive_selection 0.1378, forward_selection 0.1437, learned_weights 0.5025, stacking 0.4924, threshold 0.1291, top_k 0.1208 | 97796096 | – |
| 6 | – | – | 262.1570 | 0.6908 | – | – | – |
| 7 | – | – | 0.0436 | 0.2718 | – | 14340096 | – |
| 8 | – | – | 0.0320 | 0.2965 | – | 13500416 | – |
| 9 | – | – | 130.4746 | – | backward_elimination 0.1504, best_party 0.1879, cost_aware 0.1545, diversity_selection 0.1907, dynamic_selection 0.6617, equal_weights 0.5327, exhaustive_selection 0.1778, forward_selection 0.2101, learned_weights 0.5629, stacking 0.5101, threshold 0.1869, top_k 0.1964 | 94920704 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
