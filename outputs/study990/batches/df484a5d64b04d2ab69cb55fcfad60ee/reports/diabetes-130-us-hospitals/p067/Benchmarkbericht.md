# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29565 | 0.56141 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.30437 | 0.56067 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.30437 | 0.56067 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.30437 | 0.56067 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.30437 | 0.56067 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.24453 | 0.54618 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.25703 | 0.55072 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.30437 | 0.56067 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.30437 | 0.56067 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.30138 | 0.56165 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38447 | 0.58643 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.30437 | 0.56067 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.30437 | 0.56067 |
| 3 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31304 | 0.57001 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31844 | 0.57046 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31844 | 0.57046 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31844 | 0.57046 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31844 | 0.57046 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.26111 | 0.55195 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.27299 | 0.55540 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31844 | 0.57046 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31844 | 0.57046 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.30890 | 0.56917 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38255 | 0.58719 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31844 | 0.57046 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31844 | 0.57046 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.29089 | 0.55755 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.29089 | 0.55755 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.29089 | 0.55755 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.29089 | 0.55755 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.25473 | 0.54639 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.25909 | 0.54820 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.29089 | 0.55755 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.29089 | 0.55755 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.27118 | 0.55192 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38120 | 0.58514 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.25909 | 0.54820 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.29089 | 0.55755 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.25219 | 0.54559 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.27575 | 0.55279 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30626 | 0.56435 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.27165 | 0.54884 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00872 | -0.00074 |
| 2 | best_party | 1 | paired | +0.00872 | -0.00074 |
| 2 | cost_aware | 1 | paired | +0.00872 | -0.00074 |
| 2 | diversity_selection | 1 | paired | +0.00872 | -0.00074 |
| 2 | dynamic_selection | 1 | paired | -0.05112 | -0.01522 |
| 2 | equal_weights | 1 | paired | -0.03862 | -0.01069 |
| 2 | exhaustive_selection | 1 | paired | +0.00872 | -0.00074 |
| 2 | forward_selection | 1 | paired | +0.00872 | -0.00074 |
| 2 | learned_weights | 1 | paired | +0.00573 | +0.00025 |
| 2 | stacking | 1 | paired | +0.08882 | +0.02503 |
| 2 | threshold | 1 | paired | +0.00872 | -0.00074 |
| 2 | top_k | 1 | paired | +0.00872 | -0.00074 |
| 4 | backward_elimination | 3 | paired | +0.00540 | +0.00044 |
| 4 | best_party | 3 | paired | +0.00540 | +0.00044 |
| 4 | cost_aware | 3 | paired | +0.00540 | +0.00044 |
| 4 | diversity_selection | 3 | paired | +0.00540 | +0.00044 |
| 4 | dynamic_selection | 3 | paired | -0.05193 | -0.01806 |
| 4 | equal_weights | 3 | paired | -0.04005 | -0.01461 |
| 4 | exhaustive_selection | 3 | paired | +0.00540 | +0.00044 |
| 4 | forward_selection | 3 | paired | +0.00540 | +0.00044 |
| 4 | learned_weights | 3 | paired | -0.00414 | -0.00084 |
| 4 | stacking | 3 | paired | +0.06951 | +0.01718 |
| 4 | threshold | 3 | paired | +0.00540 | +0.00044 |
| 4 | top_k | 3 | paired | +0.00540 | +0.00044 |
| 5 | backward_elimination | 8 | paired | -0.01537 | -0.00680 |
| 5 | best_party | 8 | paired | -0.01537 | -0.00680 |
| 5 | cost_aware | 8 | paired | -0.01537 | -0.00680 |
| 5 | diversity_selection | 8 | paired | -0.01537 | -0.00680 |
| 5 | dynamic_selection | 8 | paired | -0.05153 | -0.01796 |
| 5 | equal_weights | 8 | paired | -0.04717 | -0.01615 |
| 5 | exhaustive_selection | 8 | paired | -0.01537 | -0.00680 |
| 5 | forward_selection | 8 | paired | -0.01537 | -0.00680 |
| 5 | learned_weights | 8 | paired | -0.03508 | -0.01243 |
| 5 | stacking | 8 | paired | +0.07494 | +0.02080 |
| 5 | threshold | 8 | paired | -0.04717 | -0.01615 |
| 5 | top_k | 8 | paired | -0.01537 | -0.00680 |
| 6 | – | 1 | paired | -0.04346 | -0.01581 |
| 7 | – | 3 | paired | -0.03729 | -0.01723 |
| 9 | – | 8 | paired | -0.03461 | -0.01551 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01117 | -0.00434 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.07776 | +0.02100 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00042 | -0.00237 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01102 | -0.00548 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00042 | -0.00237 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00042 | -0.00237 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00042 | -0.00237 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05153 | -0.01708 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00042 | -0.00237 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00042 | -0.00237 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04195 | -0.01382 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03845 | -0.01618 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00042 | -0.00237 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.0447 | 0.7792 | – | – | – |
| 2 | – | – | 14.5605 | – | backward_elimination 0.6555, best_party 0.6036, cost_aware 0.6073, diversity_selection 0.6612, dynamic_selection 1.2285, equal_weights 1.3428, exhaustive_selection 0.6464, forward_selection 0.5853, learned_weights 1.2356, stacking 1.2987, threshold 0.6107, top_k 0.5223 | 94887936 | – |
| 3 | – | – | 15.3959 | 0.8515 | – | – | – |
| 4 | – | – | 15.9475 | – | backward_elimination 0.6361, best_party 0.5835, cost_aware 0.5519, diversity_selection 0.5876, dynamic_selection 1.1466, equal_weights 1.1459, exhaustive_selection 0.5589, forward_selection 0.5801, learned_weights 1.0724, stacking 1.0500, threshold 0.6276, top_k 0.5915 | 90116096 | – |
| 5 | – | – | 18.8769 | – | backward_elimination 0.5561, best_party 0.5280, cost_aware 0.5431, diversity_selection 0.5260, dynamic_selection 0.9859, equal_weights 1.0791, exhaustive_selection 0.4934, forward_selection 0.4519, learned_weights 0.9025, stacking 0.8897, threshold 1.0762, top_k 0.4762 | 102141952 | – |
| 6 | – | – | 0.1049 | 0.6562 | – | 27062272 | – |
| 7 | – | – | 0.1104 | 0.6591 | – | 28299264 | – |
| 8 | – | – | 15.2469 | 0.9591 | – | – | – |
| 9 | – | – | 0.1302 | 0.7003 | – | 25505792 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
