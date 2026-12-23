# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77534 | 0.99900 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77534 | 0.99900 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77534 | 0.99900 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77534 | 0.99900 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78552 | 0.99921 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77534 | 0.99900 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77534 | 0.99900 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77534 | 0.99900 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78552 | 0.99921 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77534 | 0.99900 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77534 | 0.99900 |
| 2 | credit-card-fraud | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99868 |
| 3 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 4 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83882 | 0.99933 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90703 | 0.99954 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90703 | 0.99954 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90703 | 0.99954 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.57377 | 0.99879 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83882 | 0.99933 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90703 | 0.99954 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90703 | 0.99954 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90703 | 0.99954 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90703 | 0.99954 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90703 | 0.99954 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90703 | 0.99954 |
| 6 | credit-card-fraud | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90730 | 0.99956 |
| 7 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 8 | credit-card-fraud | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90703 | 0.99954 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90730 | 0.99956 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90730 | 0.99956 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90730 | 0.99956 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90730 | 0.99956 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.55032 | 0.99875 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.79888 | 0.99925 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90730 | 0.99956 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90730 | 0.99956 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90730 | 0.99956 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90447 | 0.99956 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90730 | 0.99956 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90730 | 0.99956 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.13169 | -0.00054 |
| 1 | best_party | 7 | paired | -0.13169 | -0.00054 |
| 1 | cost_aware | 7 | paired | -0.13169 | -0.00054 |
| 1 | diversity_selection | 7 | paired | -0.13169 | -0.00054 |
| 1 | dynamic_selection | 7 | paired | -0.40736 | -0.00086 |
| 1 | equal_weights | 7 | paired | -0.12151 | -0.00033 |
| 1 | exhaustive_selection | 7 | paired | -0.13169 | -0.00054 |
| 1 | forward_selection | 7 | paired | -0.13169 | -0.00054 |
| 1 | learned_weights | 7 | paired | -0.13169 | -0.00054 |
| 1 | stacking | 7 | paired | -0.12151 | -0.00033 |
| 1 | threshold | 7 | paired | -0.13169 | -0.00054 |
| 1 | top_k | 7 | paired | -0.13169 | -0.00054 |
| 2 | – | 7 | paired | -0.40736 | -0.00086 |
| 5 | backward_elimination | 4 | paired | -0.06584 | -0.00025 |
| 5 | best_party | 4 | paired | +0.00237 | -0.00004 |
| 5 | cost_aware | 4 | paired | +0.00237 | -0.00004 |
| 5 | diversity_selection | 4 | paired | +0.00237 | -0.00004 |
| 5 | dynamic_selection | 4 | paired | -0.33089 | -0.00079 |
| 5 | equal_weights | 4 | paired | -0.06584 | -0.00025 |
| 5 | exhaustive_selection | 4 | paired | +0.00237 | -0.00004 |
| 5 | forward_selection | 4 | paired | +0.00237 | -0.00004 |
| 5 | learned_weights | 4 | paired | +0.00237 | -0.00004 |
| 5 | stacking | 4 | paired | +0.00237 | -0.00004 |
| 5 | threshold | 4 | paired | +0.00237 | -0.00004 |
| 5 | top_k | 4 | paired | +0.00237 | -0.00004 |
| 6 | – | 3 | paired | +0.02335 | +0.00018 |
| 8 | – | 4 | paired | +0.00237 | -0.00004 |
| 9 | backward_elimination | 3 | paired | +0.02335 | +0.00018 |
| 9 | best_party | 3 | paired | +0.02335 | +0.00018 |
| 9 | cost_aware | 3 | paired | +0.02335 | +0.00018 |
| 9 | diversity_selection | 3 | paired | +0.02335 | +0.00018 |
| 9 | dynamic_selection | 3 | paired | -0.33363 | -0.00063 |
| 9 | equal_weights | 3 | paired | -0.08508 | -0.00014 |
| 9 | exhaustive_selection | 3 | paired | +0.02335 | +0.00018 |
| 9 | forward_selection | 3 | paired | +0.02335 | +0.00018 |
| 9 | learned_weights | 3 | paired | +0.02335 | +0.00018 |
| 9 | stacking | 3 | paired | +0.02052 | +0.00018 |
| 9 | threshold | 3 | paired | +0.02335 | +0.00018 |
| 9 | top_k | 3 | paired | +0.02335 | +0.00018 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03532 | -0.00013 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05806 | -0.00020 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.12721 | -0.00024 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03532 | -0.00013 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.35729 | -0.00076 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03532 | -0.00013 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.09081 | -0.00024 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03532 | -0.00013 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03532 | -0.00013 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03287 | -0.00006 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03532 | -0.00013 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03532 | -0.00013 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03532 | -0.00013 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 325.5650 | – | backward_elimination 0.0896, best_party 0.0978, cost_aware 0.1036, diversity_selection 0.1043, dynamic_selection 0.3678, equal_weights 0.3132, exhaustive_selection 0.1047, forward_selection 0.0958, learned_weights 0.2467, stacking 0.3151, threshold 0.0884, top_k 0.0792 | 9764864 | – |
| 2 | – | – | 0.0313 | 0.1731 | – | 6549504 | – |
| 3 | – | – | 12.0371 | 0.1943 | – | – | – |
| 4 | – | – | 12.6653 | 0.2086 | – | – | – |
| 5 | – | – | 455.8651 | – | backward_elimination 0.2549, best_party 0.0989, cost_aware 0.0960, diversity_selection 0.0927, dynamic_selection 0.2864, equal_weights 0.2755, exhaustive_selection 0.0913, forward_selection 0.1006, learned_weights 0.2860, stacking 0.2924, threshold 0.1019, top_k 0.0879 | 10117120 | – |
| 6 | – | – | 0.0356 | 0.2436 | – | 9474048 | – |
| 7 | – | – | 41.3363 | 0.2786 | – | – | – |
| 8 | – | – | 0.0325 | 0.2087 | – | 9367552 | – |
| 9 | – | – | 247.0390 | – | backward_elimination 0.1000, best_party 0.0979, cost_aware 0.1041, diversity_selection 0.1054, dynamic_selection 0.3115, equal_weights 0.2991, exhaustive_selection 0.1011, forward_selection 0.0934, learned_weights 0.2829, stacking 0.3214, threshold 0.0892, top_k 0.0997 | 10162176 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
