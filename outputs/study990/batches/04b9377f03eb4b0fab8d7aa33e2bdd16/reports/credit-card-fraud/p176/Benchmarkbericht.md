# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88957 | 0.99947 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87225 | 0.99935 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87225 | 0.99935 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88957 | 0.99947 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71851 | 0.99905 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86051 | 0.99940 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88957 | 0.99947 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88957 | 0.99947 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90140 | 0.99954 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87385 | 0.99946 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89838 | 0.99953 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89218 | 0.99951 |
| 2 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 3 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86138 | 0.99937 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86138 | 0.99937 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86138 | 0.99937 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.74220 | 0.99910 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86871 | 0.99944 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86138 | 0.99937 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85417 | 0.99935 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86051 | 0.99940 |
| 4 | credit-card-fraud | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86275 | 0.99940 |
| 5 | credit-card-fraud | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.54968 | 0.99874 |
| 6 | credit-card-fraud | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84848 | 0.99919 |
| 7 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 8 | credit-card-fraud | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88835 | 0.99946 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86348 | 0.99937 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87971 | 0.99946 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86348 | 0.99937 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86348 | 0.99937 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.63765 | 0.99889 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81175 | 0.99928 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86348 | 0.99937 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86348 | 0.99937 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88448 | 0.99947 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86348 | 0.99937 |
| 9 | credit-card-fraud | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86348 | 0.99937 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.01508 | -0.00011 |
| 1 | best_party | 3 | paired | -0.03241 | -0.00023 |
| 1 | cost_aware | 3 | paired | -0.03241 | -0.00023 |
| 1 | diversity_selection | 3 | paired | -0.01508 | -0.00011 |
| 1 | dynamic_selection | 3 | paired | -0.18614 | -0.00053 |
| 1 | equal_weights | 3 | paired | -0.04415 | -0.00018 |
| 1 | exhaustive_selection | 3 | paired | -0.01508 | -0.00011 |
| 1 | forward_selection | 3 | paired | -0.01508 | -0.00011 |
| 1 | learned_weights | 3 | paired | -0.00326 | -0.00004 |
| 1 | stacking | 3 | paired | -0.03081 | -0.00012 |
| 1 | threshold | 3 | paired | -0.00628 | -0.00005 |
| 1 | top_k | 3 | paired | -0.01247 | -0.00007 |
| 4 | backward_elimination | 2 | paired | -0.04201 | -0.00002 |
| 4 | best_party | 2 | paired | -0.02257 | -0.00002 |
| 4 | cost_aware | 2 | paired | -0.02257 | -0.00002 |
| 4 | diversity_selection | 2 | paired | -0.02257 | -0.00002 |
| 4 | dynamic_selection | 2 | paired | -0.14175 | -0.00028 |
| 4 | equal_weights | 2 | paired | -0.04201 | -0.00002 |
| 4 | exhaustive_selection | 2 | paired | -0.01524 | +0.00005 |
| 4 | forward_selection | 2 | paired | -0.02257 | -0.00002 |
| 4 | learned_weights | 2 | paired | -0.02978 | -0.00004 |
| 4 | stacking | 2 | paired | -0.01434 | +0.00007 |
| 4 | threshold | 2 | paired | -0.02345 | +0.00002 |
| 4 | top_k | 2 | paired | -0.02120 | +0.00002 |
| 5 | – | 2 | paired | -0.33427 | -0.00065 |
| 6 | – | 7 | paired | -0.05855 | -0.00035 |
| 8 | – | 3 | paired | -0.01630 | -0.00012 |
| 9 | backward_elimination | 7 | paired | -0.04355 | -0.00018 |
| 9 | best_party | 7 | paired | -0.02732 | -0.00009 |
| 9 | cost_aware | 7 | paired | -0.04355 | -0.00018 |
| 9 | diversity_selection | 7 | paired | -0.04355 | -0.00018 |
| 9 | dynamic_selection | 7 | paired | -0.26937 | -0.00065 |
| 9 | equal_weights | 7 | paired | -0.09528 | -0.00026 |
| 9 | exhaustive_selection | 7 | paired | -0.04355 | -0.00018 |
| 9 | forward_selection | 7 | paired | -0.04355 | -0.00018 |
| 9 | learned_weights | 7 | paired | -0.02255 | -0.00007 |
| 9 | stacking | 7 | paired | -0.03742 | -0.00009 |
| 9 | threshold | 7 | paired | -0.04355 | -0.00018 |
| 9 | top_k | 7 | paired | -0.04355 | -0.00018 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02752 | -0.00005 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02443 | -0.00007 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19909 | -0.00049 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03355 | -0.00010 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13637 | -0.00037 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01853 | -0.00005 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02707 | -0.00010 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06048 | -0.00015 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03284 | -0.00014 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02707 | -0.00010 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02462 | -0.00008 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02743 | -0.00011 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02574 | -0.00008 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 461.6078 | – | backward_elimination 0.2978, best_party 0.0956, cost_aware 0.1123, diversity_selection 0.3500, dynamic_selection 0.4373, equal_weights 0.6397, exhaustive_selection 0.3209, forward_selection 0.2843, learned_weights 0.4969, stacking 0.4140, threshold 0.2345, top_k 0.2091 | 9510912 | – |
| 2 | – | – | 12.5531 | 0.2762 | – | – | – |
| 3 | – | – | 14.0255 | 0.2620 | – | – | – |
| 4 | – | – | 1009.6603 | – | backward_elimination 0.3933, best_party 0.0758, cost_aware 0.1018, diversity_selection 0.0742, dynamic_selection 0.4673, equal_weights 0.4903, exhaustive_selection 0.3100, forward_selection 0.0885, learned_weights 0.5052, stacking 0.4131, threshold 0.1549, top_k 0.2953 | 9850880 | – |
| 5 | – | – | 0.0361 | 0.3127 | – | 6762496 | – |
| 6 | – | – | 0.0345 | 0.2711 | – | 5730304 | – |
| 7 | – | – | 43.3690 | 0.2658 | – | – | – |
| 8 | – | – | 0.0411 | 0.2423 | – | 8925184 | – |
| 9 | – | – | 862.9217 | – | backward_elimination 0.1495, best_party 0.1034, cost_aware 0.1461, diversity_selection 0.1538, dynamic_selection 0.4549, equal_weights 0.3747, exhaustive_selection 0.2145, forward_selection 0.2207, learned_weights 0.3610, stacking 0.4526, threshold 0.1484, top_k 0.1572 | 9699328 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
