# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.32067 | 0.56855 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.32067 | 0.56855 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.32067 | 0.56855 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.32067 | 0.56855 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24497 | 0.54633 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24958 | 0.54796 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.32067 | 0.56855 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.32067 | 0.56855 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27452 | 0.55628 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38342 | 0.58697 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.32067 | 0.56855 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.32067 | 0.56855 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29832 | 0.55848 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29832 | 0.55848 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29832 | 0.55848 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29832 | 0.55848 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.23740 | 0.54066 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24088 | 0.54179 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29832 | 0.55848 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29832 | 0.55848 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28293 | 0.55559 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38481 | 0.58642 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29832 | 0.55848 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29832 | 0.55848 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.31888 | 0.56769 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29832 | 0.55848 |
| 7 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.32067 | 0.56855 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.31888 | 0.56769 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.31888 | 0.56769 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.31888 | 0.56769 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.31888 | 0.56769 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24157 | 0.54548 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24455 | 0.54607 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.31888 | 0.56769 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.31888 | 0.56769 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30997 | 0.56740 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38471 | 0.58803 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.31888 | 0.56769 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.31888 | 0.56769 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.02436 | +0.00670 |
| 2 | best_party | 1 | paired | +0.02436 | +0.00670 |
| 2 | cost_aware | 1 | paired | +0.02436 | +0.00670 |
| 2 | diversity_selection | 1 | paired | +0.02436 | +0.00670 |
| 2 | dynamic_selection | 1 | paired | -0.05134 | -0.01552 |
| 2 | equal_weights | 1 | paired | -0.04672 | -0.01389 |
| 2 | exhaustive_selection | 1 | paired | +0.02436 | +0.00670 |
| 2 | forward_selection | 1 | paired | +0.02436 | +0.00670 |
| 2 | learned_weights | 1 | paired | -0.02179 | -0.00557 |
| 2 | stacking | 1 | paired | +0.08712 | +0.02512 |
| 2 | threshold | 1 | paired | +0.02436 | +0.00670 |
| 2 | top_k | 1 | paired | +0.02436 | +0.00670 |
| 3 | backward_elimination | 8 | paired | -0.00808 | -0.00607 |
| 3 | best_party | 8 | paired | -0.00808 | -0.00607 |
| 3 | cost_aware | 8 | paired | -0.00808 | -0.00607 |
| 3 | diversity_selection | 8 | paired | -0.00808 | -0.00607 |
| 3 | dynamic_selection | 8 | paired | -0.06900 | -0.02388 |
| 3 | equal_weights | 8 | paired | -0.06552 | -0.02275 |
| 3 | exhaustive_selection | 8 | paired | -0.00808 | -0.00607 |
| 3 | forward_selection | 8 | paired | -0.00808 | -0.00607 |
| 3 | learned_weights | 8 | paired | -0.02347 | -0.00895 |
| 3 | stacking | 8 | paired | +0.07841 | +0.02187 |
| 3 | threshold | 8 | paired | -0.00808 | -0.00607 |
| 3 | top_k | 8 | paired | -0.00808 | -0.00607 |
| 4 | – | 5 | paired | +0.00644 | -0.00227 |
| 6 | – | 8 | paired | -0.00808 | -0.00607 |
| 7 | – | 1 | paired | +0.02436 | +0.00670 |
| 9 | backward_elimination | 5 | paired | +0.00644 | -0.00227 |
| 9 | best_party | 5 | paired | +0.00644 | -0.00227 |
| 9 | cost_aware | 5 | paired | +0.00644 | -0.00227 |
| 9 | diversity_selection | 5 | paired | +0.00644 | -0.00227 |
| 9 | dynamic_selection | 5 | paired | -0.07087 | -0.02448 |
| 9 | equal_weights | 5 | paired | -0.06789 | -0.02389 |
| 9 | exhaustive_selection | 5 | paired | +0.00644 | -0.00227 |
| 9 | forward_selection | 5 | paired | +0.00644 | -0.00227 |
| 9 | learned_weights | 5 | paired | -0.00247 | -0.00257 |
| 9 | stacking | 5 | paired | +0.07227 | +0.01806 |
| 9 | threshold | 5 | paired | +0.00644 | -0.00227 |
| 9 | top_k | 5 | paired | +0.00644 | -0.00227 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00757 | -0.00055 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06004 | -0.02018 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00757 | -0.00055 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07926 | +0.02169 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00757 | -0.00055 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00757 | -0.00055 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06374 | -0.02129 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01591 | -0.00570 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00757 | -0.00055 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00757 | -0.00055 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00757 | -0.00055 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00757 | -0.00055 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00757 | -0.00055 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.5300 | 0.4707 | – | – | – |
| 2 | – | – | 11.3515 | – | backward_elimination 0.2966, best_party 0.2789, cost_aware 0.2751, diversity_selection 0.2697, dynamic_selection 0.8799, equal_weights 0.8839, exhaustive_selection 0.2946, forward_selection 0.2963, learned_weights 0.8868, stacking 0.8932, threshold 0.2937, top_k 0.2991 | – | – |
| 3 | – | – | 11.2386 | – | backward_elimination 0.3047, best_party 0.3052, cost_aware 0.3015, diversity_selection 0.3049, dynamic_selection 0.9218, equal_weights 0.8964, exhaustive_selection 0.3077, forward_selection 0.3065, learned_weights 0.9147, stacking 0.9297, threshold 0.3024, top_k 0.3067 | – | – |
| 4 | – | – | 0.0492 | 0.3513 | – | – | – |
| 5 | – | – | 9.7603 | 0.4327 | – | – | – |
| 6 | – | – | 0.0471 | 0.3193 | – | – | – |
| 7 | – | – | 0.0433 | 0.3119 | – | – | – |
| 8 | – | – | 7.8361 | 0.3936 | – | – | – |
| 9 | – | – | 11.5590 | – | backward_elimination 0.3322, best_party 0.3372, cost_aware 0.3367, diversity_selection 0.3312, dynamic_selection 0.9176, equal_weights 0.8865, exhaustive_selection 0.3253, forward_selection 0.3156, learned_weights 0.8873, stacking 0.9078, threshold 0.3185, top_k 0.3268 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
