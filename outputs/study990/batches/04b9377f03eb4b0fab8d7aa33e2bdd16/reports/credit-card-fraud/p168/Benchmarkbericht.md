# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81184 | 0.99896 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85468 | 0.99937 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85097 | 0.99932 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85097 | 0.99932 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85097 | 0.99932 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77864 | 0.99919 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85468 | 0.99937 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85468 | 0.99937 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85097 | 0.99932 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85368 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83316 | 0.99930 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84463 | 0.99921 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85468 | 0.99937 |
| 3 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 4 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87586 | 0.99946 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87486 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87486 | 0.99944 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87586 | 0.99946 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82415 | 0.99932 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88570 | 0.99949 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87586 | 0.99946 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87586 | 0.99946 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87890 | 0.99947 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87692 | 0.99947 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88570 | 0.99949 |
| 5 | credit-card-fraud | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87586 | 0.99946 |
| 6 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 7 | credit-card-fraud | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88447 | 0.99942 |
| 8 | credit-card-fraud | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.80447 | 0.99912 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89540 | 0.99951 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88447 | 0.99942 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89540 | 0.99951 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89540 | 0.99951 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81801 | 0.99930 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89540 | 0.99951 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89540 | 0.99951 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89540 | 0.99951 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83882 | 0.99933 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89523 | 0.99953 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89540 | 0.99951 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89540 | 0.99951 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.09519 | -0.00058 |
| 2 | backward_elimination | 6 | paired | -0.05235 | -0.00018 |
| 2 | best_party | 6 | paired | -0.05605 | -0.00023 |
| 2 | cost_aware | 6 | paired | -0.05605 | -0.00023 |
| 2 | diversity_selection | 6 | paired | -0.05605 | -0.00023 |
| 2 | dynamic_selection | 6 | paired | -0.12838 | -0.00035 |
| 2 | equal_weights | 6 | paired | -0.05235 | -0.00018 |
| 2 | exhaustive_selection | 6 | paired | -0.05235 | -0.00018 |
| 2 | forward_selection | 6 | paired | -0.05605 | -0.00023 |
| 2 | learned_weights | 6 | paired | -0.05335 | -0.00021 |
| 2 | stacking | 6 | paired | -0.07387 | -0.00025 |
| 2 | threshold | 6 | paired | -0.06240 | -0.00033 |
| 2 | top_k | 6 | paired | -0.05235 | -0.00018 |
| 5 | backward_elimination | 4 | paired | -0.02879 | -0.00012 |
| 5 | best_party | 4 | paired | -0.02980 | -0.00014 |
| 5 | cost_aware | 4 | paired | -0.02980 | -0.00014 |
| 5 | diversity_selection | 4 | paired | -0.02879 | -0.00012 |
| 5 | dynamic_selection | 4 | paired | -0.08050 | -0.00026 |
| 5 | equal_weights | 4 | paired | -0.01896 | -0.00009 |
| 5 | exhaustive_selection | 4 | paired | -0.02879 | -0.00012 |
| 5 | forward_selection | 4 | paired | -0.02879 | -0.00012 |
| 5 | learned_weights | 4 | paired | -0.02576 | -0.00011 |
| 5 | stacking | 4 | paired | -0.02774 | -0.00011 |
| 5 | threshold | 4 | paired | -0.01896 | -0.00009 |
| 5 | top_k | 4 | paired | -0.02879 | -0.00012 |
| 7 | – | 3 | paired | +0.00052 | +0.00004 |
| 8 | – | 4 | paired | -0.10019 | -0.00046 |
| 9 | backward_elimination | 3 | paired | +0.01145 | +0.00012 |
| 9 | best_party | 3 | paired | +0.00052 | +0.00004 |
| 9 | cost_aware | 3 | paired | +0.01145 | +0.00012 |
| 9 | diversity_selection | 3 | paired | +0.01145 | +0.00012 |
| 9 | dynamic_selection | 3 | paired | -0.06595 | -0.00009 |
| 9 | equal_weights | 3 | paired | +0.01145 | +0.00012 |
| 9 | exhaustive_selection | 3 | paired | +0.01145 | +0.00012 |
| 9 | forward_selection | 3 | paired | +0.01145 | +0.00012 |
| 9 | learned_weights | 3 | paired | -0.04514 | -0.00005 |
| 9 | stacking | 3 | paired | +0.01128 | +0.00014 |
| 9 | threshold | 3 | paired | +0.01145 | +0.00012 |
| 9 | top_k | 3 | paired | +0.01145 | +0.00012 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02844 | -0.00011 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02330 | -0.00010 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02447 | -0.00008 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01995 | -0.00005 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02447 | -0.00008 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02480 | -0.00008 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03011 | -0.00007 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02323 | -0.00006 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09161 | -0.00023 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02323 | -0.00006 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06495 | -0.00033 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02323 | -0.00006 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04141 | -0.00012 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0354 | 0.1868 | – | 6586368 | – |
| 2 | – | – | 541.8981 | – | backward_elimination 0.2546, best_party 0.1057, cost_aware 0.0918, diversity_selection 0.1130, dynamic_selection 0.3183, equal_weights 0.2968, exhaustive_selection 0.2534, forward_selection 0.0827, learned_weights 0.2468, stacking 0.2884, threshold 0.1994, top_k 0.2812 | 9805824 | – |
| 3 | – | – | 12.0022 | 0.1871 | – | – | – |
| 4 | – | – | 14.0206 | 0.2316 | – | – | – |
| 5 | – | – | 408.8639 | – | backward_elimination 0.1869, best_party 0.0805, cost_aware 0.0849, diversity_selection 0.1672, dynamic_selection 0.3392, equal_weights 0.2935, exhaustive_selection 0.1935, forward_selection 0.2040, learned_weights 0.3008, stacking 0.2687, threshold 0.2360, top_k 0.1727 | 9867264 | – |
| 6 | – | – | 42.5996 | 0.2906 | – | – | – |
| 7 | – | – | 0.0273 | 0.2601 | – | 6615040 | – |
| 8 | – | – | 0.0371 | 0.2720 | – | 7938048 | – |
| 9 | – | – | 270.5984 | – | backward_elimination 0.3293, best_party 0.0816, cost_aware 0.2902, diversity_selection 0.2464, dynamic_selection 0.2476, equal_weights 0.2794, exhaustive_selection 0.2457, forward_selection 0.2393, learned_weights 0.2809, stacking 0.2744, threshold 0.3798, top_k 0.2452 | 9818112 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
