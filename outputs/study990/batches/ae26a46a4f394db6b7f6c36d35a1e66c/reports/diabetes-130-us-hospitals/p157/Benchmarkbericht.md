# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23448 | 0.54254 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23361 | 0.53944 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38515 | 0.57873 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38515 | 0.57873 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38515 | 0.57873 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38515 | 0.57873 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23521 | 0.53968 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33590 | 0.57115 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38515 | 0.57873 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38515 | 0.57873 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36193 | 0.57805 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36622 | 0.57952 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38515 | 0.57873 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38515 | 0.57873 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33316 | 0.55960 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23448 | 0.54254 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23448 | 0.54254 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23448 | 0.54254 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23448 | 0.54254 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23448 | 0.54254 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23448 | 0.54254 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23448 | 0.54254 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23448 | 0.54254 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23448 | 0.54254 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23448 | 0.54254 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23448 | 0.54254 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23448 | 0.54254 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38195 | 0.57549 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38195 | 0.57549 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38195 | 0.57549 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38195 | 0.57549 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31925 | 0.56907 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35923 | 0.58122 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38195 | 0.57549 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38195 | 0.57549 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37107 | 0.58260 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38451 | 0.58378 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38195 | 0.57549 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38195 | 0.57549 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00000 | +0.00000 |
| 3 | – | 4 | paired | +0.00000 | +0.00000 |
| 5 | backward_elimination | 4 | paired | +0.15154 | +0.03929 |
| 5 | best_party | 4 | paired | +0.15154 | +0.03929 |
| 5 | cost_aware | 4 | paired | +0.15154 | +0.03929 |
| 5 | diversity_selection | 4 | paired | +0.15154 | +0.03929 |
| 5 | dynamic_selection | 4 | paired | +0.00160 | +0.00024 |
| 5 | equal_weights | 4 | paired | +0.10230 | +0.03171 |
| 5 | exhaustive_selection | 4 | paired | +0.15154 | +0.03929 |
| 5 | forward_selection | 4 | paired | +0.15154 | +0.03929 |
| 5 | learned_weights | 4 | paired | +0.12833 | +0.03861 |
| 5 | stacking | 4 | paired | +0.13261 | +0.04008 |
| 5 | threshold | 4 | paired | +0.15154 | +0.03929 |
| 5 | top_k | 4 | paired | +0.15154 | +0.03929 |
| 6 | – | 7 | paired | -0.05361 | -0.02112 |
| 8 | backward_elimination | 1 | paired | +0.00000 | +0.00000 |
| 8 | best_party | 1 | paired | +0.00000 | +0.00000 |
| 8 | cost_aware | 1 | paired | +0.00000 | +0.00000 |
| 8 | diversity_selection | 1 | paired | +0.00000 | +0.00000 |
| 8 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 8 | equal_weights | 1 | paired | +0.00000 | +0.00000 |
| 8 | exhaustive_selection | 1 | paired | +0.00000 | +0.00000 |
| 8 | forward_selection | 1 | paired | +0.00000 | +0.00000 |
| 8 | learned_weights | 1 | paired | +0.00000 | +0.00000 |
| 8 | stacking | 1 | paired | +0.00000 | +0.00000 |
| 8 | threshold | 1 | paired | +0.00000 | +0.00000 |
| 8 | top_k | 1 | paired | +0.00000 | +0.00000 |
| 9 | backward_elimination | 7 | paired | -0.00482 | -0.00523 |
| 9 | best_party | 7 | paired | -0.00482 | -0.00523 |
| 9 | cost_aware | 7 | paired | -0.00482 | -0.00523 |
| 9 | diversity_selection | 7 | paired | -0.00482 | -0.00523 |
| 9 | dynamic_selection | 7 | paired | -0.06753 | -0.01165 |
| 9 | equal_weights | 7 | paired | -0.02754 | +0.00049 |
| 9 | exhaustive_selection | 7 | paired | -0.00482 | -0.00523 |
| 9 | forward_selection | 7 | paired | -0.00482 | -0.00523 |
| 9 | learned_weights | 7 | paired | -0.01570 | +0.00188 |
| 9 | stacking | 7 | paired | -0.00227 | +0.00306 |
| 9 | threshold | 7 | paired | -0.00482 | -0.00523 |
| 9 | top_k | 7 | paired | -0.00482 | -0.00523 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.04891 | +0.01135 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.04891 | +0.01135 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.04891 | +0.01135 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01787 | -0.00704 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.02492 | +0.01073 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.04891 | +0.01135 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.04891 | +0.01135 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.04891 | +0.01135 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02198 | -0.00380 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.04891 | +0.01135 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.03754 | +0.01349 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.04891 | +0.01135 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.04345 | +0.01438 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.4210 | 0.5621 | – | – | – |
| 2 | – | – | 0.0559 | 0.6075 | – | 27467776 | – |
| 3 | – | – | 0.0555 | 0.5383 | – | 26238976 | – |
| 4 | – | – | 5.2682 | 0.5465 | – | – | – |
| 5 | – | – | 156.5911 | – | backward_elimination 0.4641, best_party 0.4212, cost_aware 0.6088, diversity_selection 0.3666, dynamic_selection 0.6762, equal_weights 0.8276, exhaustive_selection 0.4837, forward_selection 0.4737, learned_weights 1.1272, stacking 0.9386, threshold 0.3774, top_k 0.3924 | 101507072 | – |
| 6 | – | – | 0.0382 | 0.5161 | – | 26861568 | – |
| 7 | – | – | 267.0387 | 0.6660 | – | – | – |
| 8 | – | – | 6.4747 | – | backward_elimination 0.4834, best_party 0.4737, cost_aware 0.4063, diversity_selection 0.4365, dynamic_selection 0.8822, equal_weights 0.8801, exhaustive_selection 0.4646, forward_selection 0.4172, learned_weights 0.8412, stacking 0.8022, threshold 0.7530, top_k 0.3826 | 95232000 | – |
| 9 | – | – | 217.6740 | – | backward_elimination 0.4069, best_party 0.5018, cost_aware 0.5254, diversity_selection 0.4209, dynamic_selection 0.8644, equal_weights 0.9484, exhaustive_selection 0.5274, forward_selection 0.3473, learned_weights 0.7542, stacking 0.9869, threshold 0.4827, top_k 0.4737 | 96215040 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
