# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90183 | 0.90989 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90298 | 0.91138 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90298 | 0.91138 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90183 | 0.90989 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90352 | 0.91200 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90416 | 0.91239 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90183 | 0.90989 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90183 | 0.90989 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90283 | 0.91098 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90869 | 0.91680 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90416 | 0.91239 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90183 | 0.90989 |
| 2 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 3 | unsw-nb15-binary | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90298 | 0.91138 |
| 4 | unsw-nb15-binary | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90247 | 0.91082 |
| 5 | unsw-nb15-binary | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89101 | 0.89909 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89101 | 0.89909 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89101 | 0.89909 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89101 | 0.89909 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89101 | 0.89909 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89742 | 0.90588 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90197 | 0.91099 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89101 | 0.89909 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89101 | 0.89909 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89101 | 0.89909 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89340 | 0.90152 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89488 | 0.90313 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89101 | 0.89909 |
| 7 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 8 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90186 | 0.91014 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90247 | 0.91082 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90247 | 0.91082 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90186 | 0.91014 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90538 | 0.91356 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90186 | 0.91014 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90186 | 0.91014 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90186 | 0.91014 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90510 | 0.91292 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90967 | 0.91766 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90531 | 0.91315 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90186 | 0.91014 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.01154 | +0.01139 |
| 1 | best_party | 7 | paired | +0.01270 | +0.01288 |
| 1 | cost_aware | 7 | paired | +0.01270 | +0.01288 |
| 1 | diversity_selection | 7 | paired | +0.01154 | +0.01139 |
| 1 | dynamic_selection | 7 | paired | +0.01324 | +0.01351 |
| 1 | equal_weights | 7 | paired | +0.01387 | +0.01389 |
| 1 | exhaustive_selection | 7 | paired | +0.01154 | +0.01139 |
| 1 | forward_selection | 7 | paired | +0.01154 | +0.01139 |
| 1 | learned_weights | 7 | paired | +0.01254 | +0.01249 |
| 1 | stacking | 7 | paired | +0.01841 | +0.01831 |
| 1 | threshold | 7 | paired | +0.01387 | +0.01389 |
| 1 | top_k | 7 | paired | +0.01154 | +0.01139 |
| 3 | – | 7 | paired | +0.01270 | +0.01288 |
| 4 | – | 8 | paired | +0.01253 | +0.01266 |
| 5 | – | 2 | paired | +0.00019 | +0.00013 |
| 6 | backward_elimination | 2 | paired | +0.00019 | +0.00013 |
| 6 | best_party | 2 | paired | +0.00019 | +0.00013 |
| 6 | cost_aware | 2 | paired | +0.00019 | +0.00013 |
| 6 | diversity_selection | 2 | paired | +0.00019 | +0.00013 |
| 6 | dynamic_selection | 2 | paired | +0.00660 | +0.00692 |
| 6 | equal_weights | 2 | paired | +0.01115 | +0.01203 |
| 6 | exhaustive_selection | 2 | paired | +0.00019 | +0.00013 |
| 6 | forward_selection | 2 | paired | +0.00019 | +0.00013 |
| 6 | learned_weights | 2 | paired | +0.00019 | +0.00013 |
| 6 | stacking | 2 | paired | +0.00258 | +0.00256 |
| 6 | threshold | 2 | paired | +0.00406 | +0.00417 |
| 6 | top_k | 2 | paired | +0.00019 | +0.00013 |
| 9 | backward_elimination | 8 | paired | +0.01192 | +0.01198 |
| 9 | best_party | 8 | paired | +0.01253 | +0.01266 |
| 9 | cost_aware | 8 | paired | +0.01253 | +0.01266 |
| 9 | diversity_selection | 8 | paired | +0.01192 | +0.01198 |
| 9 | dynamic_selection | 8 | paired | +0.01544 | +0.01539 |
| 9 | equal_weights | 8 | paired | +0.01192 | +0.01198 |
| 9 | exhaustive_selection | 8 | paired | +0.01192 | +0.01198 |
| 9 | forward_selection | 8 | paired | +0.01192 | +0.01198 |
| 9 | learned_weights | 8 | paired | +0.01515 | +0.01476 |
| 9 | stacking | 8 | paired | +0.01973 | +0.01950 |
| 9 | threshold | 8 | paired | +0.01537 | +0.01499 |
| 9 | top_k | 8 | paired | +0.01192 | +0.01198 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00789 | +0.00783 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01231 | +0.01263 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00847 | +0.00855 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00789 | +0.00783 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00789 | +0.00783 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00789 | +0.00783 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01357 | +0.01345 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00847 | +0.00855 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00930 | +0.00913 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01110 | +0.01102 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01176 | +0.01194 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00789 | +0.00783 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00847 | +0.00855 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.2363 | – | backward_elimination 0.8101, best_party 0.4071, cost_aware 0.4568, diversity_selection 0.7745, dynamic_selection 1.1688, equal_weights 1.1574, exhaustive_selection 0.7983, forward_selection 0.7701, learned_weights 1.3181, stacking 1.2063, threshold 1.2851, top_k 0.9604 | – | – |
| 2 | – | – | 2.4098 | 0.5364 | – | – | – |
| 3 | – | – | 0.0127 | 0.5907 | – | – | – |
| 4 | – | – | 0.0125 | 0.5135 | – | – | – |
| 5 | – | – | 0.0099 | 0.5016 | – | – | – |
| 6 | – | – | 2.2398 | – | backward_elimination 0.4961, best_party 0.4266, cost_aware 0.4182, diversity_selection 0.4179, dynamic_selection 1.2439, equal_weights 1.2296, exhaustive_selection 0.4718, forward_selection 0.4294, learned_weights 1.2979, stacking 1.2727, threshold 0.9005, top_k 0.4488 | – | – |
| 7 | – | – | 2.6251 | 0.6090 | – | – | – |
| 8 | – | – | 2.3658 | 0.5137 | – | – | – |
| 9 | – | – | 2.4668 | – | backward_elimination 1.3031, best_party 0.4359, cost_aware 0.4281, diversity_selection 1.1502, dynamic_selection 1.1919, equal_weights 1.1929, exhaustive_selection 1.2143, forward_selection 1.2113, learned_weights 1.1864, stacking 1.2445, threshold 0.8103, top_k 1.1937 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
