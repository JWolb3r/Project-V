# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87385 | 0.99946 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88221 | 0.99944 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88221 | 0.99944 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87385 | 0.99946 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63765 | 0.99889 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83019 | 0.99933 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87385 | 0.99946 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87385 | 0.99946 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88221 | 0.99944 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87083 | 0.99944 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85230 | 0.99937 |
| 1 | credit-card-fraud | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86205 | 0.99939 |
| 2 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 3 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86961 | 0.99946 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85330 | 0.99940 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85330 | 0.99940 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89188 | 0.99953 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79888 | 0.99925 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86961 | 0.99946 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86275 | 0.99940 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89188 | 0.99953 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85330 | 0.99940 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87487 | 0.99947 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87890 | 0.99947 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89188 | 0.99953 |
| 5 | credit-card-fraud | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78804 | 0.99879 |
| 6 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 7 | credit-card-fraud | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.74037 | 0.99853 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82461 | 0.99928 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85398 | 0.99926 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85398 | 0.99926 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85398 | 0.99926 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62763 | 0.99888 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82125 | 0.99930 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82461 | 0.99928 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85398 | 0.99926 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82156 | 0.99928 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83867 | 0.99932 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85398 | 0.99926 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82461 | 0.99928 |
| 9 | credit-card-fraud | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64092 | 0.99689 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.01010 | +0.00007 |
| 1 | best_party | 2 | paired | -0.00174 | +0.00005 |
| 1 | cost_aware | 2 | paired | -0.00174 | +0.00005 |
| 1 | diversity_selection | 2 | paired | -0.01010 | +0.00007 |
| 1 | dynamic_selection | 2 | paired | -0.24630 | -0.00049 |
| 1 | equal_weights | 2 | paired | -0.05376 | -0.00005 |
| 1 | exhaustive_selection | 2 | paired | -0.01010 | +0.00007 |
| 1 | forward_selection | 2 | paired | -0.01010 | +0.00007 |
| 1 | learned_weights | 2 | paired | -0.00174 | +0.00005 |
| 1 | stacking | 2 | paired | -0.01313 | +0.00005 |
| 1 | threshold | 2 | paired | -0.03165 | -0.00002 |
| 1 | top_k | 2 | paired | -0.02190 | +0.00000 |
| 4 | backward_elimination | 3 | paired | -0.03504 | -0.00012 |
| 4 | best_party | 3 | paired | -0.05136 | -0.00018 |
| 4 | cost_aware | 3 | paired | -0.05136 | -0.00018 |
| 4 | diversity_selection | 3 | paired | -0.01278 | -0.00005 |
| 4 | dynamic_selection | 3 | paired | -0.10578 | -0.00033 |
| 4 | equal_weights | 3 | paired | -0.03504 | -0.00012 |
| 4 | exhaustive_selection | 3 | paired | -0.04190 | -0.00018 |
| 4 | forward_selection | 3 | paired | -0.01278 | -0.00005 |
| 4 | learned_weights | 3 | paired | -0.05136 | -0.00018 |
| 4 | stacking | 3 | paired | -0.02979 | -0.00011 |
| 4 | threshold | 3 | paired | -0.02576 | -0.00011 |
| 4 | top_k | 3 | paired | -0.01278 | -0.00005 |
| 5 | – | 2 | paired | -0.09591 | -0.00060 |
| 7 | – | 6 | paired | -0.16666 | -0.00102 |
| 8 | backward_elimination | 6 | paired | -0.08242 | -0.00026 |
| 8 | best_party | 6 | paired | -0.05305 | -0.00028 |
| 8 | cost_aware | 6 | paired | -0.05305 | -0.00028 |
| 8 | diversity_selection | 6 | paired | -0.05305 | -0.00028 |
| 8 | dynamic_selection | 6 | paired | -0.27940 | -0.00067 |
| 8 | equal_weights | 6 | paired | -0.08578 | -0.00025 |
| 8 | exhaustive_selection | 6 | paired | -0.08242 | -0.00026 |
| 8 | forward_selection | 6 | paired | -0.05305 | -0.00028 |
| 8 | learned_weights | 6 | paired | -0.08547 | -0.00026 |
| 8 | stacking | 6 | paired | -0.06836 | -0.00023 |
| 8 | threshold | 6 | paired | -0.05305 | -0.00028 |
| 8 | top_k | 6 | paired | -0.08242 | -0.00026 |
| 9 | – | 3 | paired | -0.26373 | -0.00269 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.21049 | -0.00050 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03538 | -0.00013 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03903 | -0.00011 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03682 | -0.00013 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03538 | -0.00013 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04252 | -0.00011 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05819 | -0.00014 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.17543 | -0.00143 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02531 | -0.00009 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04619 | -0.00013 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04481 | -0.00012 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02531 | -0.00009 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03709 | -0.00009 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 427.1462 | – | backward_elimination 0.3022, best_party 0.0775, cost_aware 0.0790, diversity_selection 0.3198, dynamic_selection 0.4487, equal_weights 0.4265, exhaustive_selection 0.2940, forward_selection 0.2538, learned_weights 0.3878, stacking 0.4332, threshold 0.1595, top_k 0.2729 | 9478144 | – |
| 2 | – | – | 12.1560 | 0.2374 | – | – | – |
| 3 | – | – | 16.6171 | 0.3043 | – | – | – |
| 4 | – | – | 298.7007 | – | backward_elimination 0.3927, best_party 0.0933, cost_aware 0.1082, diversity_selection 0.3016, dynamic_selection 0.4871, equal_weights 0.4748, exhaustive_selection 0.1882, forward_selection 0.2357, learned_weights 0.3756, stacking 0.4946, threshold 0.4028, top_k 0.2346 | 9580544 | – |
| 5 | – | – | 0.0365 | 0.2048 | – | 8146944 | – |
| 6 | – | – | 40.3792 | 0.2025 | – | – | – |
| 7 | – | – | 0.0514 | 0.2694 | – | 6561792 | – |
| 8 | – | – | 1038.1849 | – | backward_elimination 0.2592, best_party 0.0920, cost_aware 0.0911, diversity_selection 0.0822, dynamic_selection 0.4980, equal_weights 0.4436, exhaustive_selection 0.2577, forward_selection 0.0911, learned_weights 0.3906, stacking 0.4653, threshold 0.1093, top_k 0.2429 | 9625600 | – |
| 9 | – | – | 0.0368 | 0.2608 | – | 6537216 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
