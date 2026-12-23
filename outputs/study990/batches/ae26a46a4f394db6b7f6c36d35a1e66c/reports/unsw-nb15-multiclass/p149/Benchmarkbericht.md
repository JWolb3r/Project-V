# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50596 | 0.75663 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 3 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49162 | 0.75849 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51846 | 0.76146 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51846 | 0.76146 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51846 | 0.76146 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51846 | 0.76146 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.33694 | 0.68288 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.33053 | 0.68779 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51846 | 0.76146 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51846 | 0.76146 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51846 | 0.76146 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46673 | 0.76750 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51846 | 0.76146 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51846 | 0.76146 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51846 | 0.76146 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50596 | 0.75663 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50596 | 0.75663 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50596 | 0.75663 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50596 | 0.75663 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.33288 | 0.67109 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23046 | 0.63001 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50596 | 0.75663 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50596 | 0.75663 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50596 | 0.75663 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46393 | 0.76456 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50596 | 0.75663 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50596 | 0.75663 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49162 | 0.75849 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49162 | 0.75849 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49162 | 0.75849 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49162 | 0.75849 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34132 | 0.68850 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.27251 | 0.66452 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49162 | 0.75849 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49162 | 0.75849 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49162 | 0.75849 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46421 | 0.76329 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49162 | 0.75849 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49162 | 0.75849 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.01539 | -0.00463 |
| 3 | – | 9 | paired | -0.02355 | -0.00358 |
| 4 | backward_elimination | 2 | paired | -0.00206 | +0.00056 |
| 4 | best_party | 2 | paired | -0.00206 | +0.00056 |
| 4 | cost_aware | 2 | paired | -0.00206 | +0.00056 |
| 4 | diversity_selection | 2 | paired | -0.00206 | +0.00056 |
| 4 | dynamic_selection | 2 | paired | -0.18358 | -0.07803 |
| 4 | equal_weights | 2 | paired | -0.19000 | -0.07311 |
| 4 | exhaustive_selection | 2 | paired | -0.00206 | +0.00056 |
| 4 | forward_selection | 2 | paired | -0.00206 | +0.00056 |
| 4 | learned_weights | 2 | paired | -0.00206 | +0.00056 |
| 4 | stacking | 2 | paired | -0.05380 | +0.00660 |
| 4 | threshold | 2 | paired | -0.00206 | +0.00056 |
| 4 | top_k | 2 | paired | -0.00206 | +0.00056 |
| 5 | – | 2 | paired | -0.00206 | +0.00056 |
| 6 | backward_elimination | 7 | paired | -0.01539 | -0.00463 |
| 6 | best_party | 7 | paired | -0.01539 | -0.00463 |
| 6 | cost_aware | 7 | paired | -0.01539 | -0.00463 |
| 6 | diversity_selection | 7 | paired | -0.01539 | -0.00463 |
| 6 | dynamic_selection | 7 | paired | -0.18848 | -0.09017 |
| 6 | equal_weights | 7 | paired | -0.29089 | -0.13125 |
| 6 | exhaustive_selection | 7 | paired | -0.01539 | -0.00463 |
| 6 | forward_selection | 7 | paired | -0.01539 | -0.00463 |
| 6 | learned_weights | 7 | paired | -0.01539 | -0.00463 |
| 6 | stacking | 7 | paired | -0.05742 | +0.00330 |
| 6 | threshold | 7 | paired | -0.01539 | -0.00463 |
| 6 | top_k | 7 | paired | -0.01539 | -0.00463 |
| 8 | backward_elimination | 9 | paired | -0.02355 | -0.00358 |
| 8 | best_party | 9 | paired | -0.02355 | -0.00358 |
| 8 | cost_aware | 9 | paired | -0.02355 | -0.00358 |
| 8 | diversity_selection | 9 | paired | -0.02355 | -0.00358 |
| 8 | dynamic_selection | 9 | paired | -0.17385 | -0.07357 |
| 8 | equal_weights | 9 | paired | -0.24267 | -0.09755 |
| 8 | exhaustive_selection | 9 | paired | -0.02355 | -0.00358 |
| 8 | forward_selection | 9 | paired | -0.02355 | -0.00358 |
| 8 | learned_weights | 9 | paired | -0.02355 | -0.00358 |
| 8 | stacking | 9 | paired | -0.05096 | +0.00123 |
| 8 | threshold | 9 | paired | -0.02355 | -0.00358 |
| 8 | top_k | 9 | paired | -0.02355 | -0.00358 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.18197 | -0.08059 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01367 | -0.00255 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05406 | +0.00371 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01367 | -0.00255 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01367 | -0.00255 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01367 | -0.00255 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01367 | -0.00255 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01367 | -0.00255 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01367 | -0.00255 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01367 | -0.00255 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01367 | -0.00255 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.24118 | -0.10064 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01367 | -0.00255 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1040 | 6.1932 | – | 4431872 | – |
| 2 | – | – | 38.9106 | 5.0138 | – | – | – |
| 3 | – | – | 0.1116 | 5.8458 | – | 4796416 | – |
| 4 | – | – | 58.9715 | – | backward_elimination 4.8156, best_party 5.1378, cost_aware 4.6536, diversity_selection 5.9433, dynamic_selection 24.2168, equal_weights 24.4168, exhaustive_selection 4.2120, forward_selection 4.6937, learned_weights 24.4148, stacking 20.1149, threshold 5.4848, top_k 5.4074 | 25509888 | – |
| 5 | – | – | 0.1200 | 5.0058 | – | 4870144 | – |
| 6 | – | – | 58.9664 | – | backward_elimination 4.4245, best_party 5.6224, cost_aware 4.9372, diversity_selection 4.4891, dynamic_selection 24.0577, equal_weights 22.9345, exhaustive_selection 4.2710, forward_selection 4.6179, learned_weights 21.4145, stacking 18.7086, threshold 4.6634, top_k 4.4046 | 25935872 | – |
| 7 | – | – | 38.9579 | 5.7893 | – | – | – |
| 8 | – | – | 61.5253 | – | backward_elimination 5.5659, best_party 4.4039, cost_aware 4.3729, diversity_selection 4.7729, dynamic_selection 26.1138, equal_weights 20.5128, exhaustive_selection 4.2178, forward_selection 4.8493, learned_weights 23.7396, stacking 18.4063, threshold 5.7145, top_k 4.3744 | 25362432 | – |
| 9 | – | – | 38.4189 | 5.1534 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
