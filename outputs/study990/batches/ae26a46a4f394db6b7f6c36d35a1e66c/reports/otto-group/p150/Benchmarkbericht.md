# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61608 | 0.72931 |
| 1 | otto-group | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.55983 | 0.68108 |
| 1 | otto-group | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61608 | 0.72931 |
| 1 | otto-group | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61608 | 0.72931 |
| 1 | otto-group | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63827 | 0.74822 |
| 1 | otto-group | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59040 | 0.72689 |
| 1 | otto-group | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61608 | 0.72931 |
| 1 | otto-group | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61608 | 0.72931 |
| 1 | otto-group | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.57134 | 0.69328 |
| 1 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72388 | 0.78167 |
| 1 | otto-group | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.55983 | 0.68108 |
| 1 | otto-group | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61608 | 0.72931 |
| 2 | otto-group | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50614 | 0.65789 |
| 3 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 4 | otto-group | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62421 | 0.73990 |
| 4 | otto-group | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50909 | 0.65764 |
| 4 | otto-group | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62421 | 0.73990 |
| 4 | otto-group | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62421 | 0.73990 |
| 4 | otto-group | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63511 | 0.74442 |
| 4 | otto-group | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59301 | 0.72616 |
| 4 | otto-group | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62421 | 0.73990 |
| 4 | otto-group | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62421 | 0.73990 |
| 4 | otto-group | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.56689 | 0.70055 |
| 4 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72432 | 0.78087 |
| 4 | otto-group | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.60506 | 0.72172 |
| 4 | otto-group | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62421 | 0.73990 |
| 5 | otto-group | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50909 | 0.65764 |
| 6 | otto-group | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61449 | 0.73150 |
| 6 | otto-group | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50614 | 0.65789 |
| 6 | otto-group | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61495 | 0.72059 |
| 6 | otto-group | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61449 | 0.73150 |
| 6 | otto-group | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63072 | 0.74337 |
| 6 | otto-group | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59610 | 0.73061 |
| 6 | otto-group | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61449 | 0.73150 |
| 6 | otto-group | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61449 | 0.73150 |
| 6 | otto-group | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.56899 | 0.70168 |
| 6 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72015 | 0.77683 |
| 6 | otto-group | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61495 | 0.72059 |
| 6 | otto-group | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61449 | 0.73150 |
| 7 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 8 | otto-group | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.55983 | 0.68108 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.13174 | -0.07094 |
| 1 | best_party | 9 | paired | -0.18800 | -0.11918 |
| 1 | cost_aware | 9 | paired | -0.13174 | -0.07094 |
| 1 | diversity_selection | 9 | paired | -0.13174 | -0.07094 |
| 1 | dynamic_selection | 9 | paired | -0.10956 | -0.05204 |
| 1 | equal_weights | 9 | paired | -0.15742 | -0.07337 |
| 1 | exhaustive_selection | 9 | paired | -0.13174 | -0.07094 |
| 1 | forward_selection | 9 | paired | -0.13174 | -0.07094 |
| 1 | learned_weights | 9 | paired | -0.17648 | -0.10698 |
| 1 | stacking | 9 | paired | -0.02395 | -0.01858 |
| 1 | threshold | 9 | paired | -0.18800 | -0.11918 |
| 1 | top_k | 9 | paired | -0.13174 | -0.07094 |
| 2 | – | 3 | paired | -0.23985 | -0.14003 |
| 4 | backward_elimination | 7 | paired | -0.12224 | -0.05915 |
| 4 | best_party | 7 | paired | -0.23737 | -0.14140 |
| 4 | cost_aware | 7 | paired | -0.12224 | -0.05915 |
| 4 | diversity_selection | 7 | paired | -0.12224 | -0.05915 |
| 4 | dynamic_selection | 7 | paired | -0.11135 | -0.05462 |
| 4 | equal_weights | 7 | paired | -0.15345 | -0.07288 |
| 4 | exhaustive_selection | 7 | paired | -0.12224 | -0.05915 |
| 4 | forward_selection | 7 | paired | -0.12224 | -0.05915 |
| 4 | learned_weights | 7 | paired | -0.17957 | -0.09850 |
| 4 | stacking | 7 | paired | -0.02214 | -0.01818 |
| 4 | threshold | 7 | paired | -0.14140 | -0.07733 |
| 4 | top_k | 7 | paired | -0.12224 | -0.05915 |
| 5 | – | 7 | paired | -0.23737 | -0.14140 |
| 6 | backward_elimination | 3 | paired | -0.13150 | -0.06642 |
| 6 | best_party | 3 | paired | -0.23985 | -0.14003 |
| 6 | cost_aware | 3 | paired | -0.13104 | -0.07733 |
| 6 | diversity_selection | 3 | paired | -0.13150 | -0.06642 |
| 6 | dynamic_selection | 3 | paired | -0.11527 | -0.05454 |
| 6 | equal_weights | 3 | paired | -0.14988 | -0.06731 |
| 6 | exhaustive_selection | 3 | paired | -0.13150 | -0.06642 |
| 6 | forward_selection | 3 | paired | -0.13150 | -0.06642 |
| 6 | learned_weights | 3 | paired | -0.17700 | -0.09623 |
| 6 | stacking | 3 | paired | -0.02584 | -0.02109 |
| 6 | threshold | 3 | paired | -0.13104 | -0.07733 |
| 6 | top_k | 3 | paired | -0.13150 | -0.06642 |
| 8 | – | 9 | paired | -0.18800 | -0.11918 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.22174 | -0.13354 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.17768 | -0.10057 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.22174 | -0.13354 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12849 | -0.06550 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12849 | -0.06550 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12834 | -0.06914 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.11206 | -0.05373 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02397 | -0.01928 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.15359 | -0.07119 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12849 | -0.06550 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12849 | -0.06550 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.15348 | -0.09128 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12849 | -0.06550 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 36.5723 | – | backward_elimination 0.5788, best_party 0.5165, cost_aware 0.6928, diversity_selection 0.8006, dynamic_selection 1.4799, equal_weights 1.3724, exhaustive_selection 1.5233, forward_selection 1.0452, learned_weights 1.4148, stacking 1.4069, threshold 0.2745, top_k 0.8517 | 11034624 | – |
| 2 | – | – | 0.0666 | 0.2708 | – | 1646592 | – |
| 3 | – | – | 13.6084 | 0.4258 | – | – | – |
| 4 | – | – | 22.0496 | – | backward_elimination 0.7082, best_party 0.2494, cost_aware 0.6878, diversity_selection 0.6305, dynamic_selection 1.0054, equal_weights 1.1641, exhaustive_selection 0.9103, forward_selection 0.7078, learned_weights 1.0785, stacking 1.0860, threshold 0.4479, top_k 0.6462 | 11694080 | – |
| 5 | – | – | 0.0846 | 0.2536 | – | 1785856 | – |
| 6 | – | – | 22.5379 | – | backward_elimination 0.7158, best_party 0.2361, cost_aware 0.4137, diversity_selection 0.6666, dynamic_selection 1.0964, equal_weights 1.1073, exhaustive_selection 0.6845, forward_selection 0.6811, learned_weights 1.2023, stacking 1.0918, threshold 0.4412, top_k 0.6518 | 10977280 | – |
| 7 | – | – | 11.3489 | 0.5561 | – | – | – |
| 8 | – | – | 0.0980 | 0.5588 | – | 1712128 | – |
| 9 | – | – | 14.1189 | 0.4007 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
