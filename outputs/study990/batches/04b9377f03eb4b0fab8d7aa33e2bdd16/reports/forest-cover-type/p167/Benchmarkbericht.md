# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39071 | 0.71682 |
| 1 | forest-cover-type | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37631 | 0.68133 |
| 1 | forest-cover-type | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37631 | 0.68133 |
| 1 | forest-cover-type | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39071 | 0.71682 |
| 1 | forest-cover-type | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.38563 | 0.71213 |
| 1 | forest-cover-type | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35985 | 0.70974 |
| 1 | forest-cover-type | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39071 | 0.71682 |
| 1 | forest-cover-type | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39071 | 0.71682 |
| 1 | forest-cover-type | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37769 | 0.70333 |
| 1 | forest-cover-type | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.43948 | 0.72538 |
| 1 | forest-cover-type | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39071 | 0.71682 |
| 1 | forest-cover-type | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39071 | 0.71682 |
| 2 | forest-cover-type | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35952 | 0.63946 |
| 3 | forest-cover-type | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35882 | 0.65568 |
| 4 | forest-cover-type | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.38090 | 0.70682 |
| 4 | forest-cover-type | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35952 | 0.63946 |
| 4 | forest-cover-type | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.38090 | 0.70682 |
| 4 | forest-cover-type | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.38090 | 0.70682 |
| 4 | forest-cover-type | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36634 | 0.71176 |
| 4 | forest-cover-type | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33870 | 0.70986 |
| 4 | forest-cover-type | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.38090 | 0.70682 |
| 4 | forest-cover-type | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.38090 | 0.70682 |
| 4 | forest-cover-type | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35602 | 0.70097 |
| 4 | forest-cover-type | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.45002 | 0.73471 |
| 4 | forest-cover-type | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.38090 | 0.70682 |
| 4 | forest-cover-type | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.38090 | 0.70682 |
| 5 | forest-cover-type | neural_network | 123 | central | identity / 1 | 0.34535 | 0.74567 |
| 6 | forest-cover-type | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34948 | 0.63391 |
| 7 | forest-cover-type | neural_network | 42 | central | identity / 1 | 0.46518 | 0.80623 |
| 8 | forest-cover-type | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36096 | 0.69041 |
| 8 | forest-cover-type | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36096 | 0.69041 |
| 8 | forest-cover-type | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36096 | 0.69041 |
| 8 | forest-cover-type | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35676 | 0.70548 |
| 8 | forest-cover-type | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35573 | 0.70459 |
| 8 | forest-cover-type | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33212 | 0.70231 |
| 8 | forest-cover-type | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36096 | 0.69041 |
| 8 | forest-cover-type | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36096 | 0.69041 |
| 8 | forest-cover-type | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36135 | 0.69966 |
| 8 | forest-cover-type | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47261 | 0.72736 |
| 8 | forest-cover-type | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.35676 | 0.70548 |
| 8 | forest-cover-type | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36096 | 0.69041 |
| 9 | forest-cover-type | neural_network | 456 | central | identity / 1 | 0.09365 | 0.48760 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.29706 | +0.22922 |
| 1 | best_party | 9 | paired | +0.28266 | +0.19373 |
| 1 | cost_aware | 9 | paired | +0.28266 | +0.19373 |
| 1 | diversity_selection | 9 | paired | +0.29706 | +0.22922 |
| 1 | dynamic_selection | 9 | paired | +0.29198 | +0.22453 |
| 1 | equal_weights | 9 | paired | +0.26620 | +0.22214 |
| 1 | exhaustive_selection | 9 | paired | +0.29706 | +0.22922 |
| 1 | forward_selection | 9 | paired | +0.29706 | +0.22922 |
| 1 | learned_weights | 9 | paired | +0.28404 | +0.21573 |
| 1 | stacking | 9 | paired | +0.34583 | +0.23777 |
| 1 | threshold | 9 | paired | +0.29706 | +0.22922 |
| 1 | top_k | 9 | paired | +0.29706 | +0.22922 |
| 2 | – | 7 | paired | -0.10566 | -0.16677 |
| 3 | – | 9 | paired | +0.26516 | +0.16808 |
| 4 | backward_elimination | 7 | paired | -0.08428 | -0.09940 |
| 4 | best_party | 7 | paired | -0.10566 | -0.16677 |
| 4 | cost_aware | 7 | paired | -0.08428 | -0.09940 |
| 4 | diversity_selection | 7 | paired | -0.08428 | -0.09940 |
| 4 | dynamic_selection | 7 | paired | -0.09884 | -0.09446 |
| 4 | equal_weights | 7 | paired | -0.12648 | -0.09637 |
| 4 | exhaustive_selection | 7 | paired | -0.08428 | -0.09940 |
| 4 | forward_selection | 7 | paired | -0.08428 | -0.09940 |
| 4 | learned_weights | 7 | paired | -0.10916 | -0.10526 |
| 4 | stacking | 7 | paired | -0.01516 | -0.07152 |
| 4 | threshold | 7 | paired | -0.08428 | -0.09940 |
| 4 | top_k | 7 | paired | -0.08428 | -0.09940 |
| 6 | – | 5 | paired | +0.00413 | -0.11176 |
| 8 | backward_elimination | 5 | paired | +0.01561 | -0.05526 |
| 8 | best_party | 5 | paired | +0.01561 | -0.05526 |
| 8 | cost_aware | 5 | paired | +0.01561 | -0.05526 |
| 8 | diversity_selection | 5 | paired | +0.01140 | -0.04019 |
| 8 | dynamic_selection | 5 | paired | +0.01037 | -0.04108 |
| 8 | equal_weights | 5 | paired | -0.01324 | -0.04336 |
| 8 | exhaustive_selection | 5 | paired | +0.01561 | -0.05526 |
| 8 | forward_selection | 5 | paired | +0.01561 | -0.05526 |
| 8 | learned_weights | 5 | paired | +0.01600 | -0.04601 |
| 8 | stacking | 5 | paired | +0.12726 | -0.01831 |
| 8 | threshold | 5 | paired | +0.01140 | -0.04019 |
| 8 | top_k | 5 | paired | +0.01561 | -0.05526 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.07613 | +0.02485 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.05454 | -0.03682 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.07613 | +0.02485 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.07473 | +0.02988 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.07473 | +0.02988 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.04216 | +0.02747 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.07613 | +0.02485 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.07133 | +0.01302 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06363 | +0.02149 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06784 | +0.02966 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.07613 | +0.02485 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06420 | -0.00943 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.15264 | +0.04931 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1532.5192 | – | backward_elimination 0.6241, best_party 0.3182, cost_aware 0.3554, diversity_selection 0.6035, dynamic_selection 1.0227, equal_weights 0.7717, exhaustive_selection 0.5375, forward_selection 0.5448, learned_weights 1.0812, stacking 0.9366, threshold 0.5262, top_k 0.6447 | 19443712 | – |
| 2 | – | – | 0.1726 | 0.7965 | – | 16363520 | – |
| 3 | – | – | 0.1471 | 0.6423 | – | 12746752 | – |
| 4 | – | – | 1591.8841 | – | backward_elimination 0.7388, best_party 0.3399, cost_aware 0.5172, diversity_selection 0.6399, dynamic_selection 0.9159, equal_weights 0.9373, exhaustive_selection 0.5881, forward_selection 0.6183, learned_weights 0.8747, stacking 1.0520, threshold 0.8008, top_k 0.6143 | 20488192 | – |
| 5 | – | – | 546.2349 | 0.7090 | – | – | – |
| 6 | – | – | 0.1413 | 0.9080 | – | 12546048 | – |
| 7 | – | – | 566.7017 | 0.7205 | – | – | – |
| 8 | – | – | 1571.2771 | – | backward_elimination 0.3285, best_party 0.3517, cost_aware 0.3502, diversity_selection 0.7878, dynamic_selection 0.9134, equal_weights 0.9448, exhaustive_selection 0.3159, forward_selection 0.4538, learned_weights 0.9253, stacking 1.0384, threshold 0.9111, top_k 0.3597 | 19156992 | – |
| 9 | – | – | 21.6355 | 1.0619 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
