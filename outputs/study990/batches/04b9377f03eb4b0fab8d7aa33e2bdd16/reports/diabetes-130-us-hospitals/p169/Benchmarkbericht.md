# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23361 | 0.53944 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29495 | 0.53352 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29495 | 0.53352 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29495 | 0.53352 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29495 | 0.53352 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23361 | 0.53944 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23717 | 0.53988 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29495 | 0.53352 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29495 | 0.53352 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.24058 | 0.53964 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.24260 | 0.53944 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29495 | 0.53352 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29495 | 0.53352 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38203 | 0.56128 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38203 | 0.56128 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38203 | 0.56128 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38203 | 0.56128 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23730 | 0.54380 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.30781 | 0.56246 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38203 | 0.56128 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38203 | 0.56128 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36191 | 0.56749 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.35992 | 0.56695 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38203 | 0.56128 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38203 | 0.56128 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37609 | 0.57027 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37609 | 0.57027 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37609 | 0.57027 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37609 | 0.57027 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.30666 | 0.56431 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33542 | 0.57279 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37609 | 0.57027 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37609 | 0.57027 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37052 | 0.57830 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37808 | 0.57727 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37609 | 0.57027 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37609 | 0.57027 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.37609 | 0.57027 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38203 | 0.56128 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | +0.00000 | +0.00000 |
| 4 | backward_elimination | 2 | paired | +0.06134 | -0.00592 |
| 4 | best_party | 2 | paired | +0.06134 | -0.00592 |
| 4 | cost_aware | 2 | paired | +0.06134 | -0.00592 |
| 4 | diversity_selection | 2 | paired | +0.06134 | -0.00592 |
| 4 | dynamic_selection | 2 | paired | +0.00000 | +0.00000 |
| 4 | equal_weights | 2 | paired | +0.00356 | +0.00044 |
| 4 | exhaustive_selection | 2 | paired | +0.06134 | -0.00592 |
| 4 | forward_selection | 2 | paired | +0.06134 | -0.00592 |
| 4 | learned_weights | 2 | paired | +0.00697 | +0.00020 |
| 4 | stacking | 2 | paired | +0.00899 | +0.00000 |
| 4 | threshold | 2 | paired | +0.06134 | -0.00592 |
| 4 | top_k | 2 | paired | +0.06134 | -0.00592 |
| 5 | backward_elimination | 9 | paired | -0.00475 | -0.01945 |
| 5 | best_party | 9 | paired | -0.00475 | -0.01945 |
| 5 | cost_aware | 9 | paired | -0.00475 | -0.01945 |
| 5 | diversity_selection | 9 | paired | -0.00475 | -0.01945 |
| 5 | dynamic_selection | 9 | paired | -0.14948 | -0.03692 |
| 5 | equal_weights | 9 | paired | -0.07896 | -0.01826 |
| 5 | exhaustive_selection | 9 | paired | -0.00475 | -0.01945 |
| 5 | forward_selection | 9 | paired | -0.00475 | -0.01945 |
| 5 | learned_weights | 9 | paired | -0.02487 | -0.01323 |
| 5 | stacking | 9 | paired | -0.02686 | -0.01377 |
| 5 | threshold | 9 | paired | -0.00475 | -0.01945 |
| 5 | top_k | 9 | paired | -0.00475 | -0.01945 |
| 6 | backward_elimination | 1 | paired | +0.14161 | +0.02774 |
| 6 | best_party | 1 | paired | +0.14161 | +0.02774 |
| 6 | cost_aware | 1 | paired | +0.14161 | +0.02774 |
| 6 | diversity_selection | 1 | paired | +0.14161 | +0.02774 |
| 6 | dynamic_selection | 1 | paired | +0.07219 | +0.02177 |
| 6 | equal_weights | 1 | paired | +0.10094 | +0.03025 |
| 6 | exhaustive_selection | 1 | paired | +0.14161 | +0.02774 |
| 6 | forward_selection | 1 | paired | +0.14161 | +0.02774 |
| 6 | learned_weights | 1 | paired | +0.13604 | +0.03577 |
| 6 | stacking | 1 | paired | +0.14360 | +0.03473 |
| 6 | threshold | 1 | paired | +0.14161 | +0.02774 |
| 6 | top_k | 1 | paired | +0.14161 | +0.02774 |
| 7 | – | 1 | paired | +0.14161 | +0.02774 |
| 8 | – | 9 | paired | -0.00475 | -0.01945 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.04191 | +0.00699 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.06607 | +0.00079 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00851 | +0.00414 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02576 | -0.00505 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.04562 | +0.00276 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03938 | +0.00758 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.06607 | +0.00079 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.06607 | +0.00079 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.06607 | +0.00079 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.06607 | +0.00079 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.06607 | +0.00079 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.06607 | +0.00079 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.06607 | +0.00079 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.6157 | 0.5804 | – | – | – |
| 2 | – | – | 6.7243 | 0.5762 | – | – | – |
| 3 | – | – | 0.0364 | 0.4101 | – | 25866240 | – |
| 4 | – | – | 127.5493 | – | backward_elimination 0.3440, best_party 0.3085, cost_aware 0.3712, diversity_selection 0.3480, dynamic_selection 1.0080, equal_weights 1.0304, exhaustive_selection 0.3365, forward_selection 0.3358, learned_weights 1.1479, stacking 1.0267, threshold 0.3131, top_k 0.3577 | 100941824 | – |
| 5 | – | – | 128.2298 | – | backward_elimination 0.3271, best_party 0.3454, cost_aware 0.3835, diversity_selection 0.3209, dynamic_selection 1.1110, equal_weights 1.1018, exhaustive_selection 0.3158, forward_selection 0.4008, learned_weights 1.0538, stacking 1.0194, threshold 0.3525, top_k 0.2819 | 92409856 | – |
| 6 | – | – | 418.3273 | – | backward_elimination 0.3862, best_party 0.3370, cost_aware 0.3996, diversity_selection 0.4209, dynamic_selection 1.1520, equal_weights 1.1359, exhaustive_selection 0.3554, forward_selection 0.3858, learned_weights 1.1738, stacking 1.0215, threshold 0.3064, top_k 0.3988 | 93118464 | – |
| 7 | – | – | 0.0660 | 0.4486 | – | 27312128 | – |
| 8 | – | – | 0.0567 | 0.5014 | – | 24436736 | – |
| 9 | – | – | 263.4867 | 0.6314 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
