# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 2 | credit-card-fraud | neural_network | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83604 | 0.99933 |
| 3 | credit-card-fraud | neural_network | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87484 | 0.99937 |
| 4 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 5 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 6 | credit-card-fraud | neural_network | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88623 | 0.99947 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88623 | 0.99947 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88623 | 0.99947 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89838 | 0.99953 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88697 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89838 | 0.99953 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88623 | 0.99947 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88623 | 0.99947 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88919 | 0.99949 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89838 | 0.99953 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88623 | 0.99947 |
| 8 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89027 | 0.99944 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89027 | 0.99944 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89027 | 0.99944 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89027 | 0.99944 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84172 | 0.99935 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89027 | 0.99944 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89027 | 0.99944 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89027 | 0.99944 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89847 | 0.99949 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89027 | 0.99944 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89027 | 0.99944 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.05936 | -0.00016 |
| 1 | best_party | 8 | paired | -0.06806 | -0.00019 |
| 1 | cost_aware | 8 | paired | -0.06806 | -0.00019 |
| 1 | diversity_selection | 8 | paired | -0.05936 | -0.00016 |
| 1 | dynamic_selection | 8 | paired | -0.06508 | -0.00018 |
| 1 | equal_weights | 8 | paired | -0.05936 | -0.00016 |
| 1 | exhaustive_selection | 8 | paired | -0.05936 | -0.00016 |
| 1 | forward_selection | 8 | paired | -0.05936 | -0.00016 |
| 1 | learned_weights | 8 | paired | -0.06806 | -0.00019 |
| 1 | stacking | 8 | paired | -0.06508 | -0.00018 |
| 1 | threshold | 8 | paired | -0.05936 | -0.00016 |
| 1 | top_k | 8 | paired | -0.05936 | -0.00016 |
| 2 | – | 5 | paired | -0.06862 | -0.00025 |
| 3 | – | 4 | paired | -0.00911 | -0.00002 |
| 6 | – | 8 | paired | -0.06806 | -0.00019 |
| 7 | backward_elimination | 4 | paired | +0.00228 | +0.00009 |
| 7 | best_party | 4 | paired | +0.00228 | +0.00009 |
| 7 | cost_aware | 4 | paired | +0.00228 | +0.00009 |
| 7 | diversity_selection | 4 | paired | +0.01443 | +0.00014 |
| 7 | dynamic_selection | 4 | paired | +0.00302 | +0.00012 |
| 7 | equal_weights | 4 | paired | +0.01443 | +0.00014 |
| 7 | exhaustive_selection | 4 | paired | +0.00228 | +0.00009 |
| 7 | forward_selection | 4 | paired | +0.00228 | +0.00009 |
| 7 | learned_weights | 4 | paired | +0.00523 | +0.00011 |
| 7 | stacking | 4 | paired | -0.00197 | +0.00011 |
| 7 | threshold | 4 | paired | +0.01443 | +0.00014 |
| 7 | top_k | 4 | paired | +0.00228 | +0.00009 |
| 9 | backward_elimination | 5 | paired | -0.01439 | -0.00014 |
| 9 | best_party | 5 | paired | -0.01439 | -0.00014 |
| 9 | cost_aware | 5 | paired | -0.01439 | -0.00014 |
| 9 | diversity_selection | 5 | paired | -0.01439 | -0.00014 |
| 9 | dynamic_selection | 5 | paired | -0.06569 | -0.00023 |
| 9 | equal_weights | 5 | paired | -0.06294 | -0.00023 |
| 9 | exhaustive_selection | 5 | paired | -0.01439 | -0.00014 |
| 9 | forward_selection | 5 | paired | -0.01439 | -0.00014 |
| 9 | learned_weights | 5 | paired | -0.01439 | -0.00014 |
| 9 | stacking | 5 | paired | -0.00618 | -0.00009 |
| 9 | threshold | 5 | paired | -0.01439 | -0.00014 |
| 9 | top_k | 5 | paired | -0.01439 | -0.00014 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03596 | -0.00008 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02382 | -0.00007 |
| neural_network | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01977 | -0.00005 |
| neural_network | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02672 | -0.00008 |
| neural_network | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02382 | -0.00007 |
| neural_network | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02441 | -0.00005 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04258 | -0.00009 |
| neural_network | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02382 | -0.00007 |
| neural_network | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04860 | -0.00015 |
| neural_network | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02382 | -0.00007 |
| neural_network | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01977 | -0.00005 |
| neural_network | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02672 | -0.00008 |
| neural_network | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02574 | -0.00008 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 414.5953 | – | backward_elimination 0.2236, best_party 0.1147, cost_aware 0.1439, diversity_selection 0.2484, dynamic_selection 0.2316, equal_weights 0.2492, exhaustive_selection 0.2224, forward_selection 0.2310, learned_weights 0.2690, stacking 0.2731, threshold 0.2405, top_k 0.2161 | 9719808 | – |
| 2 | – | – | 0.0338 | 0.2704 | – | 6524928 | – |
| 3 | – | – | 0.0337 | 0.2391 | – | 6574080 | – |
| 4 | – | – | 11.6704 | 0.2326 | – | – | – |
| 5 | – | – | 15.2712 | 0.2411 | – | – | – |
| 6 | – | – | 0.0367 | 0.2341 | – | 8695808 | – |
| 7 | – | – | 43.0776 | – | backward_elimination 0.0976, best_party 0.1015, cost_aware 0.1035, diversity_selection 0.2048, dynamic_selection 0.1855, equal_weights 0.2529, exhaustive_selection 0.0960, forward_selection 0.1020, learned_weights 0.1779, stacking 0.2160, threshold 0.1684, top_k 0.0846 | 9678848 | – |
| 8 | – | – | 42.9323 | 0.3168 | – | – | – |
| 9 | – | – | 254.9254 | – | backward_elimination 0.0889, best_party 0.0898, cost_aware 0.0887, diversity_selection 0.1172, dynamic_selection 0.2713, equal_weights 0.1935, exhaustive_selection 0.0923, forward_selection 0.0868, learned_weights 0.2212, stacking 0.1924, threshold 0.0882, top_k 0.1369 | 9650176 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
