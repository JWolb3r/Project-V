# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35938 | 0.55417 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35938 | 0.55417 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35938 | 0.55417 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35938 | 0.55417 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23513 | 0.54346 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.26664 | 0.55219 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35938 | 0.55417 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35938 | 0.55417 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33214 | 0.56049 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33150 | 0.56014 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35938 | 0.55417 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35938 | 0.55417 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35938 | 0.55417 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34316 | 0.54165 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36331 | 0.57023 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36331 | 0.57023 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36331 | 0.57023 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35730 | 0.57525 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32008 | 0.56865 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35050 | 0.57702 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36331 | 0.57023 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36331 | 0.57023 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35595 | 0.58092 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37802 | 0.58338 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35050 | 0.57702 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36331 | 0.57023 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32839 | 0.55104 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32839 | 0.55104 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32839 | 0.55104 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32839 | 0.55104 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23382 | 0.53954 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23418 | 0.53959 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32839 | 0.55104 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32839 | 0.55104 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32812 | 0.55123 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33703 | 0.55069 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32839 | 0.55104 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.32839 | 0.55104 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23361 | 0.53944 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.02740 | -0.02655 |
| 2 | best_party | 8 | paired | -0.02740 | -0.02655 |
| 2 | cost_aware | 8 | paired | -0.02740 | -0.02655 |
| 2 | diversity_selection | 8 | paired | -0.02740 | -0.02655 |
| 2 | dynamic_selection | 8 | paired | -0.15165 | -0.03726 |
| 2 | equal_weights | 8 | paired | -0.12014 | -0.02853 |
| 2 | exhaustive_selection | 8 | paired | -0.02740 | -0.02655 |
| 2 | forward_selection | 8 | paired | -0.02740 | -0.02655 |
| 2 | learned_weights | 8 | paired | -0.05464 | -0.02024 |
| 2 | stacking | 8 | paired | -0.05527 | -0.02058 |
| 2 | threshold | 8 | paired | -0.02740 | -0.02655 |
| 2 | top_k | 8 | paired | -0.02740 | -0.02655 |
| 4 | – | 8 | paired | -0.02740 | -0.02655 |
| 5 | – | 1 | paired | +0.10868 | -0.00089 |
| 6 | backward_elimination | 1 | paired | +0.12883 | +0.02769 |
| 6 | best_party | 1 | paired | +0.12883 | +0.02769 |
| 6 | cost_aware | 1 | paired | +0.12883 | +0.02769 |
| 6 | diversity_selection | 1 | paired | +0.12283 | +0.03271 |
| 6 | dynamic_selection | 1 | paired | +0.08560 | +0.02611 |
| 6 | equal_weights | 1 | paired | +0.11602 | +0.03448 |
| 6 | exhaustive_selection | 1 | paired | +0.12883 | +0.02769 |
| 6 | forward_selection | 1 | paired | +0.12883 | +0.02769 |
| 6 | learned_weights | 1 | paired | +0.12148 | +0.03838 |
| 6 | stacking | 1 | paired | +0.14354 | +0.04084 |
| 6 | threshold | 1 | paired | +0.11602 | +0.03448 |
| 6 | top_k | 1 | paired | +0.12883 | +0.02769 |
| 7 | backward_elimination | 3 | paired | +0.09478 | +0.01160 |
| 7 | best_party | 3 | paired | +0.09478 | +0.01160 |
| 7 | cost_aware | 3 | paired | +0.09478 | +0.01160 |
| 7 | diversity_selection | 3 | paired | +0.09478 | +0.01160 |
| 7 | dynamic_selection | 3 | paired | +0.00021 | +0.00010 |
| 7 | equal_weights | 3 | paired | +0.00057 | +0.00015 |
| 7 | exhaustive_selection | 3 | paired | +0.09478 | +0.01160 |
| 7 | forward_selection | 3 | paired | +0.09478 | +0.01160 |
| 7 | learned_weights | 3 | paired | +0.09452 | +0.01179 |
| 7 | stacking | 3 | paired | +0.10342 | +0.01125 |
| 7 | threshold | 3 | paired | +0.09478 | +0.01160 |
| 7 | top_k | 3 | paired | +0.09478 | +0.01160 |
| 9 | – | 3 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06114 | +0.00651 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06541 | +0.00424 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06390 | +0.01050 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06541 | +0.00424 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.05378 | +0.00998 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02195 | -0.00369 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06541 | +0.00424 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02709 | -0.00915 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06541 | +0.00424 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00118 | +0.00203 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06340 | +0.00592 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06541 | +0.00424 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06541 | +0.00424 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.1766 | 0.6405 | – | – | – |
| 2 | – | – | 134.6844 | – | backward_elimination 0.3254, best_party 0.3830, cost_aware 0.3301, diversity_selection 0.3901, dynamic_selection 0.9906, equal_weights 1.1406, exhaustive_selection 0.3104, forward_selection 0.3225, learned_weights 0.9510, stacking 1.0341, threshold 0.3455, top_k 0.3657 | 91570176 | – |
| 3 | – | – | 6.0009 | 0.6078 | – | – | – |
| 4 | – | – | 0.0441 | 0.4177 | – | 25473024 | – |
| 5 | – | – | 0.0517 | 0.4682 | – | 25493504 | – |
| 6 | – | – | 389.2200 | – | backward_elimination 0.3109, best_party 0.3184, cost_aware 0.3136, diversity_selection 0.6559, dynamic_selection 0.9302, equal_weights 1.1562, exhaustive_selection 0.3415, forward_selection 0.3931, learned_weights 1.0289, stacking 1.0668, threshold 0.9988, top_k 0.3492 | 93728768 | – |
| 7 | – | – | 135.4069 | – | backward_elimination 0.3030, best_party 0.3276, cost_aware 0.3419, diversity_selection 0.3632, dynamic_selection 1.1586, equal_weights 1.1421, exhaustive_selection 0.3376, forward_selection 0.3398, learned_weights 1.0439, stacking 0.9732, threshold 0.3824, top_k 0.3334 | 99028992 | – |
| 8 | – | – | 262.5229 | 0.7013 | – | – | – |
| 9 | – | – | 0.0675 | 0.6074 | – | 26341376 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
