# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99942 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89523 | 0.99953 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99942 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89523 | 0.99953 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89523 | 0.99953 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68453 | 0.99898 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89523 | 0.99953 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89523 | 0.99953 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89247 | 0.99949 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88623 | 0.99947 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99942 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87385 | 0.99946 |
| 3 | credit-card-fraud | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84570 | 0.99914 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99942 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99942 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99942 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99942 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.76450 | 0.99916 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87487 | 0.99947 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99942 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99942 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89013 | 0.99953 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87487 | 0.99947 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99942 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84570 | 0.99914 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84570 | 0.99914 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58507 | 0.99881 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 7 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 8 | credit-card-fraud | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88115 | 0.99942 |
| 9 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.00280 | +0.00004 |
| 2 | backward_elimination | 9 | paired | -0.01180 | -0.00002 |
| 2 | best_party | 9 | paired | -0.02588 | -0.00012 |
| 2 | cost_aware | 9 | paired | -0.01180 | -0.00002 |
| 2 | diversity_selection | 9 | paired | -0.01180 | -0.00002 |
| 2 | dynamic_selection | 9 | paired | -0.40736 | -0.00086 |
| 2 | equal_weights | 9 | paired | -0.22250 | -0.00056 |
| 2 | exhaustive_selection | 9 | paired | -0.01180 | -0.00002 |
| 2 | forward_selection | 9 | paired | -0.01180 | -0.00002 |
| 2 | learned_weights | 9 | paired | -0.01456 | -0.00005 |
| 2 | stacking | 9 | paired | -0.02080 | -0.00007 |
| 2 | threshold | 9 | paired | -0.02588 | -0.00012 |
| 2 | top_k | 9 | paired | -0.03318 | -0.00009 |
| 3 | – | 7 | paired | -0.05896 | -0.00044 |
| 4 | backward_elimination | 6 | paired | -0.00280 | +0.00004 |
| 4 | best_party | 6 | paired | -0.00280 | +0.00004 |
| 4 | cost_aware | 6 | paired | -0.00280 | +0.00004 |
| 4 | diversity_selection | 6 | paired | -0.00280 | +0.00004 |
| 4 | dynamic_selection | 6 | paired | -0.11946 | -0.00023 |
| 4 | equal_weights | 6 | paired | -0.00908 | +0.00009 |
| 4 | exhaustive_selection | 6 | paired | -0.00280 | +0.00004 |
| 4 | forward_selection | 6 | paired | -0.00280 | +0.00004 |
| 4 | learned_weights | 6 | paired | +0.00617 | +0.00014 |
| 4 | stacking | 6 | paired | -0.00908 | +0.00009 |
| 4 | threshold | 6 | paired | +0.01109 | +0.00016 |
| 4 | top_k | 6 | paired | -0.00280 | +0.00004 |
| 5 | backward_elimination | 7 | paired | -0.04887 | -0.00018 |
| 5 | best_party | 7 | paired | -0.05896 | -0.00044 |
| 5 | cost_aware | 7 | paired | -0.05896 | -0.00044 |
| 5 | diversity_selection | 7 | paired | -0.04887 | -0.00018 |
| 5 | dynamic_selection | 7 | paired | -0.31959 | -0.00077 |
| 5 | equal_weights | 7 | paired | -0.04887 | -0.00018 |
| 5 | exhaustive_selection | 7 | paired | -0.04887 | -0.00018 |
| 5 | forward_selection | 7 | paired | -0.04887 | -0.00018 |
| 5 | learned_weights | 7 | paired | -0.04887 | -0.00018 |
| 5 | stacking | 7 | paired | -0.04887 | -0.00018 |
| 5 | threshold | 7 | paired | -0.04887 | -0.00018 |
| 5 | top_k | 7 | paired | -0.04887 | -0.00018 |
| 8 | – | 9 | paired | -0.02588 | -0.00012 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02921 | -0.00018 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02116 | -0.00005 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02625 | -0.00005 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | -0.00008 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02921 | -0.00018 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02116 | -0.00005 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01909 | -0.00003 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02116 | -0.00005 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09349 | -0.00022 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02116 | -0.00005 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02122 | -0.00005 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.28213 | -0.00062 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02452 | -0.00014 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0295 | 0.2417 | – | 7979008 | – |
| 2 | – | – | 445.1296 | – | backward_elimination 0.2280, best_party 0.1120, cost_aware 0.2062, diversity_selection 0.2007, dynamic_selection 0.3446, equal_weights 0.2718, exhaustive_selection 0.1756, forward_selection 0.1604, learned_weights 0.3026, stacking 0.2845, threshold 0.1005, top_k 0.2044 | 9760768 | – |
| 3 | – | – | 0.0392 | 0.3053 | – | 6471680 | – |
| 4 | – | – | 295.2740 | – | backward_elimination 0.1083, best_party 0.1003, cost_aware 0.0954, diversity_selection 0.1003, dynamic_selection 0.2655, equal_weights 0.2452, exhaustive_selection 0.0959, forward_selection 0.0961, learned_weights 0.2806, stacking 0.2329, threshold 0.1644, top_k 0.0941 | 9400320 | – |
| 5 | – | – | 474.8060 | – | backward_elimination 0.3246, best_party 0.0923, cost_aware 0.0825, diversity_selection 0.2707, dynamic_selection 0.3047, equal_weights 0.3045, exhaustive_selection 0.2881, forward_selection 0.2936, learned_weights 0.3054, stacking 0.2769, threshold 0.1831, top_k 0.2863 | 9584640 | – |
| 6 | – | – | 13.6288 | 0.2781 | – | – | – |
| 7 | – | – | 15.0875 | 0.2641 | – | – | – |
| 8 | – | – | 0.0458 | 0.2955 | – | 6561792 | – |
| 9 | – | – | 40.1207 | 0.2840 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
