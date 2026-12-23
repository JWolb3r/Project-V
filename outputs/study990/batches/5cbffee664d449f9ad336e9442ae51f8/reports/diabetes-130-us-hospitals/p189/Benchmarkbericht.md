# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36700 | 0.53531 |
| 2 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35771 | 0.52887 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36700 | 0.53531 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36700 | 0.53531 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36700 | 0.53531 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35646 | 0.54361 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32803 | 0.54588 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35646 | 0.54361 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36700 | 0.53531 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36700 | 0.53531 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36575 | 0.53887 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31237 | 0.55506 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35646 | 0.54361 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36700 | 0.53531 |
| 4 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 5 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36731 | 0.53618 |
| 6 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36731 | 0.53618 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36731 | 0.53618 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36731 | 0.53618 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35259 | 0.54155 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.33473 | 0.54722 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35259 | 0.54155 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36731 | 0.53618 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36731 | 0.53618 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36328 | 0.53756 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31833 | 0.55357 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35259 | 0.54155 |
| 7 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36731 | 0.53618 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35283 | 0.54590 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35771 | 0.52887 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35771 | 0.52887 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35283 | 0.54590 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32837 | 0.54786 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35283 | 0.54590 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35283 | 0.54590 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35283 | 0.54590 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36318 | 0.54282 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32655 | 0.55427 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35283 | 0.54590 |
| 8 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35283 | 0.54590 |
| 9 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.00412 | -0.00415 |
| 2 | – | 4 | paired | -0.01013 | -0.01218 |
| 3 | backward_elimination | 9 | paired | -0.00412 | -0.00415 |
| 3 | best_party | 9 | paired | -0.00412 | -0.00415 |
| 3 | cost_aware | 9 | paired | -0.00412 | -0.00415 |
| 3 | diversity_selection | 9 | paired | -0.01465 | +0.00415 |
| 3 | dynamic_selection | 9 | paired | -0.04309 | +0.00642 |
| 3 | equal_weights | 9 | paired | -0.01465 | +0.00415 |
| 3 | exhaustive_selection | 9 | paired | -0.00412 | -0.00415 |
| 3 | forward_selection | 9 | paired | -0.00412 | -0.00415 |
| 3 | learned_weights | 9 | paired | -0.00537 | -0.00059 |
| 3 | stacking | 9 | paired | -0.05875 | +0.01560 |
| 3 | threshold | 9 | paired | -0.01465 | +0.00415 |
| 3 | top_k | 9 | paired | -0.00412 | -0.00415 |
| 5 | – | 6 | paired | -0.00013 | +0.00128 |
| 7 | backward_elimination | 6 | paired | -0.00013 | +0.00128 |
| 7 | best_party | 6 | paired | -0.00013 | +0.00128 |
| 7 | cost_aware | 6 | paired | -0.00013 | +0.00128 |
| 7 | diversity_selection | 6 | paired | -0.01485 | +0.00665 |
| 7 | dynamic_selection | 6 | paired | -0.03271 | +0.01232 |
| 7 | equal_weights | 6 | paired | -0.01485 | +0.00665 |
| 7 | exhaustive_selection | 6 | paired | -0.00013 | +0.00128 |
| 7 | forward_selection | 6 | paired | -0.00013 | +0.00128 |
| 7 | learned_weights | 6 | paired | -0.00416 | +0.00266 |
| 7 | stacking | 6 | paired | -0.04912 | +0.01867 |
| 7 | threshold | 6 | paired | -0.01485 | +0.00665 |
| 7 | top_k | 6 | paired | -0.00013 | +0.00128 |
| 8 | backward_elimination | 4 | paired | -0.01501 | +0.00484 |
| 8 | best_party | 4 | paired | -0.01013 | -0.01218 |
| 8 | cost_aware | 4 | paired | -0.01013 | -0.01218 |
| 8 | diversity_selection | 4 | paired | -0.01501 | +0.00484 |
| 8 | dynamic_selection | 4 | paired | -0.03947 | +0.00680 |
| 8 | equal_weights | 4 | paired | -0.01501 | +0.00484 |
| 8 | exhaustive_selection | 4 | paired | -0.01501 | +0.00484 |
| 8 | forward_selection | 4 | paired | -0.01501 | +0.00484 |
| 8 | learned_weights | 4 | paired | -0.00466 | +0.00176 |
| 8 | stacking | 4 | paired | -0.04129 | +0.01321 |
| 8 | threshold | 4 | paired | -0.01501 | +0.00484 |
| 8 | top_k | 4 | paired | -0.01501 | +0.00484 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00479 | -0.00502 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00642 | +0.00066 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00642 | +0.00066 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00479 | -0.00502 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03842 | +0.00851 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00642 | +0.00066 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01484 | +0.00521 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00473 | +0.00128 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04972 | +0.01583 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00479 | -0.00502 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01484 | +0.00521 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01484 | +0.00521 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00642 | +0.00066 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4288 | 30.8163 | – | 24518656 | – |
| 2 | – | – | 0.4252 | 33.0669 | – | 26349568 | – |
| 3 | – | – | 1.7449 | – | backward_elimination 40.0980, best_party 41.7589, cost_aware 43.6968, diversity_selection 92.5199, dynamic_selection 88.9478, equal_weights 88.2863, exhaustive_selection 51.0661, forward_selection 45.7731, learned_weights 77.4639, stacking 83.0037, threshold 82.0084, top_k 43.7983 | 93478912 | – |
| 4 | – | – | 2.7945 | 58.9608 | – | – | – |
| 5 | – | – | 0.4316 | 31.5085 | – | 27770880 | – |
| 6 | – | – | 3.3796 | 57.7884 | – | – | – |
| 7 | – | – | 1.8296 | – | backward_elimination 42.6887, best_party 36.2198, cost_aware 39.3328, diversity_selection 87.5578, dynamic_selection 86.6187, equal_weights 86.2795, exhaustive_selection 42.0858, forward_selection 42.4826, learned_weights 83.5202, stacking 80.5890, threshold 89.4719, top_k 38.4339 | 95145984 | – |
| 8 | – | – | 1.7898 | – | backward_elimination 83.3175, best_party 38.8196, cost_aware 32.5360, diversity_selection 68.6918, dynamic_selection 68.7153, equal_weights 68.0339, exhaustive_selection 73.8760, forward_selection 66.4956, learned_weights 66.7775, stacking 80.1664, threshold 78.5109, top_k 79.6838 | 98783232 | – |
| 9 | – | – | 3.6520 | 56.4659 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
