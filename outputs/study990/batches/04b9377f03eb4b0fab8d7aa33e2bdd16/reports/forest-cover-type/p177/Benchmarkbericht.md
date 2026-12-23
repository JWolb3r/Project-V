# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35271 | 0.67053 |
| 1 | forest-cover-type | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35271 | 0.67053 |
| 1 | forest-cover-type | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35271 | 0.67053 |
| 1 | forest-cover-type | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35271 | 0.67053 |
| 1 | forest-cover-type | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32384 | 0.68768 |
| 1 | forest-cover-type | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28214 | 0.66134 |
| 1 | forest-cover-type | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35271 | 0.67053 |
| 1 | forest-cover-type | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35271 | 0.67053 |
| 1 | forest-cover-type | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34793 | 0.67437 |
| 1 | forest-cover-type | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49424 | 0.71663 |
| 1 | forest-cover-type | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35271 | 0.67053 |
| 1 | forest-cover-type | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35271 | 0.67053 |
| 2 | forest-cover-type | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34477 | 0.67303 |
| 2 | forest-cover-type | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34477 | 0.67303 |
| 2 | forest-cover-type | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34477 | 0.67303 |
| 2 | forest-cover-type | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33790 | 0.68389 |
| 2 | forest-cover-type | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32709 | 0.68165 |
| 2 | forest-cover-type | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27940 | 0.66016 |
| 2 | forest-cover-type | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34477 | 0.67303 |
| 2 | forest-cover-type | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34477 | 0.67303 |
| 2 | forest-cover-type | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34376 | 0.67461 |
| 2 | forest-cover-type | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51760 | 0.71677 |
| 2 | forest-cover-type | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34477 | 0.67303 |
| 2 | forest-cover-type | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34477 | 0.67303 |
| 3 | forest-cover-type | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23106 | 0.53434 |
| 4 | forest-cover-type | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35271 | 0.67053 |
| 5 | forest-cover-type | neural_network | 123 | central | identity / 1 | 0.34535 | 0.74567 |
| 6 | forest-cover-type | neural_network | 42 | central | identity / 1 | 0.46518 | 0.80623 |
| 7 | forest-cover-type | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.20982 | 0.53206 |
| 8 | forest-cover-type | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28580 | 0.66673 |
| 8 | forest-cover-type | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28580 | 0.66673 |
| 8 | forest-cover-type | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28580 | 0.66673 |
| 8 | forest-cover-type | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29468 | 0.67050 |
| 8 | forest-cover-type | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30242 | 0.67953 |
| 8 | forest-cover-type | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27563 | 0.65639 |
| 8 | forest-cover-type | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29816 | 0.60400 |
| 8 | forest-cover-type | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29468 | 0.67050 |
| 8 | forest-cover-type | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28611 | 0.66960 |
| 8 | forest-cover-type | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46290 | 0.70469 |
| 8 | forest-cover-type | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29468 | 0.67050 |
| 8 | forest-cover-type | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29468 | 0.67050 |
| 9 | forest-cover-type | neural_network | 456 | central | identity / 1 | 0.09365 | 0.48760 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.25905 | +0.18293 |
| 1 | best_party | 9 | paired | +0.25905 | +0.18293 |
| 1 | cost_aware | 9 | paired | +0.25905 | +0.18293 |
| 1 | diversity_selection | 9 | paired | +0.25905 | +0.18293 |
| 1 | dynamic_selection | 9 | paired | +0.23019 | +0.20007 |
| 1 | equal_weights | 9 | paired | +0.18849 | +0.17374 |
| 1 | exhaustive_selection | 9 | paired | +0.25905 | +0.18293 |
| 1 | forward_selection | 9 | paired | +0.25905 | +0.18293 |
| 1 | learned_weights | 9 | paired | +0.25428 | +0.18677 |
| 1 | stacking | 9 | paired | +0.40059 | +0.22903 |
| 1 | threshold | 9 | paired | +0.25905 | +0.18293 |
| 1 | top_k | 9 | paired | +0.25905 | +0.18293 |
| 2 | backward_elimination | 5 | paired | -0.00059 | -0.07264 |
| 2 | best_party | 5 | paired | -0.00059 | -0.07264 |
| 2 | cost_aware | 5 | paired | -0.00059 | -0.07264 |
| 2 | diversity_selection | 5 | paired | -0.00745 | -0.06178 |
| 2 | dynamic_selection | 5 | paired | -0.01826 | -0.06402 |
| 2 | equal_weights | 5 | paired | -0.06595 | -0.08551 |
| 2 | exhaustive_selection | 5 | paired | -0.00059 | -0.07264 |
| 2 | forward_selection | 5 | paired | -0.00059 | -0.07264 |
| 2 | learned_weights | 5 | paired | -0.00159 | -0.07106 |
| 2 | stacking | 5 | paired | +0.17225 | -0.02890 |
| 2 | threshold | 5 | paired | -0.00059 | -0.07264 |
| 2 | top_k | 5 | paired | -0.00059 | -0.07264 |
| 3 | – | 6 | paired | -0.23412 | -0.27189 |
| 4 | – | 9 | paired | +0.25905 | +0.18293 |
| 7 | – | 5 | paired | -0.13553 | -0.21361 |
| 8 | backward_elimination | 6 | paired | -0.17938 | -0.13950 |
| 8 | best_party | 6 | paired | -0.17938 | -0.13950 |
| 8 | cost_aware | 6 | paired | -0.17938 | -0.13950 |
| 8 | diversity_selection | 6 | paired | -0.17050 | -0.13573 |
| 8 | dynamic_selection | 6 | paired | -0.16276 | -0.12670 |
| 8 | equal_weights | 6 | paired | -0.18955 | -0.14984 |
| 8 | exhaustive_selection | 6 | paired | -0.16702 | -0.20222 |
| 8 | forward_selection | 6 | paired | -0.17050 | -0.13573 |
| 8 | learned_weights | 6 | paired | -0.17907 | -0.13662 |
| 8 | stacking | 6 | paired | -0.00228 | -0.10154 |
| 8 | threshold | 6 | paired | -0.17050 | -0.13573 |
| 8 | top_k | 6 | paired | -0.17050 | -0.13573 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02636 | -0.00974 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02932 | -0.00848 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02932 | -0.00848 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.19019 | +0.03286 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02932 | -0.00848 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02636 | -0.00974 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02703 | -0.00486 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02234 | -0.02054 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.03048 | -0.03064 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01639 | +0.00312 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03687 | -0.10086 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02636 | -0.00974 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02454 | -0.00697 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2230.3675 | – | backward_elimination 0.3959, best_party 0.4231, cost_aware 0.3693, diversity_selection 0.2972, dynamic_selection 1.9245, equal_weights 1.5150, exhaustive_selection 0.3137, forward_selection 0.3050, learned_weights 1.6000, stacking 1.4974, threshold 0.3762, top_k 0.3307 | 18771968 | – |
| 2 | – | – | 2628.3880 | – | backward_elimination 0.4624, best_party 0.4219, cost_aware 0.3517, diversity_selection 0.5800, dynamic_selection 1.5302, equal_weights 1.4302, exhaustive_selection 0.4036, forward_selection 0.4004, learned_weights 1.9356, stacking 1.6578, threshold 0.3900, top_k 0.3624 | 19046400 | – |
| 3 | – | – | 0.1371 | 0.5346 | – | 16498688 | – |
| 4 | – | – | 0.1573 | 0.5926 | – | 15638528 | – |
| 5 | – | – | 481.8171 | 0.7609 | – | – | – |
| 6 | – | – | 2431.0184 | 0.7463 | – | – | – |
| 7 | – | – | 0.1611 | 0.6146 | – | 12849152 | – |
| 8 | – | – | 1790.1902 | – | backward_elimination 0.5049, best_party 0.2925, cost_aware 0.3718, diversity_selection 0.7523, dynamic_selection 2.6735, equal_weights 2.3109, exhaustive_selection 1.2292, forward_selection 1.0862, learned_weights 2.3007, stacking 2.4306, threshold 1.3571, top_k 0.6839 | 20467712 | – |
| 9 | – | – | 18.2021 | 0.7614 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
