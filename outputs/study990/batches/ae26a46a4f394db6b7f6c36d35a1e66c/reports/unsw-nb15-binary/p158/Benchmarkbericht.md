# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86923 | 0.87792 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88867 | 0.89721 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85074 | 0.85946 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85074 | 0.85946 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88867 | 0.89721 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88991 | 0.89856 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88867 | 0.89721 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88867 | 0.89721 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88867 | 0.89721 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85784 | 0.86661 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87804 | 0.88680 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88867 | 0.89721 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88867 | 0.89721 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87075 | 0.87947 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87075 | 0.87947 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87075 | 0.87947 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88708 | 0.89555 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88962 | 0.89818 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88708 | 0.89555 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87075 | 0.87947 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87075 | 0.87947 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87286 | 0.88152 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88576 | 0.89434 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88708 | 0.89555 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87075 | 0.87947 |
| 4 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 5 | unsw-nb15-binary | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87075 | 0.87947 |
| 6 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 7 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |
| 8 | unsw-nb15-binary | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89122 | 0.90035 |
| 9 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88517 | 0.89363 |
| 9 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88458 | 0.89307 |
| 9 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88458 | 0.89307 |
| 9 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88517 | 0.89363 |
| 9 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89017 | 0.89864 |
| 9 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88517 | 0.89363 |
| 9 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88517 | 0.89363 |
| 9 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88517 | 0.89363 |
| 9 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88433 | 0.89276 |
| 9 | unsw-nb15-binary | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89015 | 0.89860 |
| 9 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88517 | 0.89363 |
| 9 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88517 | 0.89363 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.01018 | -0.01008 |
| 2 | backward_elimination | 6 | paired | +0.01174 | +0.01171 |
| 2 | best_party | 6 | paired | -0.02620 | -0.02603 |
| 2 | cost_aware | 6 | paired | -0.02620 | -0.02603 |
| 2 | diversity_selection | 6 | paired | +0.01174 | +0.01171 |
| 2 | dynamic_selection | 6 | paired | +0.01297 | +0.01307 |
| 2 | equal_weights | 6 | paired | +0.01174 | +0.01171 |
| 2 | exhaustive_selection | 6 | paired | +0.01174 | +0.01171 |
| 2 | forward_selection | 6 | paired | +0.01174 | +0.01171 |
| 2 | learned_weights | 6 | paired | -0.01910 | -0.01888 |
| 2 | stacking | 6 | paired | +0.00110 | +0.00131 |
| 2 | threshold | 6 | paired | +0.01174 | +0.01171 |
| 2 | top_k | 6 | paired | +0.01174 | +0.01171 |
| 3 | backward_elimination | 7 | paired | -0.00228 | -0.00197 |
| 3 | best_party | 7 | paired | -0.00228 | -0.00197 |
| 3 | cost_aware | 7 | paired | -0.00228 | -0.00197 |
| 3 | diversity_selection | 7 | paired | +0.01405 | +0.01410 |
| 3 | dynamic_selection | 7 | paired | +0.01659 | +0.01673 |
| 3 | equal_weights | 7 | paired | +0.01405 | +0.01410 |
| 3 | exhaustive_selection | 7 | paired | -0.00228 | -0.00197 |
| 3 | forward_selection | 7 | paired | -0.00228 | -0.00197 |
| 3 | learned_weights | 7 | paired | -0.00017 | +0.00007 |
| 3 | stacking | 7 | paired | +0.01273 | +0.01289 |
| 3 | threshold | 7 | paired | +0.01405 | +0.01410 |
| 3 | top_k | 7 | paired | -0.00228 | -0.00197 |
| 5 | – | 7 | paired | -0.00228 | -0.00197 |
| 8 | – | 6 | paired | +0.01428 | +0.01486 |
| 9 | backward_elimination | 4 | paired | +0.00575 | +0.00563 |
| 9 | best_party | 4 | paired | +0.00516 | +0.00507 |
| 9 | cost_aware | 4 | paired | +0.00516 | +0.00507 |
| 9 | diversity_selection | 4 | paired | +0.00575 | +0.00563 |
| 9 | dynamic_selection | 4 | paired | +0.01075 | +0.01064 |
| 9 | equal_weights | 4 | paired | +0.00575 | +0.00563 |
| 9 | exhaustive_selection | 4 | paired | +0.00575 | +0.00563 |
| 9 | forward_selection | 4 | paired | +0.00575 | +0.00563 |
| 9 | learned_weights | 4 | paired | +0.00492 | +0.00476 |
| 9 | stacking | 4 | paired | +0.01074 | +0.01060 |
| 9 | threshold | 4 | paired | +0.00575 | +0.00563 |
| 9 | top_k | 4 | paired | +0.00575 | +0.00563 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01051 | +0.01048 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00507 | +0.00512 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01344 | +0.01348 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00060 | +0.00094 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00777 | -0.00765 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00777 | -0.00765 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01051 | +0.01048 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00819 | +0.00827 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01051 | +0.01048 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00479 | -0.00468 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00507 | +0.00512 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00507 | +0.00512 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00507 | +0.00512 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0847 | 0.8355 | – | 2428928 | – |
| 2 | – | – | 188.0884 | – | backward_elimination 2.4494, best_party 0.7352, cost_aware 0.6004, diversity_selection 1.7134, dynamic_selection 2.3790, equal_weights 2.9946, exhaustive_selection 1.9847, forward_selection 2.5260, learned_weights 2.2678, stacking 2.3320, threshold 1.8284, top_k 1.8832 | 24391680 | – |
| 3 | – | – | 276.6436 | – | backward_elimination 0.6823, best_party 0.7932, cost_aware 0.5561, diversity_selection 2.0830, dynamic_selection 2.4289, equal_weights 2.5569, exhaustive_selection 0.7918, forward_selection 1.0496, learned_weights 2.4532, stacking 3.1959, threshold 2.2057, top_k 0.4850 | 26312704 | – |
| 4 | – | – | 142.4095 | 1.9467 | – | – | – |
| 5 | – | – | 0.1359 | 0.7667 | – | 3223552 | – |
| 6 | – | – | 141.4232 | 1.5071 | – | – | – |
| 7 | – | – | 154.1373 | 1.8075 | – | – | – |
| 8 | – | – | 0.0595 | 1.2650 | – | 2641920 | – |
| 9 | – | – | 278.0788 | – | backward_elimination 2.2991, best_party 1.5960, cost_aware 1.3776, diversity_selection 2.4153, dynamic_selection 2.7333, equal_weights 2.8038, exhaustive_selection 2.5071, forward_selection 2.2319, learned_weights 2.6746, stacking 2.2383, threshold 2.4424, top_k 2.3587 | 24125440 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
