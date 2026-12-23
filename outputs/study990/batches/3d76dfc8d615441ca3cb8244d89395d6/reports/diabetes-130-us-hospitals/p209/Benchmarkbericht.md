# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36253 | 0.53381 |
| 2 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37607 | 0.54593 |
| 3 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 4 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36693 | 0.53564 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36693 | 0.53564 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36693 | 0.53564 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36693 | 0.53564 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35567 | 0.52387 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32012 | 0.54190 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.33479 | 0.52845 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36693 | 0.53564 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36693 | 0.53564 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34588 | 0.53948 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31572 | 0.55022 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34754 | 0.51939 |
| 5 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36693 | 0.53564 |
| 6 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 7 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37607 | 0.54593 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37607 | 0.54593 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37607 | 0.54593 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37607 | 0.54593 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.28858 | 0.54060 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32049 | 0.53166 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37607 | 0.54593 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37607 | 0.54593 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.33867 | 0.54119 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32184 | 0.55466 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37607 | 0.54593 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37607 | 0.54593 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36253 | 0.53381 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36253 | 0.53381 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36253 | 0.53381 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35052 | 0.52476 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30186 | 0.53763 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32736 | 0.53083 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36253 | 0.53381 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36253 | 0.53381 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34487 | 0.54081 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32550 | 0.55192 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36253 | 0.53381 |
| 9 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36253 | 0.53381 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.00531 | -0.00724 |
| 2 | – | 7 | paired | +0.00496 | +0.00647 |
| 4 | – | 6 | paired | -0.00052 | +0.00074 |
| 5 | backward_elimination | 6 | paired | -0.00052 | +0.00074 |
| 5 | best_party | 6 | paired | -0.00052 | +0.00074 |
| 5 | cost_aware | 6 | paired | -0.00052 | +0.00074 |
| 5 | diversity_selection | 6 | paired | -0.01178 | -0.01104 |
| 5 | dynamic_selection | 6 | paired | -0.04733 | +0.00700 |
| 5 | equal_weights | 6 | paired | -0.03266 | -0.00645 |
| 5 | exhaustive_selection | 6 | paired | -0.00052 | +0.00074 |
| 5 | forward_selection | 6 | paired | -0.00052 | +0.00074 |
| 5 | learned_weights | 6 | paired | -0.02157 | +0.00458 |
| 5 | stacking | 6 | paired | -0.05173 | +0.01532 |
| 5 | threshold | 6 | paired | -0.01990 | -0.01552 |
| 5 | top_k | 6 | paired | -0.00052 | +0.00074 |
| 8 | backward_elimination | 7 | paired | +0.00496 | +0.00647 |
| 8 | best_party | 7 | paired | +0.00496 | +0.00647 |
| 8 | cost_aware | 7 | paired | +0.00496 | +0.00647 |
| 8 | diversity_selection | 7 | paired | +0.00496 | +0.00647 |
| 8 | dynamic_selection | 7 | paired | -0.08253 | +0.00114 |
| 8 | equal_weights | 7 | paired | -0.05063 | -0.00780 |
| 8 | exhaustive_selection | 7 | paired | +0.00496 | +0.00647 |
| 8 | forward_selection | 7 | paired | +0.00496 | +0.00647 |
| 8 | learned_weights | 7 | paired | -0.03244 | +0.00173 |
| 8 | stacking | 7 | paired | -0.04928 | +0.01520 |
| 8 | threshold | 7 | paired | +0.00496 | +0.00647 |
| 8 | top_k | 7 | paired | +0.00496 | +0.00647 |
| 9 | backward_elimination | 3 | paired | -0.00531 | -0.00724 |
| 9 | best_party | 3 | paired | -0.00531 | -0.00724 |
| 9 | cost_aware | 3 | paired | -0.00531 | -0.00724 |
| 9 | diversity_selection | 3 | paired | -0.01733 | -0.01629 |
| 9 | dynamic_selection | 3 | paired | -0.06599 | -0.00343 |
| 9 | equal_weights | 3 | paired | -0.04048 | -0.01023 |
| 9 | exhaustive_selection | 3 | paired | -0.00531 | -0.00724 |
| 9 | forward_selection | 3 | paired | -0.00531 | -0.00724 |
| 9 | learned_weights | 3 | paired | -0.02297 | -0.00024 |
| 9 | stacking | 3 | paired | -0.04234 | +0.01086 |
| 9 | threshold | 3 | paired | -0.00531 | -0.00724 |
| 9 | top_k | 3 | paired | -0.00531 | -0.00724 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00029 | -0.00001 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00029 | -0.00001 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00029 | -0.00001 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04126 | -0.00816 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04778 | +0.01380 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00675 | -0.00543 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00029 | -0.00001 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00029 | -0.00001 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00029 | -0.00001 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.06528 | +0.00157 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00805 | -0.00695 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02566 | +0.00202 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00029 | -0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1920 | 14.3555 | – | 26697728 | – |
| 2 | – | – | 0.1877 | 15.0366 | – | 25886720 | – |
| 3 | – | – | 3.4489 | 58.0120 | – | – | – |
| 4 | – | – | 0.1965 | 14.8402 | – | 27467776 | – |
| 5 | – | – | 2.1582 | – | backward_elimination 18.5592, best_party 18.4124, cost_aware 19.6178, diversity_selection 42.9869, dynamic_selection 95.7927, equal_weights 97.8386, exhaustive_selection 23.7781, forward_selection 20.8801, learned_weights 98.1665, stacking 100.4635, threshold 59.6542, top_k 22.3366 | 98775040 | – |
| 6 | – | – | 3.3651 | 56.3890 | – | – | – |
| 7 | – | – | 3.1965 | 56.6297 | – | – | – |
| 8 | – | – | 2.0818 | – | backward_elimination 18.6131, best_party 20.2922, cost_aware 21.0365, diversity_selection 16.7132, dynamic_selection 88.6510, equal_weights 98.6822, exhaustive_selection 19.9335, forward_selection 26.2359, learned_weights 111.7311, stacking 108.3991, threshold 17.0921, top_k 22.2682 | 98652160 | – |
| 9 | – | – | 2.1740 | – | backward_elimination 19.3331, best_party 19.2977, cost_aware 19.7057, diversity_selection 37.7071, dynamic_selection 104.0275, equal_weights 98.5815, exhaustive_selection 17.7036, forward_selection 26.1629, learned_weights 107.7145, stacking 119.8303, threshold 24.8281, top_k 22.9202 | 102825984 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
