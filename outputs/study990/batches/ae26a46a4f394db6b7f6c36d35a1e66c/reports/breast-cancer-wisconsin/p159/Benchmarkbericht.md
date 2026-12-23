# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.97212 | 0.97368 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | central | identity / 1 | 0.38710 | 0.63158 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91475 | 0.92105 |
| 4 | breast-cancer-wisconsin | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38710 | 0.63158 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.97212 | 0.97368 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.97212 | 0.97368 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.97212 | 0.97368 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.97212 | 0.97368 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.97212 | 0.97368 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.99053 | 0.99123 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.97212 | 0.97368 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.97212 | 0.97368 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.97212 | 0.97368 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.97212 | 0.97368 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.99053 | 0.99123 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.97212 | 0.97368 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | central | identity / 1 | 0.98115 | 0.98246 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38710 | 0.63158 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38710 | 0.63158 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | +0.00026 | +0.00000 |
| 3 | – | 2 | paired | +0.52765 | +0.28947 |
| 4 | – | 6 | paired | -0.59405 | -0.35088 |
| 5 | backward_elimination | 8 | paired | +0.00026 | +0.00000 |
| 5 | best_party | 8 | paired | +0.00026 | +0.00000 |
| 5 | cost_aware | 8 | paired | +0.00026 | +0.00000 |
| 5 | diversity_selection | 8 | paired | +0.00026 | +0.00000 |
| 5 | dynamic_selection | 8 | paired | +0.00026 | +0.00000 |
| 5 | equal_weights | 8 | paired | +0.01866 | +0.01754 |
| 5 | exhaustive_selection | 8 | paired | +0.00026 | +0.00000 |
| 5 | forward_selection | 8 | paired | +0.00026 | +0.00000 |
| 5 | learned_weights | 8 | paired | +0.00026 | +0.00000 |
| 5 | stacking | 8 | paired | +0.00026 | +0.00000 |
| 5 | threshold | 8 | paired | +0.01866 | +0.01754 |
| 5 | top_k | 8 | paired | +0.00026 | +0.00000 |
| 7 | backward_elimination | 2 | paired | +0.54588 | +0.30702 |
| 7 | best_party | 2 | paired | +0.54588 | +0.30702 |
| 7 | cost_aware | 2 | paired | +0.54588 | +0.30702 |
| 7 | diversity_selection | 2 | paired | +0.54588 | +0.30702 |
| 7 | dynamic_selection | 2 | paired | +0.53751 | +0.29825 |
| 7 | equal_weights | 2 | paired | +0.54660 | +0.30702 |
| 7 | exhaustive_selection | 2 | paired | +0.54588 | +0.30702 |
| 7 | forward_selection | 2 | paired | +0.54588 | +0.30702 |
| 7 | learned_weights | 2 | paired | +0.54588 | +0.30702 |
| 7 | stacking | 2 | paired | +0.54588 | +0.30702 |
| 7 | threshold | 2 | paired | +0.54660 | +0.30702 |
| 7 | top_k | 2 | paired | +0.54588 | +0.30702 |
| 9 | backward_elimination | 6 | paired | -0.59405 | -0.35088 |
| 9 | best_party | 6 | paired | -0.59405 | -0.35088 |
| 9 | cost_aware | 6 | paired | -0.59405 | -0.35088 |
| 9 | diversity_selection | 6 | paired | -0.59405 | -0.35088 |
| 9 | dynamic_selection | 6 | paired | -0.59405 | -0.35088 |
| 9 | equal_weights | 6 | paired | -0.59405 | -0.35088 |
| 9 | exhaustive_selection | 6 | paired | -0.59405 | -0.35088 |
| 9 | forward_selection | 6 | paired | -0.59405 | -0.35088 |
| 9 | learned_weights | 6 | paired | -0.59405 | -0.35088 |
| 9 | stacking | 6 | paired | -0.59405 | -0.35088 |
| 9 | threshold | 6 | paired | -0.59405 | -0.35088 |
| 9 | top_k | 6 | paired | -0.59405 | -0.35088 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01597 | -0.01462 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01597 | -0.01462 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01597 | -0.01462 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02205 | -0.02047 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01597 | -0.01462 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01876 | -0.01754 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01597 | -0.01462 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01597 | -0.01462 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01597 | -0.01462 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01597 | -0.01462 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00960 | -0.00877 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01597 | -0.01462 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00960 | -0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0119 | 0.0047 | – | 20480 | – |
| 2 | – | – | 0.0060 | 0.0022 | – | – | – |
| 3 | – | – | 0.0141 | 0.0046 | – | 16384 | – |
| 4 | – | – | 0.0100 | 0.0029 | – | 24576 | – |
| 5 | – | – | 0.1634 | – | backward_elimination 0.0059, best_party 0.0050, cost_aware 0.0051, diversity_selection 0.0060, dynamic_selection 0.0095, equal_weights 0.0099, exhaustive_selection 0.0064, forward_selection 0.0041, learned_weights 0.0264, stacking 0.0093, threshold 0.0129, top_k 0.0080 | 16384 | – |
| 6 | – | – | 0.0209 | 0.0022 | – | – | – |
| 7 | – | – | 0.0858 | – | backward_elimination 0.0046, best_party 0.0059, cost_aware 0.0152, diversity_selection 0.0083, dynamic_selection 0.0127, equal_weights 0.0115, exhaustive_selection 0.0062, forward_selection 0.0110, learned_weights 0.0116, stacking 0.0106, threshold 0.0066, top_k 0.0069 | 20480 | – |
| 8 | – | – | 0.0247 | 0.0031 | – | – | – |
| 9 | – | – | 0.0485 | – | backward_elimination 0.0036, best_party 0.0100, cost_aware 0.0057, diversity_selection 0.0059, dynamic_selection 0.0129, equal_weights 0.0097, exhaustive_selection 0.0056, forward_selection 0.0062, learned_weights 0.0053, stacking 0.0116, threshold 0.0101, top_k 0.0045 | 208896 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
