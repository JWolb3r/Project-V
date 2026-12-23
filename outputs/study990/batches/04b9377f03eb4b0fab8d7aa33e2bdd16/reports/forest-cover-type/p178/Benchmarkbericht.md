# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20982 | 0.53206 |
| 2 | forest-cover-type | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35271 | 0.67053 |
| 2 | forest-cover-type | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35271 | 0.67053 |
| 2 | forest-cover-type | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35271 | 0.67053 |
| 2 | forest-cover-type | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35271 | 0.67053 |
| 2 | forest-cover-type | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32384 | 0.68768 |
| 2 | forest-cover-type | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28214 | 0.66134 |
| 2 | forest-cover-type | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35271 | 0.67053 |
| 2 | forest-cover-type | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35271 | 0.67053 |
| 2 | forest-cover-type | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34793 | 0.67437 |
| 2 | forest-cover-type | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49424 | 0.71663 |
| 2 | forest-cover-type | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35271 | 0.67053 |
| 2 | forest-cover-type | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35271 | 0.67053 |
| 3 | forest-cover-type | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34477 | 0.67303 |
| 3 | forest-cover-type | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34477 | 0.67303 |
| 3 | forest-cover-type | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34477 | 0.67303 |
| 3 | forest-cover-type | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33790 | 0.68389 |
| 3 | forest-cover-type | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32709 | 0.68165 |
| 3 | forest-cover-type | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.27940 | 0.66016 |
| 3 | forest-cover-type | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34477 | 0.67303 |
| 3 | forest-cover-type | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34477 | 0.67303 |
| 3 | forest-cover-type | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34376 | 0.67461 |
| 3 | forest-cover-type | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51760 | 0.71677 |
| 3 | forest-cover-type | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34477 | 0.67303 |
| 3 | forest-cover-type | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34477 | 0.67303 |
| 4 | forest-cover-type | neural_network | 123 | central | identity / 1 | 0.34535 | 0.74567 |
| 5 | forest-cover-type | neural_network | 42 | central | identity / 1 | 0.46518 | 0.80623 |
| 6 | forest-cover-type | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.23106 | 0.53434 |
| 7 | forest-cover-type | neural_network | 456 | central | identity / 1 | 0.09365 | 0.48760 |
| 8 | forest-cover-type | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35271 | 0.67053 |
| 9 | forest-cover-type | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28580 | 0.66673 |
| 9 | forest-cover-type | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28580 | 0.66673 |
| 9 | forest-cover-type | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28580 | 0.66673 |
| 9 | forest-cover-type | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.29468 | 0.67050 |
| 9 | forest-cover-type | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.30242 | 0.67953 |
| 9 | forest-cover-type | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.27563 | 0.65639 |
| 9 | forest-cover-type | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.29816 | 0.60400 |
| 9 | forest-cover-type | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.29468 | 0.67050 |
| 9 | forest-cover-type | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28611 | 0.66960 |
| 9 | forest-cover-type | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46290 | 0.70469 |
| 9 | forest-cover-type | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.29468 | 0.67050 |
| 9 | forest-cover-type | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.29468 | 0.67050 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.13553 | -0.21361 |
| 2 | backward_elimination | 7 | paired | +0.25905 | +0.18293 |
| 2 | best_party | 7 | paired | +0.25905 | +0.18293 |
| 2 | cost_aware | 7 | paired | +0.25905 | +0.18293 |
| 2 | diversity_selection | 7 | paired | +0.25905 | +0.18293 |
| 2 | dynamic_selection | 7 | paired | +0.23019 | +0.20007 |
| 2 | equal_weights | 7 | paired | +0.18849 | +0.17374 |
| 2 | exhaustive_selection | 7 | paired | +0.25905 | +0.18293 |
| 2 | forward_selection | 7 | paired | +0.25905 | +0.18293 |
| 2 | learned_weights | 7 | paired | +0.25428 | +0.18677 |
| 2 | stacking | 7 | paired | +0.40059 | +0.22903 |
| 2 | threshold | 7 | paired | +0.25905 | +0.18293 |
| 2 | top_k | 7 | paired | +0.25905 | +0.18293 |
| 3 | backward_elimination | 4 | paired | -0.00059 | -0.07264 |
| 3 | best_party | 4 | paired | -0.00059 | -0.07264 |
| 3 | cost_aware | 4 | paired | -0.00059 | -0.07264 |
| 3 | diversity_selection | 4 | paired | -0.00745 | -0.06178 |
| 3 | dynamic_selection | 4 | paired | -0.01826 | -0.06402 |
| 3 | equal_weights | 4 | paired | -0.06595 | -0.08551 |
| 3 | exhaustive_selection | 4 | paired | -0.00059 | -0.07264 |
| 3 | forward_selection | 4 | paired | -0.00059 | -0.07264 |
| 3 | learned_weights | 4 | paired | -0.00159 | -0.07106 |
| 3 | stacking | 4 | paired | +0.17225 | -0.02890 |
| 3 | threshold | 4 | paired | -0.00059 | -0.07264 |
| 3 | top_k | 4 | paired | -0.00059 | -0.07264 |
| 6 | – | 5 | paired | -0.23412 | -0.27189 |
| 8 | – | 7 | paired | +0.25905 | +0.18293 |
| 9 | backward_elimination | 5 | paired | -0.17938 | -0.13950 |
| 9 | best_party | 5 | paired | -0.17938 | -0.13950 |
| 9 | cost_aware | 5 | paired | -0.17938 | -0.13950 |
| 9 | diversity_selection | 5 | paired | -0.17050 | -0.13573 |
| 9 | dynamic_selection | 5 | paired | -0.16276 | -0.12670 |
| 9 | equal_weights | 5 | paired | -0.18955 | -0.14984 |
| 9 | exhaustive_selection | 5 | paired | -0.16702 | -0.20222 |
| 9 | forward_selection | 5 | paired | -0.17050 | -0.13573 |
| 9 | learned_weights | 5 | paired | -0.17907 | -0.13662 |
| 9 | stacking | 5 | paired | -0.00228 | -0.10154 |
| 9 | threshold | 5 | paired | -0.17050 | -0.13573 |
| 9 | top_k | 5 | paired | -0.17050 | -0.13573 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02636 | -0.00974 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01639 | +0.00312 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02932 | -0.00848 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02454 | -0.00697 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02234 | -0.02054 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02636 | -0.00974 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02932 | -0.00848 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.19019 | +0.03286 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03687 | -0.10086 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02636 | -0.00974 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.03048 | -0.03064 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02932 | -0.00848 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02703 | -0.00486 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1488 | 0.6273 | – | 15179776 | – |
| 2 | – | – | 2247.5957 | – | backward_elimination 0.4240, best_party 0.2763, cost_aware 0.3746, diversity_selection 0.3533, dynamic_selection 1.9360, equal_weights 1.6883, exhaustive_selection 0.3391, forward_selection 0.3499, learned_weights 1.6460, stacking 1.5569, threshold 0.2951, top_k 0.2914 | 19423232 | – |
| 3 | – | – | 2633.4594 | – | backward_elimination 0.4584, best_party 0.4393, cost_aware 0.4045, diversity_selection 0.7785, dynamic_selection 1.8507, equal_weights 1.7003, exhaustive_selection 0.3635, forward_selection 0.4325, learned_weights 1.8492, stacking 1.8800, threshold 0.4036, top_k 0.3382 | 20627456 | – |
| 4 | – | – | 481.8063 | 0.8318 | – | – | – |
| 5 | – | – | 2427.3684 | 0.6895 | – | – | – |
| 6 | – | – | 0.1480 | 0.6046 | – | 16306176 | – |
| 7 | – | – | 18.4314 | 0.9577 | – | – | – |
| 8 | – | – | 0.1904 | 1.1018 | – | 15663104 | – |
| 9 | – | – | 1798.4355 | – | backward_elimination 0.7202, best_party 0.5793, cost_aware 0.3820, diversity_selection 0.7221, dynamic_selection 2.3585, equal_weights 2.3868, exhaustive_selection 0.7794, forward_selection 1.5932, learned_weights 2.1431, stacking 2.4502, threshold 1.2895, top_k 1.3327 | 20553728 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
