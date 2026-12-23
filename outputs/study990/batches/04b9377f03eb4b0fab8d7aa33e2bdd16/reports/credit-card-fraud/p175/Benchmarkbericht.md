# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88835 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88957 | 0.99947 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87225 | 0.99935 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87225 | 0.99935 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88957 | 0.99947 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71851 | 0.99905 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86051 | 0.99940 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88957 | 0.99947 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88957 | 0.99947 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90140 | 0.99954 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87385 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89838 | 0.99953 |
| 2 | credit-card-fraud | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89218 | 0.99951 |
| 3 | credit-card-fraud | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84848 | 0.99919 |
| 4 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 5 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86138 | 0.99937 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86138 | 0.99937 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86138 | 0.99937 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.74220 | 0.99910 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86871 | 0.99944 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86138 | 0.99937 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85417 | 0.99935 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86051 | 0.99940 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86275 | 0.99940 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86348 | 0.99937 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87971 | 0.99946 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86348 | 0.99937 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86348 | 0.99937 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63765 | 0.99889 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81175 | 0.99928 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86348 | 0.99937 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86348 | 0.99937 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88448 | 0.99947 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86348 | 0.99937 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86348 | 0.99937 |
| 8 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 9 | credit-card-fraud | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.54968 | 0.99874 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.01630 | -0.00012 |
| 2 | backward_elimination | 5 | paired | -0.01508 | -0.00011 |
| 2 | best_party | 5 | paired | -0.03241 | -0.00023 |
| 2 | cost_aware | 5 | paired | -0.03241 | -0.00023 |
| 2 | diversity_selection | 5 | paired | -0.01508 | -0.00011 |
| 2 | dynamic_selection | 5 | paired | -0.18614 | -0.00053 |
| 2 | equal_weights | 5 | paired | -0.04415 | -0.00018 |
| 2 | exhaustive_selection | 5 | paired | -0.01508 | -0.00011 |
| 2 | forward_selection | 5 | paired | -0.01508 | -0.00011 |
| 2 | learned_weights | 5 | paired | -0.00326 | -0.00004 |
| 2 | stacking | 5 | paired | -0.03081 | -0.00012 |
| 2 | threshold | 5 | paired | -0.00628 | -0.00005 |
| 2 | top_k | 5 | paired | -0.01247 | -0.00007 |
| 3 | – | 8 | paired | -0.05855 | -0.00035 |
| 6 | backward_elimination | 4 | paired | -0.04201 | -0.00002 |
| 6 | best_party | 4 | paired | -0.02257 | -0.00002 |
| 6 | cost_aware | 4 | paired | -0.02257 | -0.00002 |
| 6 | diversity_selection | 4 | paired | -0.02257 | -0.00002 |
| 6 | dynamic_selection | 4 | paired | -0.14175 | -0.00028 |
| 6 | equal_weights | 4 | paired | -0.04201 | -0.00002 |
| 6 | exhaustive_selection | 4 | paired | -0.01524 | +0.00005 |
| 6 | forward_selection | 4 | paired | -0.02257 | -0.00002 |
| 6 | learned_weights | 4 | paired | -0.02978 | -0.00004 |
| 6 | stacking | 4 | paired | -0.01434 | +0.00007 |
| 6 | threshold | 4 | paired | -0.02345 | +0.00002 |
| 6 | top_k | 4 | paired | -0.02120 | +0.00002 |
| 7 | backward_elimination | 8 | paired | -0.04355 | -0.00018 |
| 7 | best_party | 8 | paired | -0.02732 | -0.00009 |
| 7 | cost_aware | 8 | paired | -0.04355 | -0.00018 |
| 7 | diversity_selection | 8 | paired | -0.04355 | -0.00018 |
| 7 | dynamic_selection | 8 | paired | -0.26937 | -0.00065 |
| 7 | equal_weights | 8 | paired | -0.09528 | -0.00026 |
| 7 | exhaustive_selection | 8 | paired | -0.04355 | -0.00018 |
| 7 | forward_selection | 8 | paired | -0.04355 | -0.00018 |
| 7 | learned_weights | 8 | paired | -0.02255 | -0.00007 |
| 7 | stacking | 8 | paired | -0.03742 | -0.00009 |
| 7 | threshold | 8 | paired | -0.04355 | -0.00018 |
| 7 | top_k | 8 | paired | -0.04355 | -0.00018 |
| 9 | – | 4 | paired | -0.33427 | -0.00065 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02462 | -0.00008 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02443 | -0.00007 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03284 | -0.00014 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02743 | -0.00011 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06048 | -0.00015 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02707 | -0.00010 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01853 | -0.00005 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03355 | -0.00010 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02752 | -0.00005 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19909 | -0.00049 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13637 | -0.00037 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02574 | -0.00008 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02707 | -0.00010 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0551 | 0.2617 | – | 8110080 | – |
| 2 | – | – | 459.3248 | – | backward_elimination 0.2949, best_party 0.0960, cost_aware 0.0998, diversity_selection 0.3244, dynamic_selection 0.5251, equal_weights 0.4530, exhaustive_selection 0.3420, forward_selection 0.2995, learned_weights 0.5076, stacking 0.5074, threshold 0.2891, top_k 0.1908 | 10305536 | – |
| 3 | – | – | 0.0807 | 0.2376 | – | 9355264 | – |
| 4 | – | – | 12.9139 | 0.2823 | – | – | – |
| 5 | – | – | 16.8759 | 0.2778 | – | – | – |
| 6 | – | – | 1006.0612 | – | backward_elimination 0.3706, best_party 0.0756, cost_aware 0.0769, diversity_selection 0.0779, dynamic_selection 0.4224, equal_weights 0.4154, exhaustive_selection 0.2491, forward_selection 0.0756, learned_weights 0.4413, stacking 0.4278, threshold 0.2139, top_k 0.2456 | 8912896 | – |
| 7 | – | – | 859.3067 | – | backward_elimination 0.2640, best_party 0.0935, cost_aware 0.1532, diversity_selection 0.1435, dynamic_selection 0.4681, equal_weights 0.4776, exhaustive_selection 0.1787, forward_selection 0.1617, learned_weights 0.4562, stacking 0.3981, threshold 0.1734, top_k 0.1780 | 9920512 | – |
| 8 | – | – | 43.1709 | 0.2380 | – | – | – |
| 9 | – | – | 0.0374 | 0.2809 | – | 7991296 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
