# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38484 | 0.55914 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38131 | 0.55786 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38131 | 0.55786 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38131 | 0.55786 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38143 | 0.58072 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34315 | 0.57362 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38143 | 0.58072 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38131 | 0.55786 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38131 | 0.55786 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37737 | 0.57555 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38602 | 0.57648 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38143 | 0.58072 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38131 | 0.55786 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23361 | 0.53944 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37149 | 0.55841 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37149 | 0.55841 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37149 | 0.55841 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37001 | 0.57737 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.32607 | 0.56814 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37001 | 0.57737 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37149 | 0.55841 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37149 | 0.55841 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36710 | 0.57746 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37278 | 0.57746 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37001 | 0.57737 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37149 | 0.55841 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37149 | 0.55841 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.15036 | +0.01660 |
| 4 | backward_elimination | 1 | paired | +0.14683 | +0.01532 |
| 4 | best_party | 1 | paired | +0.14683 | +0.01532 |
| 4 | cost_aware | 1 | paired | +0.14683 | +0.01532 |
| 4 | diversity_selection | 1 | paired | +0.14695 | +0.03818 |
| 4 | dynamic_selection | 1 | paired | +0.10867 | +0.03109 |
| 4 | equal_weights | 1 | paired | +0.14695 | +0.03818 |
| 4 | exhaustive_selection | 1 | paired | +0.14683 | +0.01532 |
| 4 | forward_selection | 1 | paired | +0.14683 | +0.01532 |
| 4 | learned_weights | 1 | paired | +0.14289 | +0.03301 |
| 4 | stacking | 1 | paired | +0.15154 | +0.03394 |
| 4 | threshold | 1 | paired | +0.14695 | +0.03818 |
| 4 | top_k | 1 | paired | +0.14683 | +0.01532 |
| 5 | – | 3 | paired | +0.00000 | +0.00000 |
| 6 | backward_elimination | 3 | paired | +0.00000 | +0.00000 |
| 6 | best_party | 3 | paired | +0.00000 | +0.00000 |
| 6 | cost_aware | 3 | paired | +0.00000 | +0.00000 |
| 6 | diversity_selection | 3 | paired | +0.00000 | +0.00000 |
| 6 | dynamic_selection | 3 | paired | +0.00000 | +0.00000 |
| 6 | equal_weights | 3 | paired | +0.00000 | +0.00000 |
| 6 | exhaustive_selection | 3 | paired | +0.00000 | +0.00000 |
| 6 | forward_selection | 3 | paired | +0.00000 | +0.00000 |
| 6 | learned_weights | 3 | paired | +0.00000 | +0.00000 |
| 6 | stacking | 3 | paired | +0.00000 | +0.00000 |
| 6 | threshold | 3 | paired | +0.00000 | +0.00000 |
| 6 | top_k | 3 | paired | +0.00000 | +0.00000 |
| 7 | backward_elimination | 8 | paired | -0.01529 | -0.02231 |
| 7 | best_party | 8 | paired | -0.01529 | -0.02231 |
| 7 | cost_aware | 8 | paired | -0.01529 | -0.02231 |
| 7 | diversity_selection | 8 | paired | -0.01676 | -0.00336 |
| 7 | dynamic_selection | 8 | paired | -0.06070 | -0.01259 |
| 7 | equal_weights | 8 | paired | -0.01676 | -0.00336 |
| 7 | exhaustive_selection | 8 | paired | -0.01529 | -0.02231 |
| 7 | forward_selection | 8 | paired | -0.01529 | -0.02231 |
| 7 | learned_weights | 8 | paired | -0.01968 | -0.00326 |
| 7 | stacking | 8 | paired | -0.01400 | -0.00326 |
| 7 | threshold | 8 | paired | -0.01676 | -0.00336 |
| 7 | top_k | 8 | paired | -0.01529 | -0.02231 |
| 9 | – | 8 | paired | -0.01529 | -0.02231 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.04385 | -0.00233 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.04107 | +0.00992 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.04385 | -0.00233 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.04585 | +0.01023 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.04340 | +0.01161 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01599 | +0.00617 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.04385 | -0.00233 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.04340 | +0.01161 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.04385 | -0.00233 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.04340 | +0.01161 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.04385 | -0.00233 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.04502 | -0.00190 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.04385 | -0.00233 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.2299 | 0.6968 | – | – | – |
| 2 | – | – | 0.0479 | 0.3503 | – | 13455360 | – |
| 3 | – | – | 6.7439 | 0.7930 | – | – | – |
| 4 | – | – | 297.8618 | – | backward_elimination 0.3513, best_party 0.2679, cost_aware 0.2291, diversity_selection 0.5320, dynamic_selection 0.5361, equal_weights 0.5672, exhaustive_selection 0.3194, forward_selection 0.2813, learned_weights 0.6989, stacking 0.7126, threshold 0.6070, top_k 0.2691 | 97361920 | – |
| 5 | – | – | 0.0319 | 0.3898 | – | 12976128 | – |
| 6 | – | – | 4.0307 | – | backward_elimination 0.3046, best_party 0.3634, cost_aware 0.3081, diversity_selection 0.3154, dynamic_selection 0.6073, equal_weights 0.5102, exhaustive_selection 0.4143, forward_selection 0.3440, learned_weights 0.5840, stacking 0.5496, threshold 0.6098, top_k 0.2709 | 99897344 | – |
| 7 | – | – | 323.4146 | – | backward_elimination 0.3833, best_party 0.2441, cost_aware 0.2751, diversity_selection 0.4592, dynamic_selection 0.4994, equal_weights 0.5542, exhaustive_selection 0.2380, forward_selection 0.2245, learned_weights 0.7039, stacking 0.5900, threshold 0.6245, top_k 0.2655 | 93093888 | – |
| 8 | – | – | 266.9264 | 0.4791 | – | – | – |
| 9 | – | – | 0.0291 | 0.2653 | – | 12976128 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
