# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49894 | 0.75682 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49894 | 0.75682 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49894 | 0.75682 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49894 | 0.75682 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.45475 | 0.75111 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48149 | 0.76063 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49894 | 0.75682 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49894 | 0.75682 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49894 | 0.75682 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.46773 | 0.76880 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49894 | 0.75682 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49894 | 0.75682 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37142 | 0.73220 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50083 | 0.75356 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50083 | 0.75356 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50083 | 0.75356 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50083 | 0.75356 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50083 | 0.75356 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.44895 | 0.74986 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47403 | 0.75841 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50083 | 0.75356 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50083 | 0.75356 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50209 | 0.75419 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.46657 | 0.76465 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50083 | 0.75356 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50083 | 0.75356 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.42169 | 0.74152 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49978 | 0.76754 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49978 | 0.76754 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49978 | 0.76754 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49978 | 0.76754 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.40684 | 0.73870 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.43175 | 0.75958 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49978 | 0.76754 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49978 | 0.76754 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49217 | 0.76782 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47018 | 0.77329 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49978 | 0.76754 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49978 | 0.76754 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.02242 | -0.00444 |
| 1 | best_party | 6 | paired | -0.02242 | -0.00444 |
| 1 | cost_aware | 6 | paired | -0.02242 | -0.00444 |
| 1 | diversity_selection | 6 | paired | -0.02242 | -0.00444 |
| 1 | dynamic_selection | 6 | paired | -0.06661 | -0.01015 |
| 1 | equal_weights | 6 | paired | -0.03986 | -0.00063 |
| 1 | exhaustive_selection | 6 | paired | -0.02242 | -0.00444 |
| 1 | forward_selection | 6 | paired | -0.02242 | -0.00444 |
| 1 | learned_weights | 6 | paired | -0.02242 | -0.00444 |
| 1 | stacking | 6 | paired | -0.05362 | +0.00755 |
| 1 | threshold | 6 | paired | -0.02242 | -0.00444 |
| 1 | top_k | 6 | paired | -0.02242 | -0.00444 |
| 2 | – | 7 | paired | -0.14375 | -0.02987 |
| 3 | – | 4 | paired | -0.01969 | -0.00734 |
| 5 | backward_elimination | 4 | paired | -0.01969 | -0.00734 |
| 5 | best_party | 4 | paired | -0.01969 | -0.00734 |
| 5 | cost_aware | 4 | paired | -0.01969 | -0.00734 |
| 5 | diversity_selection | 4 | paired | -0.01969 | -0.00734 |
| 5 | dynamic_selection | 4 | paired | -0.07158 | -0.01104 |
| 5 | equal_weights | 4 | paired | -0.04649 | -0.00249 |
| 5 | exhaustive_selection | 4 | paired | -0.01969 | -0.00734 |
| 5 | forward_selection | 4 | paired | -0.01969 | -0.00734 |
| 5 | learned_weights | 4 | paired | -0.01843 | -0.00671 |
| 5 | stacking | 4 | paired | -0.05395 | +0.00375 |
| 5 | threshold | 4 | paired | -0.01969 | -0.00734 |
| 5 | top_k | 4 | paired | -0.01969 | -0.00734 |
| 8 | – | 6 | paired | -0.09966 | -0.01974 |
| 9 | backward_elimination | 7 | paired | -0.01539 | +0.00548 |
| 9 | best_party | 7 | paired | -0.01539 | +0.00548 |
| 9 | cost_aware | 7 | paired | -0.01539 | +0.00548 |
| 9 | diversity_selection | 7 | paired | -0.01539 | +0.00548 |
| 9 | dynamic_selection | 7 | paired | -0.10833 | -0.02336 |
| 9 | equal_weights | 7 | paired | -0.08343 | -0.00248 |
| 9 | exhaustive_selection | 7 | paired | -0.01539 | +0.00548 |
| 9 | forward_selection | 7 | paired | -0.01539 | +0.00548 |
| 9 | learned_weights | 7 | paired | -0.02300 | +0.00575 |
| 9 | stacking | 7 | paired | -0.04499 | +0.01123 |
| 9 | threshold | 7 | paired | -0.01539 | +0.00548 |
| 9 | top_k | 7 | paired | -0.01539 | +0.00548 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01917 | -0.00210 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05085 | +0.00751 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01917 | -0.00210 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01917 | -0.00210 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.08217 | -0.01485 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01917 | -0.00210 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01917 | -0.00210 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01917 | -0.00210 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05659 | -0.00186 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01917 | -0.00210 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.08770 | -0.01898 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01917 | -0.00210 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02128 | -0.00180 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 20.1516 | – | backward_elimination 2.0738, best_party 1.8912, cost_aware 1.8666, diversity_selection 1.8563, dynamic_selection 5.5219, equal_weights 5.3868, exhaustive_selection 1.7954, forward_selection 1.8066, learned_weights 5.2859, stacking 5.3951, threshold 1.8211, top_k 1.7974 | – | – |
| 2 | – | – | 0.0210 | 1.9781 | – | – | – |
| 3 | – | – | 0.0218 | 2.0005 | – | – | – |
| 4 | – | – | 19.9268 | 2.1328 | – | – | – |
| 5 | – | – | 20.1521 | – | backward_elimination 1.8438, best_party 1.8016, cost_aware 1.7938, diversity_selection 1.7954, dynamic_selection 5.3513, equal_weights 5.3906, exhaustive_selection 1.7912, forward_selection 1.7879, learned_weights 5.3141, stacking 5.2849, threshold 1.8757, top_k 1.8783 | – | – |
| 6 | – | – | 19.7693 | 2.0665 | – | – | – |
| 7 | – | – | 19.5961 | 2.0395 | – | – | – |
| 8 | – | – | 0.0193 | 1.9239 | – | – | – |
| 9 | – | – | 20.4617 | – | backward_elimination 1.8950, best_party 1.8443, cost_aware 1.8594, diversity_selection 1.7855, dynamic_selection 5.5097, equal_weights 5.5602, exhaustive_selection 1.8578, forward_selection 1.9017, learned_weights 5.4406, stacking 5.3896, threshold 1.8737, top_k 1.9194 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
