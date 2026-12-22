# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51251 | 0.76169 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51251 | 0.76169 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51251 | 0.76169 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51251 | 0.76169 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46700 | 0.74392 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47067 | 0.75854 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51251 | 0.76169 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51251 | 0.76169 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51251 | 0.76169 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46554 | 0.76640 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51251 | 0.76169 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51251 | 0.76169 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51251 | 0.76169 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51232 | 0.76763 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51232 | 0.76763 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51232 | 0.76763 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51232 | 0.76763 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.44331 | 0.73930 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.45826 | 0.74832 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51232 | 0.76763 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51232 | 0.76763 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50514 | 0.76585 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46519 | 0.76364 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51232 | 0.76763 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51232 | 0.76763 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51232 | 0.76763 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52916 | 0.77182 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52916 | 0.77182 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52916 | 0.77182 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52916 | 0.77182 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.45860 | 0.72865 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47906 | 0.74610 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52916 | 0.77182 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52916 | 0.77182 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52734 | 0.77163 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46918 | 0.76751 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52916 | 0.77182 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52916 | 0.77182 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 9 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52916 | 0.77182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.00266 | -0.00037 |
| 1 | best_party | 8 | paired | -0.00266 | -0.00037 |
| 1 | cost_aware | 8 | paired | -0.00266 | -0.00037 |
| 1 | diversity_selection | 8 | paired | -0.00266 | -0.00037 |
| 1 | dynamic_selection | 8 | paired | -0.04817 | -0.01815 |
| 1 | equal_weights | 8 | paired | -0.04450 | -0.00352 |
| 1 | exhaustive_selection | 8 | paired | -0.00266 | -0.00037 |
| 1 | forward_selection | 8 | paired | -0.00266 | -0.00037 |
| 1 | learned_weights | 8 | paired | -0.00266 | -0.00037 |
| 1 | stacking | 8 | paired | -0.04964 | +0.00434 |
| 1 | threshold | 8 | paired | -0.00266 | -0.00037 |
| 1 | top_k | 8 | paired | -0.00266 | -0.00037 |
| 2 | – | 8 | paired | -0.00266 | -0.00037 |
| 3 | backward_elimination | 5 | paired | -0.00821 | +0.00673 |
| 3 | best_party | 5 | paired | -0.00821 | +0.00673 |
| 3 | cost_aware | 5 | paired | -0.00821 | +0.00673 |
| 3 | diversity_selection | 5 | paired | -0.00821 | +0.00673 |
| 3 | dynamic_selection | 5 | paired | -0.07721 | -0.02160 |
| 3 | equal_weights | 5 | paired | -0.06226 | -0.01258 |
| 3 | exhaustive_selection | 5 | paired | -0.00821 | +0.00673 |
| 3 | forward_selection | 5 | paired | -0.00821 | +0.00673 |
| 3 | learned_weights | 5 | paired | -0.01538 | +0.00495 |
| 3 | stacking | 5 | paired | -0.05533 | +0.00274 |
| 3 | threshold | 5 | paired | -0.00821 | +0.00673 |
| 3 | top_k | 5 | paired | -0.00821 | +0.00673 |
| 4 | – | 5 | paired | -0.00821 | +0.00673 |
| 6 | backward_elimination | 7 | paired | +0.00780 | +0.01056 |
| 6 | best_party | 7 | paired | +0.00780 | +0.01056 |
| 6 | cost_aware | 7 | paired | +0.00780 | +0.01056 |
| 6 | diversity_selection | 7 | paired | +0.00780 | +0.01056 |
| 6 | dynamic_selection | 7 | paired | -0.06275 | -0.03261 |
| 6 | equal_weights | 7 | paired | -0.04230 | -0.01516 |
| 6 | exhaustive_selection | 7 | paired | +0.00780 | +0.01056 |
| 6 | forward_selection | 7 | paired | +0.00780 | +0.01056 |
| 6 | learned_weights | 7 | paired | +0.00599 | +0.01037 |
| 6 | stacking | 7 | paired | -0.05218 | +0.00625 |
| 6 | threshold | 7 | paired | +0.00780 | +0.01056 |
| 6 | top_k | 7 | paired | +0.00780 | +0.01056 |
| 9 | – | 7 | paired | +0.00780 | +0.01056 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00102 | +0.00564 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00102 | +0.00564 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00102 | +0.00564 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06271 | -0.02412 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00402 | +0.00498 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00102 | +0.00564 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04969 | -0.01042 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00102 | +0.00564 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00102 | +0.00564 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00102 | +0.00564 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05238 | +0.00444 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00102 | +0.00564 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00102 | +0.00564 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 19.3256 | – | backward_elimination 1.9586, best_party 1.7917, cost_aware 1.8473, diversity_selection 1.7450, dynamic_selection 3.4875, equal_weights 3.4754, exhaustive_selection 1.7942, forward_selection 1.7977, learned_weights 3.5215, stacking 3.5411, threshold 1.7632, top_k 1.7531 | – | – |
| 2 | – | – | 0.0232 | 2.0546 | – | – | – |
| 3 | – | – | 19.7853 | – | backward_elimination 1.7569, best_party 1.7508, cost_aware 1.8104, diversity_selection 1.8707, dynamic_selection 3.6311, equal_weights 3.5739, exhaustive_selection 1.7901, forward_selection 1.7861, learned_weights 3.4351, stacking 3.6242, threshold 1.8036, top_k 1.8199 | – | – |
| 4 | – | – | 0.0227 | 2.0814 | – | – | – |
| 5 | – | – | 19.3978 | 2.1035 | – | – | – |
| 6 | – | – | 20.3037 | – | backward_elimination 1.8669, best_party 1.8848, cost_aware 1.8098, diversity_selection 1.7833, dynamic_selection 3.4409, equal_weights 3.6285, exhaustive_selection 1.7819, forward_selection 1.8379, learned_weights 3.5411, stacking 3.5405, threshold 1.8333, top_k 1.8374 | – | – |
| 7 | – | – | 19.9172 | 2.1664 | – | – | – |
| 8 | – | – | 19.3641 | 2.1295 | – | – | – |
| 9 | – | – | 0.0311 | 2.1529 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
