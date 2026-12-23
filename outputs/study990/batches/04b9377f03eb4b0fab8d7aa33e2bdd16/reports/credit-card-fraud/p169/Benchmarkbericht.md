# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90703 | 0.99954 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83882 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90703 | 0.99954 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90703 | 0.99954 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90703 | 0.99954 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.57377 | 0.99879 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83882 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90703 | 0.99954 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90703 | 0.99954 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90703 | 0.99954 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90703 | 0.99954 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90703 | 0.99954 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90703 | 0.99954 |
| 3 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 4 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 5 | credit-card-fraud | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 6 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90730 | 0.99956 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90730 | 0.99956 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90730 | 0.99956 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90730 | 0.99956 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.55032 | 0.99875 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.79888 | 0.99925 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90730 | 0.99956 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90730 | 0.99956 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90730 | 0.99956 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90447 | 0.99956 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90730 | 0.99956 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90730 | 0.99956 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.77534 | 0.99900 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.77534 | 0.99900 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.77534 | 0.99900 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.77534 | 0.99900 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78552 | 0.99921 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.77534 | 0.99900 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.77534 | 0.99900 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.77534 | 0.99900 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78552 | 0.99921 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.77534 | 0.99900 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.77534 | 0.99900 |
| 9 | credit-card-fraud | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90730 | 0.99956 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | +0.00237 | -0.00004 |
| 2 | backward_elimination | 4 | paired | -0.06584 | -0.00025 |
| 2 | best_party | 4 | paired | +0.00237 | -0.00004 |
| 2 | cost_aware | 4 | paired | +0.00237 | -0.00004 |
| 2 | diversity_selection | 4 | paired | +0.00237 | -0.00004 |
| 2 | dynamic_selection | 4 | paired | -0.33089 | -0.00079 |
| 2 | equal_weights | 4 | paired | -0.06584 | -0.00025 |
| 2 | exhaustive_selection | 4 | paired | +0.00237 | -0.00004 |
| 2 | forward_selection | 4 | paired | +0.00237 | -0.00004 |
| 2 | learned_weights | 4 | paired | +0.00237 | -0.00004 |
| 2 | stacking | 4 | paired | +0.00237 | -0.00004 |
| 2 | threshold | 4 | paired | +0.00237 | -0.00004 |
| 2 | top_k | 4 | paired | +0.00237 | -0.00004 |
| 5 | – | 6 | paired | -0.40736 | -0.00086 |
| 7 | backward_elimination | 3 | paired | +0.02335 | +0.00018 |
| 7 | best_party | 3 | paired | +0.02335 | +0.00018 |
| 7 | cost_aware | 3 | paired | +0.02335 | +0.00018 |
| 7 | diversity_selection | 3 | paired | +0.02335 | +0.00018 |
| 7 | dynamic_selection | 3 | paired | -0.33363 | -0.00063 |
| 7 | equal_weights | 3 | paired | -0.08508 | -0.00014 |
| 7 | exhaustive_selection | 3 | paired | +0.02335 | +0.00018 |
| 7 | forward_selection | 3 | paired | +0.02335 | +0.00018 |
| 7 | learned_weights | 3 | paired | +0.02335 | +0.00018 |
| 7 | stacking | 3 | paired | +0.02052 | +0.00018 |
| 7 | threshold | 3 | paired | +0.02335 | +0.00018 |
| 7 | top_k | 3 | paired | +0.02335 | +0.00018 |
| 8 | backward_elimination | 6 | paired | -0.13169 | -0.00054 |
| 8 | best_party | 6 | paired | -0.13169 | -0.00054 |
| 8 | cost_aware | 6 | paired | -0.13169 | -0.00054 |
| 8 | diversity_selection | 6 | paired | -0.13169 | -0.00054 |
| 8 | dynamic_selection | 6 | paired | -0.40736 | -0.00086 |
| 8 | equal_weights | 6 | paired | -0.12151 | -0.00033 |
| 8 | exhaustive_selection | 6 | paired | -0.13169 | -0.00054 |
| 8 | forward_selection | 6 | paired | -0.13169 | -0.00054 |
| 8 | learned_weights | 6 | paired | -0.13169 | -0.00054 |
| 8 | stacking | 6 | paired | -0.12151 | -0.00033 |
| 8 | threshold | 6 | paired | -0.13169 | -0.00054 |
| 8 | top_k | 6 | paired | -0.13169 | -0.00054 |
| 9 | – | 3 | paired | +0.02335 | +0.00018 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03532 | -0.00013 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03532 | -0.00013 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03287 | -0.00006 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03532 | -0.00013 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03532 | -0.00013 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03532 | -0.00013 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03532 | -0.00013 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.35729 | -0.00076 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03532 | -0.00013 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.12721 | -0.00024 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05806 | -0.00020 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.09081 | -0.00024 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03532 | -0.00013 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0326 | 0.1939 | – | 9633792 | – |
| 2 | – | – | 454.0754 | – | backward_elimination 0.2790, best_party 0.1026, cost_aware 0.1140, diversity_selection 0.0866, dynamic_selection 0.3690, equal_weights 0.2818, exhaustive_selection 0.1069, forward_selection 0.1129, learned_weights 0.2641, stacking 0.2922, threshold 0.0818, top_k 0.0933 | 9744384 | – |
| 3 | – | – | 12.0219 | 0.2489 | – | – | – |
| 4 | – | – | 12.6305 | 0.2370 | – | – | – |
| 5 | – | – | 0.0327 | 0.1696 | – | 9375744 | – |
| 6 | – | – | 41.8758 | 0.2431 | – | – | – |
| 7 | – | – | 243.5179 | – | backward_elimination 0.0833, best_party 0.0823, cost_aware 0.0769, diversity_selection 0.0837, dynamic_selection 0.3095, equal_weights 0.2422, exhaustive_selection 0.0793, forward_selection 0.0844, learned_weights 0.2982, stacking 0.2423, threshold 0.0989, top_k 0.0992 | 9244672 | – |
| 8 | – | – | 326.8680 | – | backward_elimination 0.1017, best_party 0.1010, cost_aware 0.0939, diversity_selection 0.0937, dynamic_selection 0.2929, equal_weights 0.2904, exhaustive_selection 0.1086, forward_selection 0.1068, learned_weights 0.2358, stacking 0.2401, threshold 0.0786, top_k 0.0869 | 9547776 | – |
| 9 | – | – | 0.0320 | 0.1756 | – | 9396224 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
