# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 2 | otto-group | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62421 | 0.73990 |
| 2 | otto-group | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50909 | 0.65764 |
| 2 | otto-group | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62421 | 0.73990 |
| 2 | otto-group | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62421 | 0.73990 |
| 2 | otto-group | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63511 | 0.74442 |
| 2 | otto-group | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59301 | 0.72616 |
| 2 | otto-group | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62421 | 0.73990 |
| 2 | otto-group | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62421 | 0.73990 |
| 2 | otto-group | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.56689 | 0.70055 |
| 2 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72432 | 0.78087 |
| 2 | otto-group | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60506 | 0.72172 |
| 2 | otto-group | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62421 | 0.73990 |
| 3 | otto-group | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50614 | 0.65789 |
| 4 | otto-group | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55983 | 0.68108 |
| 5 | otto-group | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61608 | 0.72931 |
| 5 | otto-group | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55983 | 0.68108 |
| 5 | otto-group | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61608 | 0.72931 |
| 5 | otto-group | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61608 | 0.72931 |
| 5 | otto-group | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63827 | 0.74822 |
| 5 | otto-group | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59040 | 0.72689 |
| 5 | otto-group | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61608 | 0.72931 |
| 5 | otto-group | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61608 | 0.72931 |
| 5 | otto-group | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.57134 | 0.69328 |
| 5 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72388 | 0.78167 |
| 5 | otto-group | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55983 | 0.68108 |
| 5 | otto-group | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61608 | 0.72931 |
| 6 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 7 | otto-group | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61449 | 0.73150 |
| 7 | otto-group | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50614 | 0.65789 |
| 7 | otto-group | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61495 | 0.72059 |
| 7 | otto-group | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61449 | 0.73150 |
| 7 | otto-group | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63072 | 0.74337 |
| 7 | otto-group | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59610 | 0.73061 |
| 7 | otto-group | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61449 | 0.73150 |
| 7 | otto-group | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61449 | 0.73150 |
| 7 | otto-group | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.56899 | 0.70168 |
| 7 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72015 | 0.77683 |
| 7 | otto-group | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61495 | 0.72059 |
| 7 | otto-group | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61449 | 0.73150 |
| 8 | otto-group | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50909 | 0.65764 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | -0.12224 | -0.05915 |
| 2 | best_party | 6 | paired | -0.23737 | -0.14140 |
| 2 | cost_aware | 6 | paired | -0.12224 | -0.05915 |
| 2 | diversity_selection | 6 | paired | -0.12224 | -0.05915 |
| 2 | dynamic_selection | 6 | paired | -0.11135 | -0.05462 |
| 2 | equal_weights | 6 | paired | -0.15345 | -0.07288 |
| 2 | exhaustive_selection | 6 | paired | -0.12224 | -0.05915 |
| 2 | forward_selection | 6 | paired | -0.12224 | -0.05915 |
| 2 | learned_weights | 6 | paired | -0.17957 | -0.09850 |
| 2 | stacking | 6 | paired | -0.02214 | -0.01818 |
| 2 | threshold | 6 | paired | -0.14140 | -0.07733 |
| 2 | top_k | 6 | paired | -0.12224 | -0.05915 |
| 3 | – | 1 | paired | -0.23985 | -0.14003 |
| 4 | – | 9 | paired | -0.18800 | -0.11918 |
| 5 | backward_elimination | 9 | paired | -0.13174 | -0.07094 |
| 5 | best_party | 9 | paired | -0.18800 | -0.11918 |
| 5 | cost_aware | 9 | paired | -0.13174 | -0.07094 |
| 5 | diversity_selection | 9 | paired | -0.13174 | -0.07094 |
| 5 | dynamic_selection | 9 | paired | -0.10956 | -0.05204 |
| 5 | equal_weights | 9 | paired | -0.15742 | -0.07337 |
| 5 | exhaustive_selection | 9 | paired | -0.13174 | -0.07094 |
| 5 | forward_selection | 9 | paired | -0.13174 | -0.07094 |
| 5 | learned_weights | 9 | paired | -0.17648 | -0.10698 |
| 5 | stacking | 9 | paired | -0.02395 | -0.01858 |
| 5 | threshold | 9 | paired | -0.18800 | -0.11918 |
| 5 | top_k | 9 | paired | -0.13174 | -0.07094 |
| 7 | backward_elimination | 1 | paired | -0.13150 | -0.06642 |
| 7 | best_party | 1 | paired | -0.23985 | -0.14003 |
| 7 | cost_aware | 1 | paired | -0.13104 | -0.07733 |
| 7 | diversity_selection | 1 | paired | -0.13150 | -0.06642 |
| 7 | dynamic_selection | 1 | paired | -0.11527 | -0.05454 |
| 7 | equal_weights | 1 | paired | -0.14988 | -0.06731 |
| 7 | exhaustive_selection | 1 | paired | -0.13150 | -0.06642 |
| 7 | forward_selection | 1 | paired | -0.13150 | -0.06642 |
| 7 | learned_weights | 1 | paired | -0.17700 | -0.09623 |
| 7 | stacking | 1 | paired | -0.02584 | -0.02109 |
| 7 | threshold | 1 | paired | -0.13104 | -0.07733 |
| 7 | top_k | 1 | paired | -0.13150 | -0.06642 |
| 8 | – | 6 | paired | -0.23737 | -0.14140 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12834 | -0.06914 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.22174 | -0.13354 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12849 | -0.06550 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.11206 | -0.05373 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12849 | -0.06550 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12849 | -0.06550 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.22174 | -0.13354 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12849 | -0.06550 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.17768 | -0.10057 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.15348 | -0.09128 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02397 | -0.01928 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12849 | -0.06550 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.15359 | -0.07119 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.3192 | 0.5097 | – | – | – |
| 2 | – | – | 31.5686 | – | backward_elimination 0.7333, best_party 0.2604, cost_aware 0.6873, diversity_selection 0.6919, dynamic_selection 1.2512, equal_weights 1.0996, exhaustive_selection 0.8554, forward_selection 0.7885, learned_weights 0.9994, stacking 0.9332, threshold 0.3952, top_k 0.8886 | 11591680 | – |
| 3 | – | – | 0.0797 | 0.2498 | – | 1351680 | – |
| 4 | – | – | 0.0701 | 0.2969 | – | 1589248 | – |
| 5 | – | – | 25.4596 | – | backward_elimination 0.7045, best_party 0.2258, cost_aware 0.8338, diversity_selection 0.7372, dynamic_selection 1.3957, equal_weights 1.2195, exhaustive_selection 0.8132, forward_selection 0.7884, learned_weights 0.9884, stacking 1.8091, threshold 0.2737, top_k 0.8074 | 10944512 | – |
| 6 | – | – | 13.2229 | 0.6574 | – | – | – |
| 7 | – | – | 27.2412 | – | backward_elimination 1.2388, best_party 0.5923, cost_aware 0.5976, diversity_selection 0.7865, dynamic_selection 1.0518, equal_weights 1.5758, exhaustive_selection 0.9214, forward_selection 1.1097, learned_weights 1.1916, stacking 0.9385, threshold 0.3853, top_k 1.4100 | 10776576 | – |
| 8 | – | – | 0.0708 | 0.2393 | – | 1499136 | – |
| 9 | – | – | 8.8866 | 0.3406 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
