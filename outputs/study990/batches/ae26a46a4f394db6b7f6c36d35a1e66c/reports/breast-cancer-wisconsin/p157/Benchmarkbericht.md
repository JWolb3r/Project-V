# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38710 | 0.63158 |
| 2 | breast-cancer-wisconsin | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97158 | 0.97368 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | neural_network | 123 | central | identity / 1 | 0.38710 | 0.63158 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | central | identity / 1 | 0.98115 | 0.98246 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96266 | 0.96491 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96266 | 0.96491 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.98133 | 0.98246 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96266 | 0.96491 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.96266 | 0.96491 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.97186 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.59405 | -0.35088 |
| 2 | – | 7 | paired | -0.00028 | +0.00000 |
| 3 | backward_elimination | 4 | paired | +0.54660 | +0.30702 |
| 3 | best_party | 4 | paired | +0.54660 | +0.30702 |
| 3 | cost_aware | 4 | paired | +0.54660 | +0.30702 |
| 3 | diversity_selection | 4 | paired | +0.55636 | +0.31579 |
| 3 | dynamic_selection | 4 | paired | +0.56448 | +0.32456 |
| 3 | equal_weights | 4 | paired | +0.55636 | +0.31579 |
| 3 | exhaustive_selection | 4 | paired | +0.54660 | +0.30702 |
| 3 | forward_selection | 4 | paired | +0.54660 | +0.30702 |
| 3 | learned_weights | 4 | paired | +0.54660 | +0.30702 |
| 3 | stacking | 4 | paired | +0.56448 | +0.32456 |
| 3 | threshold | 4 | paired | +0.55636 | +0.31579 |
| 3 | top_k | 4 | paired | +0.54660 | +0.30702 |
| 5 | – | 4 | paired | +0.54660 | +0.30702 |
| 8 | backward_elimination | 6 | paired | -0.59405 | -0.35088 |
| 8 | best_party | 6 | paired | -0.59405 | -0.35088 |
| 8 | cost_aware | 6 | paired | -0.59405 | -0.35088 |
| 8 | diversity_selection | 6 | paired | -0.59405 | -0.35088 |
| 8 | dynamic_selection | 6 | paired | -0.59405 | -0.35088 |
| 8 | equal_weights | 6 | paired | -0.59405 | -0.35088 |
| 8 | exhaustive_selection | 6 | paired | -0.59405 | -0.35088 |
| 8 | forward_selection | 6 | paired | -0.59405 | -0.35088 |
| 8 | learned_weights | 6 | paired | -0.59405 | -0.35088 |
| 8 | stacking | 6 | paired | -0.59405 | -0.35088 |
| 8 | threshold | 6 | paired | -0.59405 | -0.35088 |
| 8 | top_k | 6 | paired | -0.59405 | -0.35088 |
| 9 | backward_elimination | 7 | paired | +0.00000 | +0.00000 |
| 9 | best_party | 7 | paired | -0.00920 | -0.00877 |
| 9 | cost_aware | 7 | paired | -0.00920 | -0.00877 |
| 9 | diversity_selection | 7 | paired | +0.00000 | +0.00000 |
| 9 | dynamic_selection | 7 | paired | +0.00947 | +0.00877 |
| 9 | equal_weights | 7 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 7 | paired | +0.00000 | +0.00000 |
| 9 | forward_selection | 7 | paired | +0.00000 | +0.00000 |
| 9 | learned_weights | 7 | paired | -0.00920 | -0.00877 |
| 9 | stacking | 7 | paired | -0.00920 | -0.00877 |
| 9 | threshold | 7 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 7 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01582 | -0.01462 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01582 | -0.01462 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01293 | -0.01170 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01257 | -0.01170 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01582 | -0.01462 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01582 | -0.01462 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01889 | -0.01754 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01257 | -0.01170 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00670 | -0.00585 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01257 | -0.01170 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01889 | -0.01754 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01591 | -0.01462 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01889 | -0.01754 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0116 | 0.0039 | – | 24576 | – |
| 2 | – | – | 0.0130 | 0.0050 | – | 0 | – |
| 3 | – | – | 0.1170 | – | backward_elimination 0.0037, best_party 0.0033, cost_aware 0.0035, diversity_selection 0.0066, dynamic_selection 0.0077, equal_weights 0.0210, exhaustive_selection 0.0033, forward_selection 0.0066, learned_weights 0.0064, stacking 0.0086, threshold 0.0081, top_k 0.0034 | 24576 | – |
| 4 | – | – | 0.0085 | 0.0029 | – | – | – |
| 5 | – | – | 0.0166 | 0.0046 | – | 16384 | – |
| 6 | – | – | 0.0228 | 0.0022 | – | – | – |
| 7 | – | – | 0.0241 | 0.0032 | – | – | – |
| 8 | – | – | 0.0495 | – | backward_elimination 0.0068, best_party 0.0043, cost_aware 0.0033, diversity_selection 0.0032, dynamic_selection 0.0054, equal_weights 0.0094, exhaustive_selection 0.0092, forward_selection 0.0034, learned_weights 0.0085, stacking 0.0057, threshold 0.0073, top_k 0.0033 | 212992 | – |
| 9 | – | – | 0.1991 | – | backward_elimination 0.0056, best_party 0.0054, cost_aware 0.0063, diversity_selection 0.0065, dynamic_selection 0.0081, equal_weights 0.0179, exhaustive_selection 0.0084, forward_selection 0.0095, learned_weights 0.0054, stacking 0.0081, threshold 0.0123, top_k 0.0098 | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
