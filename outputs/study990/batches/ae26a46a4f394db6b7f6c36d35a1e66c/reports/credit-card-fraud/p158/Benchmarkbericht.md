# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79888 | 0.99925 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83536 | 0.99914 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83536 | 0.99914 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79888 | 0.99925 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77864 | 0.99919 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79888 | 0.99925 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79888 | 0.99925 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79888 | 0.99925 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83993 | 0.99917 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79226 | 0.99923 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79888 | 0.99925 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79888 | 0.99925 |
| 2 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 3 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 4 | credit-card-fraud | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85080 | 0.99921 |
| 5 | credit-card-fraud | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.76330 | 0.99893 |
| 6 | credit-card-fraud | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87890 | 0.99947 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86961 | 0.99946 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87890 | 0.99947 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87890 | 0.99947 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86961 | 0.99946 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85883 | 0.99942 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86961 | 0.99946 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86961 | 0.99946 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86961 | 0.99946 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88512 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86427 | 0.99944 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86961 | 0.99946 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85080 | 0.99921 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85080 | 0.99921 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85080 | 0.99921 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85080 | 0.99921 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.49967 | 0.99868 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.49967 | 0.99868 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85080 | 0.99921 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85080 | 0.99921 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86036 | 0.99928 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87573 | 0.99939 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85080 | 0.99921 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85080 | 0.99921 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.08508 | -0.00014 |
| 1 | best_party | 2 | paired | -0.04860 | -0.00025 |
| 1 | cost_aware | 2 | paired | -0.04860 | -0.00025 |
| 1 | diversity_selection | 2 | paired | -0.08508 | -0.00014 |
| 1 | dynamic_selection | 2 | paired | -0.10531 | -0.00019 |
| 1 | equal_weights | 2 | paired | -0.08508 | -0.00014 |
| 1 | exhaustive_selection | 2 | paired | -0.08508 | -0.00014 |
| 1 | forward_selection | 2 | paired | -0.08508 | -0.00014 |
| 1 | learned_weights | 2 | paired | -0.04402 | -0.00021 |
| 1 | stacking | 2 | paired | -0.09169 | -0.00016 |
| 1 | threshold | 2 | paired | -0.08508 | -0.00014 |
| 1 | top_k | 2 | paired | -0.08508 | -0.00014 |
| 4 | – | 3 | paired | -0.05386 | -0.00037 |
| 5 | – | 2 | paired | -0.12065 | -0.00046 |
| 6 | – | 8 | paired | -0.02813 | -0.00007 |
| 7 | backward_elimination | 8 | paired | -0.03742 | -0.00009 |
| 7 | best_party | 8 | paired | -0.02813 | -0.00007 |
| 7 | cost_aware | 8 | paired | -0.02813 | -0.00007 |
| 7 | diversity_selection | 8 | paired | -0.03742 | -0.00009 |
| 7 | dynamic_selection | 8 | paired | -0.04820 | -0.00012 |
| 7 | equal_weights | 8 | paired | -0.03742 | -0.00009 |
| 7 | exhaustive_selection | 8 | paired | -0.03742 | -0.00009 |
| 7 | forward_selection | 8 | paired | -0.03742 | -0.00009 |
| 7 | learned_weights | 8 | paired | -0.02191 | -0.00004 |
| 7 | stacking | 8 | paired | -0.04276 | -0.00011 |
| 7 | threshold | 8 | paired | -0.03742 | -0.00009 |
| 7 | top_k | 8 | paired | -0.03742 | -0.00009 |
| 9 | backward_elimination | 3 | paired | -0.05386 | -0.00037 |
| 9 | best_party | 3 | paired | -0.05386 | -0.00037 |
| 9 | cost_aware | 3 | paired | -0.05386 | -0.00037 |
| 9 | diversity_selection | 3 | paired | -0.05386 | -0.00037 |
| 9 | dynamic_selection | 3 | paired | -0.40499 | -0.00090 |
| 9 | equal_weights | 3 | paired | -0.40499 | -0.00090 |
| 9 | exhaustive_selection | 3 | paired | -0.05386 | -0.00037 |
| 9 | forward_selection | 3 | paired | -0.05386 | -0.00037 |
| 9 | learned_weights | 3 | paired | -0.04429 | -0.00030 |
| 9 | stacking | 3 | paired | -0.02892 | -0.00019 |
| 9 | threshold | 3 | paired | -0.05386 | -0.00037 |
| 9 | top_k | 3 | paired | -0.05386 | -0.00037 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05878 | -0.00020 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03674 | -0.00018 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.18616 | -0.00040 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05878 | -0.00020 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04353 | -0.00023 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06755 | -0.00030 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04353 | -0.00023 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05878 | -0.00020 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05878 | -0.00020 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05878 | -0.00020 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05878 | -0.00020 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.17583 | -0.00037 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05446 | -0.00015 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 189.4009 | – | backward_elimination 0.2589, best_party 0.1176, cost_aware 0.1055, diversity_selection 0.1824, dynamic_selection 0.1760, equal_weights 0.2561, exhaustive_selection 0.2861, forward_selection 0.2753, learned_weights 0.2889, stacking 0.3087, threshold 0.2511, top_k 0.2168 | 8908800 | – |
| 2 | – | – | 11.7844 | 0.2363 | – | – | – |
| 3 | – | – | 17.2298 | 0.2126 | – | – | – |
| 4 | – | – | 0.0398 | 0.2076 | – | 6909952 | – |
| 5 | – | – | 0.0363 | 0.2952 | – | 6619136 | – |
| 6 | – | – | 0.0360 | 0.2521 | – | 6594560 | – |
| 7 | – | – | 199.1802 | – | backward_elimination 0.4047, best_party 0.1707, cost_aware 0.1476, diversity_selection 0.2212, dynamic_selection 0.2617, equal_weights 0.2786, exhaustive_selection 0.3367, forward_selection 0.3090, learned_weights 0.2091, stacking 0.2004, threshold 0.1771, top_k 0.2113 | 10113024 | – |
| 8 | – | – | 39.4191 | 0.2116 | – | – | – |
| 9 | – | – | 109.8954 | – | backward_elimination 0.1003, best_party 0.1138, cost_aware 0.1360, diversity_selection 0.1164, dynamic_selection 0.3443, equal_weights 0.2126, exhaustive_selection 0.1887, forward_selection 0.0874, learned_weights 0.2239, stacking 0.2663, threshold 0.1575, top_k 0.2546 | 9822208 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
