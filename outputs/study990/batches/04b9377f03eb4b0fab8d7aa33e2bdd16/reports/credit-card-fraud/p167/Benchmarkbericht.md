# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81184 | 0.99896 |
| 2 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 3 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 4 | credit-card-fraud | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.80447 | 0.99912 |
| 5 | credit-card-fraud | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88447 | 0.99942 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89540 | 0.99951 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88447 | 0.99942 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89540 | 0.99951 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89540 | 0.99951 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81801 | 0.99930 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89540 | 0.99951 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89540 | 0.99951 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89540 | 0.99951 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83882 | 0.99933 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89523 | 0.99953 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89540 | 0.99951 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89540 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87586 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87486 | 0.99944 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87486 | 0.99944 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87586 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82415 | 0.99932 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88570 | 0.99949 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87586 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87586 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87890 | 0.99947 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87692 | 0.99947 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88570 | 0.99949 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87586 | 0.99946 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85468 | 0.99937 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85097 | 0.99932 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85097 | 0.99932 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85097 | 0.99932 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77864 | 0.99919 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85468 | 0.99937 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85468 | 0.99937 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85097 | 0.99932 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85368 | 0.99933 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83316 | 0.99930 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84463 | 0.99921 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85468 | 0.99937 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.09519 | -0.00058 |
| 4 | – | 3 | paired | -0.10019 | -0.00046 |
| 5 | – | 2 | paired | +0.00052 | +0.00004 |
| 6 | backward_elimination | 2 | paired | +0.01145 | +0.00012 |
| 6 | best_party | 2 | paired | +0.00052 | +0.00004 |
| 6 | cost_aware | 2 | paired | +0.01145 | +0.00012 |
| 6 | diversity_selection | 2 | paired | +0.01145 | +0.00012 |
| 6 | dynamic_selection | 2 | paired | -0.06595 | -0.00009 |
| 6 | equal_weights | 2 | paired | +0.01145 | +0.00012 |
| 6 | exhaustive_selection | 2 | paired | +0.01145 | +0.00012 |
| 6 | forward_selection | 2 | paired | +0.01145 | +0.00012 |
| 6 | learned_weights | 2 | paired | -0.04514 | -0.00005 |
| 6 | stacking | 2 | paired | +0.01128 | +0.00014 |
| 6 | threshold | 2 | paired | +0.01145 | +0.00012 |
| 6 | top_k | 2 | paired | +0.01145 | +0.00012 |
| 8 | backward_elimination | 3 | paired | -0.02879 | -0.00012 |
| 8 | best_party | 3 | paired | -0.02980 | -0.00014 |
| 8 | cost_aware | 3 | paired | -0.02980 | -0.00014 |
| 8 | diversity_selection | 3 | paired | -0.02879 | -0.00012 |
| 8 | dynamic_selection | 3 | paired | -0.08050 | -0.00026 |
| 8 | equal_weights | 3 | paired | -0.01896 | -0.00009 |
| 8 | exhaustive_selection | 3 | paired | -0.02879 | -0.00012 |
| 8 | forward_selection | 3 | paired | -0.02879 | -0.00012 |
| 8 | learned_weights | 3 | paired | -0.02576 | -0.00011 |
| 8 | stacking | 3 | paired | -0.02774 | -0.00011 |
| 8 | threshold | 3 | paired | -0.01896 | -0.00009 |
| 8 | top_k | 3 | paired | -0.02879 | -0.00012 |
| 9 | backward_elimination | 7 | paired | -0.05235 | -0.00018 |
| 9 | best_party | 7 | paired | -0.05605 | -0.00023 |
| 9 | cost_aware | 7 | paired | -0.05605 | -0.00023 |
| 9 | diversity_selection | 7 | paired | -0.05605 | -0.00023 |
| 9 | dynamic_selection | 7 | paired | -0.12838 | -0.00035 |
| 9 | equal_weights | 7 | paired | -0.05235 | -0.00018 |
| 9 | exhaustive_selection | 7 | paired | -0.05235 | -0.00018 |
| 9 | forward_selection | 7 | paired | -0.05605 | -0.00023 |
| 9 | learned_weights | 7 | paired | -0.05335 | -0.00021 |
| 9 | stacking | 7 | paired | -0.07387 | -0.00025 |
| 9 | threshold | 7 | paired | -0.06240 | -0.00033 |
| 9 | top_k | 7 | paired | -0.05235 | -0.00018 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01995 | -0.00005 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02447 | -0.00008 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02447 | -0.00008 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03011 | -0.00007 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02844 | -0.00011 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02323 | -0.00006 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04141 | -0.00012 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.06495 | -0.00033 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02323 | -0.00006 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02330 | -0.00010 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02480 | -0.00008 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02323 | -0.00006 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.09161 | -0.00023 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0319 | 0.1873 | – | 7950336 | – |
| 2 | – | – | 11.4691 | 0.3453 | – | – | – |
| 3 | – | – | 13.9150 | 0.2365 | – | – | – |
| 4 | – | – | 0.0376 | 0.2418 | – | 9375744 | – |
| 5 | – | – | 0.0377 | 0.2286 | – | 7901184 | – |
| 6 | – | – | 270.8625 | – | backward_elimination 0.2938, best_party 0.1124, cost_aware 0.3593, diversity_selection 0.2586, dynamic_selection 0.3166, equal_weights 0.2800, exhaustive_selection 0.2442, forward_selection 0.3108, learned_weights 0.2889, stacking 0.2662, threshold 0.2583, top_k 0.2774 | 9568256 | – |
| 7 | – | – | 42.1383 | 0.2072 | – | – | – |
| 8 | – | – | 407.4846 | – | backward_elimination 0.2893, best_party 0.1057, cost_aware 0.1052, diversity_selection 0.1870, dynamic_selection 0.2520, equal_weights 0.2271, exhaustive_selection 0.1870, forward_selection 0.1560, learned_weights 0.2518, stacking 0.2901, threshold 0.2383, top_k 0.1625 | 9752576 | – |
| 9 | – | – | 539.6473 | – | backward_elimination 0.2478, best_party 0.1089, cost_aware 0.0864, diversity_selection 0.0823, dynamic_selection 0.2925, equal_weights 0.2918, exhaustive_selection 0.2665, forward_selection 0.0984, learned_weights 0.2822, stacking 0.2865, threshold 0.3109, top_k 0.2662 | 10203136 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
