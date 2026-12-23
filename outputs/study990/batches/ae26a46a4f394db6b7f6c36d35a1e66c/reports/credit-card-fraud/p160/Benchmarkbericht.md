# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86224 | 0.99928 |
| 2 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 3 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 4 | credit-card-fraud | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90129 | 0.99951 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90129 | 0.99951 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90129 | 0.99951 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90129 | 0.99951 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90129 | 0.99951 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.77864 | 0.99919 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.77864 | 0.99919 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90129 | 0.99951 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90129 | 0.99951 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90129 | 0.99951 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90129 | 0.99951 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90129 | 0.99951 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90129 | 0.99951 |
| 6 | credit-card-fraud | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88240 | 0.99939 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86224 | 0.99928 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86224 | 0.99928 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86224 | 0.99928 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86224 | 0.99928 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63765 | 0.99889 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64101 | 0.99884 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86224 | 0.99928 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86224 | 0.99928 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86469 | 0.99930 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63099 | 0.99872 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86224 | 0.99928 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86224 | 0.99928 |
| 8 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88240 | 0.99939 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88240 | 0.99939 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88240 | 0.99939 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88240 | 0.99939 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58507 | 0.99881 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58507 | 0.99881 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88240 | 0.99939 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88240 | 0.99939 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88240 | 0.99939 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90414 | 0.99953 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88240 | 0.99939 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88240 | 0.99939 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.04242 | -0.00030 |
| 4 | – | 8 | paired | -0.00574 | -0.00004 |
| 5 | backward_elimination | 8 | paired | -0.00574 | -0.00004 |
| 5 | best_party | 8 | paired | -0.00574 | -0.00004 |
| 5 | cost_aware | 8 | paired | -0.00574 | -0.00004 |
| 5 | diversity_selection | 8 | paired | -0.00574 | -0.00004 |
| 5 | dynamic_selection | 8 | paired | -0.12838 | -0.00035 |
| 5 | equal_weights | 8 | paired | -0.12838 | -0.00035 |
| 5 | exhaustive_selection | 8 | paired | -0.00574 | -0.00004 |
| 5 | forward_selection | 8 | paired | -0.00574 | -0.00004 |
| 5 | learned_weights | 8 | paired | -0.00574 | -0.00004 |
| 5 | stacking | 8 | paired | -0.00574 | -0.00004 |
| 5 | threshold | 8 | paired | -0.00574 | -0.00004 |
| 5 | top_k | 8 | paired | -0.00574 | -0.00004 |
| 6 | – | 2 | paired | -0.00156 | +0.00000 |
| 7 | backward_elimination | 3 | paired | -0.04242 | -0.00030 |
| 7 | best_party | 3 | paired | -0.04242 | -0.00030 |
| 7 | cost_aware | 3 | paired | -0.04242 | -0.00030 |
| 7 | diversity_selection | 3 | paired | -0.04242 | -0.00030 |
| 7 | dynamic_selection | 3 | paired | -0.26700 | -0.00068 |
| 7 | equal_weights | 3 | paired | -0.26364 | -0.00074 |
| 7 | exhaustive_selection | 3 | paired | -0.04242 | -0.00030 |
| 7 | forward_selection | 3 | paired | -0.04242 | -0.00030 |
| 7 | learned_weights | 3 | paired | -0.03997 | -0.00028 |
| 7 | stacking | 3 | paired | -0.27366 | -0.00086 |
| 7 | threshold | 3 | paired | -0.04242 | -0.00030 |
| 7 | top_k | 3 | paired | -0.04242 | -0.00030 |
| 9 | backward_elimination | 2 | paired | -0.00156 | +0.00000 |
| 9 | best_party | 2 | paired | -0.00156 | +0.00000 |
| 9 | cost_aware | 2 | paired | -0.00156 | +0.00000 |
| 9 | diversity_selection | 2 | paired | -0.00156 | +0.00000 |
| 9 | dynamic_selection | 2 | paired | -0.29888 | -0.00058 |
| 9 | equal_weights | 2 | paired | -0.29888 | -0.00058 |
| 9 | exhaustive_selection | 2 | paired | -0.00156 | +0.00000 |
| 9 | forward_selection | 2 | paired | -0.00156 | +0.00000 |
| 9 | learned_weights | 2 | paired | -0.00156 | +0.00000 |
| 9 | stacking | 2 | paired | +0.02018 | +0.00014 |
| 9 | threshold | 2 | paired | -0.00156 | +0.00000 |
| 9 | top_k | 2 | paired | -0.00156 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01657 | -0.00011 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01657 | -0.00011 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01657 | -0.00011 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01657 | -0.00011 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.23142 | -0.00054 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01657 | -0.00011 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01657 | -0.00011 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01657 | -0.00011 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01576 | -0.00011 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01657 | -0.00011 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08641 | -0.00025 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01657 | -0.00011 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.23030 | -0.00056 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0447 | 0.2371 | – | 7864320 | – |
| 2 | – | – | 11.4684 | 0.2908 | – | – | – |
| 3 | – | – | 15.1171 | 0.2874 | – | – | – |
| 4 | – | – | 0.0422 | 0.2519 | – | 7970816 | – |
| 5 | – | – | 492.6507 | – | backward_elimination 0.1317, best_party 0.1018, cost_aware 0.1110, diversity_selection 0.1108, dynamic_selection 0.2559, equal_weights 0.1671, exhaustive_selection 0.1311, forward_selection 0.1348, learned_weights 0.2422, stacking 0.2700, threshold 0.1671, top_k 0.1278 | 9469952 | – |
| 6 | – | – | 0.0631 | 0.2591 | – | 6615040 | – |
| 7 | – | – | 430.8861 | – | backward_elimination 0.0954, best_party 0.1381, cost_aware 0.0875, diversity_selection 0.1018, dynamic_selection 0.4027, equal_weights 0.2404, exhaustive_selection 0.2113, forward_selection 0.1189, learned_weights 0.2508, stacking 0.2423, threshold 0.1412, top_k 0.1292 | 9838592 | – |
| 8 | – | – | 41.1954 | 0.3103 | – | – | – |
| 9 | – | – | 231.5766 | – | backward_elimination 0.0880, best_party 0.1349, cost_aware 0.1377, diversity_selection 0.1089, dynamic_selection 0.1954, equal_weights 0.1866, exhaustive_selection 0.1274, forward_selection 0.1465, learned_weights 0.3056, stacking 0.2559, threshold 0.1313, top_k 0.0815 | 9637888 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
