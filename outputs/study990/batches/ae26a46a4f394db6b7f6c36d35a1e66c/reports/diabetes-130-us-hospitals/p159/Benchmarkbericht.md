# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35457 | 0.57648 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35166 | 0.57085 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35457 | 0.57648 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35457 | 0.57648 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35166 | 0.57085 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31226 | 0.56690 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35166 | 0.57085 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35166 | 0.57085 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35166 | 0.57085 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35300 | 0.57820 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36412 | 0.57761 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35166 | 0.57085 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35166 | 0.57085 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36694 | 0.55123 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37072 | 0.57908 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37310 | 0.56904 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37310 | 0.56904 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37072 | 0.57908 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32834 | 0.56875 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37072 | 0.57908 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37072 | 0.57908 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37072 | 0.57908 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37066 | 0.58030 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38270 | 0.58255 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37072 | 0.57908 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37072 | 0.57908 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37401 | 0.56091 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37401 | 0.56091 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37401 | 0.56091 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37401 | 0.56091 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.23449 | 0.54254 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.34680 | 0.56737 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37401 | 0.56091 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37401 | 0.56091 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35993 | 0.56658 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36244 | 0.56609 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37401 | 0.56091 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37401 | 0.56091 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37401 | 0.56091 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 7 | paired | -0.03221 | -0.00424 |
| 4 | backward_elimination | 7 | paired | -0.03511 | -0.00987 |
| 4 | best_party | 7 | paired | -0.03221 | -0.00424 |
| 4 | cost_aware | 7 | paired | -0.03221 | -0.00424 |
| 4 | diversity_selection | 7 | paired | -0.03511 | -0.00987 |
| 4 | dynamic_selection | 7 | paired | -0.07451 | -0.01382 |
| 4 | equal_weights | 7 | paired | -0.03511 | -0.00987 |
| 4 | exhaustive_selection | 7 | paired | -0.03511 | -0.00987 |
| 4 | forward_selection | 7 | paired | -0.03511 | -0.00987 |
| 4 | learned_weights | 7 | paired | -0.03378 | -0.00252 |
| 4 | stacking | 7 | paired | -0.02265 | -0.00311 |
| 4 | threshold | 7 | paired | -0.03511 | -0.00987 |
| 4 | top_k | 7 | paired | -0.03511 | -0.00987 |
| 5 | – | 2 | paired | +0.13333 | +0.01179 |
| 6 | backward_elimination | 2 | paired | +0.13711 | +0.03964 |
| 6 | best_party | 2 | paired | +0.13949 | +0.02960 |
| 6 | cost_aware | 2 | paired | +0.13949 | +0.02960 |
| 6 | diversity_selection | 2 | paired | +0.13711 | +0.03964 |
| 6 | dynamic_selection | 2 | paired | +0.09473 | +0.02931 |
| 6 | equal_weights | 2 | paired | +0.13711 | +0.03964 |
| 6 | exhaustive_selection | 2 | paired | +0.13711 | +0.03964 |
| 6 | forward_selection | 2 | paired | +0.13711 | +0.03964 |
| 6 | learned_weights | 2 | paired | +0.13705 | +0.04086 |
| 6 | stacking | 2 | paired | +0.14909 | +0.04311 |
| 6 | threshold | 2 | paired | +0.13711 | +0.03964 |
| 6 | top_k | 2 | paired | +0.13711 | +0.03964 |
| 8 | backward_elimination | 1 | paired | +0.13953 | +0.01838 |
| 8 | best_party | 1 | paired | +0.13953 | +0.01838 |
| 8 | cost_aware | 1 | paired | +0.13953 | +0.01838 |
| 8 | diversity_selection | 1 | paired | +0.13953 | +0.01838 |
| 8 | dynamic_selection | 1 | paired | +0.00001 | +0.00000 |
| 8 | equal_weights | 1 | paired | +0.11232 | +0.02483 |
| 8 | exhaustive_selection | 1 | paired | +0.13953 | +0.01838 |
| 8 | forward_selection | 1 | paired | +0.13953 | +0.01838 |
| 8 | learned_weights | 1 | paired | +0.12545 | +0.02404 |
| 8 | stacking | 1 | paired | +0.12796 | +0.02355 |
| 8 | threshold | 1 | paired | +0.13953 | +0.01838 |
| 8 | top_k | 1 | paired | +0.13953 | +0.01838 |
| 9 | – | 1 | paired | +0.13953 | +0.01838 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.08051 | +0.01605 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.08480 | +0.02118 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.08051 | +0.01605 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.08022 | +0.00864 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.08051 | +0.01605 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.08051 | +0.01605 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.08227 | +0.01458 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.08051 | +0.01605 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.07624 | +0.02079 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.08227 | +0.01458 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00674 | +0.00516 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.08051 | +0.01605 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.07144 | +0.01820 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.8494 | 0.6224 | – | – | – |
| 2 | – | – | 6.1248 | 0.5785 | – | – | – |
| 3 | – | – | 0.0482 | 0.5600 | – | 24678400 | – |
| 4 | – | – | 285.4659 | – | backward_elimination 0.8309, best_party 0.4316, cost_aware 0.4268, diversity_selection 0.8514, dynamic_selection 0.7486, equal_weights 0.9507, exhaustive_selection 0.8981, forward_selection 0.9092, learned_weights 0.7692, stacking 0.8906, threshold 0.7725, top_k 0.7203 | 94957568 | – |
| 5 | – | – | 0.0548 | 0.5071 | – | 25677824 | – |
| 6 | – | – | 314.3028 | – | backward_elimination 0.9056, best_party 0.4346, cost_aware 0.5614, diversity_selection 0.9911, dynamic_selection 0.9500, equal_weights 0.8301, exhaustive_selection 0.9417, forward_selection 1.4129, learned_weights 1.0815, stacking 0.9691, threshold 0.9341, top_k 1.0548 | 101625856 | – |
| 7 | – | – | 266.3111 | 0.6001 | – | – | – |
| 8 | – | – | 161.9661 | – | backward_elimination 0.4533, best_party 0.4278, cost_aware 0.4796, diversity_selection 0.4006, dynamic_selection 0.7767, equal_weights 0.8846, exhaustive_selection 0.4703, forward_selection 0.3541, learned_weights 0.8946, stacking 0.9155, threshold 0.4736, top_k 0.4781 | 96690176 | – |
| 9 | – | – | 0.0526 | 0.5040 | – | 26464256 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
