# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51767 | 0.76786 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51767 | 0.76786 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51767 | 0.76786 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51767 | 0.76786 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.45302 | 0.73898 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.45860 | 0.75195 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51767 | 0.76786 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51767 | 0.76786 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.50421 | 0.76576 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.45862 | 0.77275 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51767 | 0.76786 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51767 | 0.76786 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51304 | 0.76696 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51767 | 0.76786 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52424 | 0.76613 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52424 | 0.76613 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52424 | 0.76613 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51406 | 0.76683 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49042 | 0.76077 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51406 | 0.76683 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52424 | 0.76613 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52424 | 0.76613 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51921 | 0.76673 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48363 | 0.77464 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51406 | 0.76683 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.52424 | 0.76613 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.50401 | 0.75938 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.50401 | 0.75938 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.50401 | 0.75938 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.50401 | 0.75938 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.50401 | 0.75938 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.44675 | 0.75523 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47282 | 0.76035 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.50401 | 0.75938 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.50401 | 0.75938 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.50382 | 0.75920 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.46816 | 0.76640 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.50401 | 0.75938 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.50401 | 0.75938 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.00369 | +0.00660 |
| 1 | best_party | 8 | paired | -0.00369 | +0.00660 |
| 1 | cost_aware | 8 | paired | -0.00369 | +0.00660 |
| 1 | diversity_selection | 8 | paired | -0.00369 | +0.00660 |
| 1 | dynamic_selection | 8 | paired | -0.06834 | -0.02228 |
| 1 | equal_weights | 8 | paired | -0.06275 | -0.00931 |
| 1 | exhaustive_selection | 8 | paired | -0.00369 | +0.00660 |
| 1 | forward_selection | 8 | paired | -0.00369 | +0.00660 |
| 1 | learned_weights | 8 | paired | -0.01714 | +0.00450 |
| 1 | stacking | 8 | paired | -0.06273 | +0.01149 |
| 1 | threshold | 8 | paired | -0.00369 | +0.00660 |
| 1 | top_k | 8 | paired | -0.00369 | +0.00660 |
| 2 | – | 3 | paired | -0.00748 | +0.00606 |
| 4 | – | 8 | paired | -0.00369 | +0.00660 |
| 5 | backward_elimination | 3 | paired | +0.00372 | +0.00523 |
| 5 | best_party | 3 | paired | +0.00372 | +0.00523 |
| 5 | cost_aware | 3 | paired | +0.00372 | +0.00523 |
| 5 | diversity_selection | 3 | paired | -0.00646 | +0.00593 |
| 5 | dynamic_selection | 3 | paired | -0.03011 | -0.00013 |
| 5 | equal_weights | 3 | paired | -0.00646 | +0.00593 |
| 5 | exhaustive_selection | 3 | paired | +0.00372 | +0.00523 |
| 5 | forward_selection | 3 | paired | +0.00372 | +0.00523 |
| 5 | learned_weights | 3 | paired | -0.00131 | +0.00583 |
| 5 | stacking | 3 | paired | -0.03689 | +0.01374 |
| 5 | threshold | 3 | paired | -0.00646 | +0.00593 |
| 5 | top_k | 3 | paired | +0.00372 | +0.00523 |
| 6 | – | 9 | paired | -0.01116 | -0.00269 |
| 7 | backward_elimination | 9 | paired | -0.01116 | -0.00269 |
| 7 | best_party | 9 | paired | -0.01116 | -0.00269 |
| 7 | cost_aware | 9 | paired | -0.01116 | -0.00269 |
| 7 | diversity_selection | 9 | paired | -0.01116 | -0.00269 |
| 7 | dynamic_selection | 9 | paired | -0.06842 | -0.00684 |
| 7 | equal_weights | 9 | paired | -0.04235 | -0.00172 |
| 7 | exhaustive_selection | 9 | paired | -0.01116 | -0.00269 |
| 7 | forward_selection | 9 | paired | -0.01116 | -0.00269 |
| 7 | learned_weights | 9 | paired | -0.01135 | -0.00286 |
| 7 | stacking | 9 | paired | -0.04701 | +0.00434 |
| 7 | threshold | 9 | paired | -0.01116 | -0.00269 |
| 7 | top_k | 9 | paired | -0.01116 | -0.00269 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04888 | +0.00986 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05562 | -0.00975 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00710 | +0.00328 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00710 | +0.00328 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00371 | +0.00305 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00371 | +0.00305 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00744 | +0.00332 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03719 | -0.00170 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00371 | +0.00305 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00371 | +0.00305 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00993 | +0.00249 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00371 | +0.00305 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00371 | +0.00305 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 19.8493 | – | backward_elimination 1.9659, best_party 2.0157, cost_aware 1.9565, diversity_selection 2.1483, dynamic_selection 3.9581, equal_weights 3.8904, exhaustive_selection 1.9879, forward_selection 1.9678, learned_weights 3.7701, stacking 3.9125, threshold 1.9977, top_k 2.0194 | – | – |
| 2 | – | – | 0.0258 | 1.9776 | – | – | – |
| 3 | – | – | 18.5657 | 2.0061 | – | – | – |
| 4 | – | – | 0.0225 | 2.0283 | – | – | – |
| 5 | – | – | 19.5647 | – | backward_elimination 1.9652, best_party 1.9773, cost_aware 1.9150, diversity_selection 3.9359, dynamic_selection 3.9229, equal_weights 4.1579, exhaustive_selection 2.2006, forward_selection 1.9766, learned_weights 4.3949, stacking 3.7414, threshold 3.7467, top_k 1.8015 | – | – |
| 6 | – | – | 0.0198 | 1.9193 | – | – | – |
| 7 | – | – | 18.8947 | – | backward_elimination 1.9186, best_party 1.8738, cost_aware 1.7642, diversity_selection 1.7677, dynamic_selection 3.6074, equal_weights 3.5654, exhaustive_selection 1.7953, forward_selection 1.7937, learned_weights 3.5804, stacking 3.5420, threshold 1.7620, top_k 1.7889 | – | – |
| 8 | – | – | 19.7639 | 2.1635 | – | – | – |
| 9 | – | – | 18.5426 | 1.9315 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
