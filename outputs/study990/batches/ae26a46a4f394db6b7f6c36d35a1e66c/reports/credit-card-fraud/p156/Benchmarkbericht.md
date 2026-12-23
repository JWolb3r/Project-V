# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88877 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88877 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89358 | 0.99953 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89505 | 0.99954 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86535 | 0.99932 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86535 | 0.99932 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87782 | 0.99946 |
| 3 | credit-card-fraud | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87579 | 0.99942 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83311 | 0.99912 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 6 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 7 | credit-card-fraud | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88877 | 0.99951 |
| 8 | credit-card-fraud | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82872 | 0.99909 |
| 9 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.00319 | -0.00002 |
| 1 | best_party | 6 | paired | -0.01589 | -0.00007 |
| 1 | cost_aware | 6 | paired | -0.01589 | -0.00007 |
| 1 | diversity_selection | 6 | paired | -0.00319 | -0.00002 |
| 1 | dynamic_selection | 6 | paired | -0.00961 | -0.00004 |
| 1 | equal_weights | 6 | paired | -0.00319 | -0.00002 |
| 1 | exhaustive_selection | 6 | paired | -0.00319 | -0.00002 |
| 1 | forward_selection | 6 | paired | -0.00319 | -0.00002 |
| 1 | learned_weights | 6 | paired | -0.01107 | -0.00005 |
| 1 | stacking | 6 | paired | -0.00961 | -0.00004 |
| 1 | threshold | 6 | paired | -0.00319 | -0.00002 |
| 1 | top_k | 6 | paired | -0.00319 | -0.00002 |
| 2 | backward_elimination | 9 | paired | -0.02921 | -0.00009 |
| 2 | best_party | 9 | paired | -0.04168 | -0.00023 |
| 2 | cost_aware | 9 | paired | -0.04168 | -0.00023 |
| 2 | diversity_selection | 9 | paired | -0.02921 | -0.00009 |
| 2 | dynamic_selection | 9 | paired | -0.02921 | -0.00009 |
| 2 | equal_weights | 9 | paired | -0.02921 | -0.00009 |
| 2 | exhaustive_selection | 9 | paired | -0.02921 | -0.00009 |
| 2 | forward_selection | 9 | paired | -0.02921 | -0.00009 |
| 2 | learned_weights | 9 | paired | -0.02921 | -0.00009 |
| 2 | stacking | 9 | paired | -0.02921 | -0.00009 |
| 2 | threshold | 9 | paired | -0.02921 | -0.00009 |
| 2 | top_k | 9 | paired | -0.02921 | -0.00009 |
| 3 | – | 9 | paired | -0.03123 | -0.00012 |
| 4 | backward_elimination | 5 | paired | -0.01969 | +0.00005 |
| 4 | best_party | 5 | paired | -0.05084 | -0.00026 |
| 4 | cost_aware | 5 | paired | -0.01969 | +0.00005 |
| 4 | diversity_selection | 5 | paired | -0.01969 | +0.00005 |
| 4 | dynamic_selection | 5 | paired | -0.01969 | +0.00005 |
| 4 | equal_weights | 5 | paired | -0.01969 | +0.00005 |
| 4 | exhaustive_selection | 5 | paired | -0.01969 | +0.00005 |
| 4 | forward_selection | 5 | paired | -0.01969 | +0.00005 |
| 4 | learned_weights | 5 | paired | -0.01969 | +0.00005 |
| 4 | stacking | 5 | paired | -0.01969 | +0.00005 |
| 4 | threshold | 5 | paired | -0.01969 | +0.00005 |
| 4 | top_k | 5 | paired | -0.01969 | +0.00005 |
| 7 | – | 6 | paired | -0.01589 | -0.00007 |
| 8 | – | 5 | paired | -0.05523 | -0.00030 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01950 | -0.00002 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01736 | -0.00002 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01736 | -0.00002 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01736 | -0.00002 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02575 | -0.00008 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01999 | -0.00003 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03614 | -0.00019 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01736 | -0.00002 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03412 | -0.00016 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01736 | -0.00002 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01950 | -0.00002 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01736 | -0.00002 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01736 | -0.00002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 145.7483 | – | backward_elimination 0.2121, best_party 0.1346, cost_aware 0.1350, diversity_selection 0.3569, dynamic_selection 0.2432, equal_weights 0.2231, exhaustive_selection 0.2466, forward_selection 0.2559, learned_weights 0.2718, stacking 0.2379, threshold 0.2362, top_k 0.3659 | 10317824 | – |
| 2 | – | – | 240.0525 | – | backward_elimination 0.2741, best_party 0.1246, cost_aware 0.1221, diversity_selection 0.2481, dynamic_selection 0.2529, equal_weights 0.3409, exhaustive_selection 0.3222, forward_selection 0.2947, learned_weights 0.2070, stacking 0.2246, threshold 0.2621, top_k 0.2619 | 9908224 | – |
| 3 | – | – | 0.0428 | 0.2642 | – | 6696960 | – |
| 4 | – | – | 230.2390 | – | backward_elimination 0.2215, best_party 0.0902, cost_aware 0.2567, diversity_selection 0.2670, dynamic_selection 0.2016, equal_weights 0.3334, exhaustive_selection 0.3095, forward_selection 0.1696, learned_weights 0.2304, stacking 0.3788, threshold 0.2295, top_k 0.2588 | 9998336 | – |
| 5 | – | – | 11.6766 | 0.2186 | – | – | – |
| 6 | – | – | 16.4135 | 0.2659 | – | – | – |
| 7 | – | – | 0.0438 | 0.2573 | – | 9535488 | – |
| 8 | – | – | 0.0288 | 0.2343 | – | 9654272 | – |
| 9 | – | – | 40.0058 | 0.2916 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
