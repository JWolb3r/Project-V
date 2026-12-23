# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89417 | 0.90240 |
| 2 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 3 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 4 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 5 | unsw-nb15-binary | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89183 | 0.89993 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90417 | 0.91226 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90438 | 0.91277 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90438 | 0.91277 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89994 | 0.90823 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89972 | 0.90810 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89290 | 0.90130 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90417 | 0.91226 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90417 | 0.91226 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90461 | 0.91276 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90701 | 0.91530 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90417 | 0.91226 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90417 | 0.91226 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89183 | 0.89993 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89183 | 0.89993 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89183 | 0.89993 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89332 | 0.90161 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89966 | 0.90946 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89604 | 0.90591 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89183 | 0.89993 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89183 | 0.89993 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89183 | 0.89993 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89496 | 0.90314 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89183 | 0.89993 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89183 | 0.89993 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89417 | 0.90240 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89417 | 0.90240 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89417 | 0.90240 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89345 | 0.90176 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89633 | 0.90599 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89063 | 0.90078 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89417 | 0.90240 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89417 | 0.90240 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89417 | 0.90240 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89581 | 0.90407 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89417 | 0.90240 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89417 | 0.90240 |
| 9 | unsw-nb15-binary | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90438 | 0.91277 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | +0.00423 | +0.00424 |
| 5 | – | 2 | paired | +0.00101 | +0.00096 |
| 6 | backward_elimination | 3 | paired | +0.01388 | +0.01377 |
| 6 | best_party | 3 | paired | +0.01410 | +0.01428 |
| 6 | cost_aware | 3 | paired | +0.01410 | +0.01428 |
| 6 | diversity_selection | 3 | paired | +0.00965 | +0.00974 |
| 6 | dynamic_selection | 3 | paired | +0.00944 | +0.00960 |
| 6 | equal_weights | 3 | paired | +0.00261 | +0.00281 |
| 6 | exhaustive_selection | 3 | paired | +0.01388 | +0.01377 |
| 6 | forward_selection | 3 | paired | +0.01388 | +0.01377 |
| 6 | learned_weights | 3 | paired | +0.01433 | +0.01427 |
| 6 | stacking | 3 | paired | +0.01673 | +0.01681 |
| 6 | threshold | 3 | paired | +0.01388 | +0.01377 |
| 6 | top_k | 3 | paired | +0.01388 | +0.01377 |
| 7 | backward_elimination | 2 | paired | +0.00101 | +0.00096 |
| 7 | best_party | 2 | paired | +0.00101 | +0.00096 |
| 7 | cost_aware | 2 | paired | +0.00101 | +0.00096 |
| 7 | diversity_selection | 2 | paired | +0.00250 | +0.00265 |
| 7 | dynamic_selection | 2 | paired | +0.00884 | +0.01049 |
| 7 | equal_weights | 2 | paired | +0.00522 | +0.00695 |
| 7 | exhaustive_selection | 2 | paired | +0.00101 | +0.00096 |
| 7 | forward_selection | 2 | paired | +0.00101 | +0.00096 |
| 7 | learned_weights | 2 | paired | +0.00101 | +0.00096 |
| 7 | stacking | 2 | paired | +0.00414 | +0.00417 |
| 7 | threshold | 2 | paired | +0.00101 | +0.00096 |
| 7 | top_k | 2 | paired | +0.00101 | +0.00096 |
| 8 | backward_elimination | 4 | paired | +0.00423 | +0.00424 |
| 8 | best_party | 4 | paired | +0.00423 | +0.00424 |
| 8 | cost_aware | 4 | paired | +0.00423 | +0.00424 |
| 8 | diversity_selection | 4 | paired | +0.00350 | +0.00360 |
| 8 | dynamic_selection | 4 | paired | +0.00639 | +0.00783 |
| 8 | equal_weights | 4 | paired | +0.00069 | +0.00262 |
| 8 | exhaustive_selection | 4 | paired | +0.00423 | +0.00424 |
| 8 | forward_selection | 4 | paired | +0.00423 | +0.00424 |
| 8 | learned_weights | 4 | paired | +0.00423 | +0.00424 |
| 8 | stacking | 4 | paired | +0.00587 | +0.00590 |
| 8 | threshold | 4 | paired | +0.00423 | +0.00424 |
| 8 | top_k | 4 | paired | +0.00423 | +0.00424 |
| 9 | – | 3 | paired | +0.01410 | +0.01428 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00637 | +0.00632 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00645 | +0.00649 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00522 | +0.00533 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00645 | +0.00649 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00891 | +0.00896 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00637 | +0.00632 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00652 | +0.00649 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00284 | +0.00412 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00822 | +0.00931 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00637 | +0.00632 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00637 | +0.00632 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00637 | +0.00632 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00645 | +0.00649 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1096 | 1.3412 | – | 3096576 | – |
| 2 | – | – | 5.9265 | 2.7950 | – | – | – |
| 3 | – | – | 4.3441 | 2.0903 | – | – | – |
| 4 | – | – | 5.2657 | 1.6624 | – | – | – |
| 5 | – | – | 0.1041 | 1.3570 | – | 4030464 | – |
| 6 | – | – | 5.8414 | – | backward_elimination 2.4284, best_party 1.5585, cost_aware 1.3782, diversity_selection 4.2586, dynamic_selection 7.6773, equal_weights 8.5324, exhaustive_selection 2.3178, forward_selection 2.6893, learned_weights 7.0130, stacking 8.3501, threshold 3.2048, top_k 2.6313 | 23322624 | – |
| 7 | – | – | 6.0008 | – | backward_elimination 1.5750, best_party 1.1972, cost_aware 1.1638, diversity_selection 2.4071, dynamic_selection 5.2697, equal_weights 6.7399, exhaustive_selection 1.2586, forward_selection 1.2555, learned_weights 7.0413, stacking 6.2345, threshold 1.4247, top_k 1.3975 | 23494656 | – |
| 8 | – | – | 6.2539 | – | backward_elimination 1.9256, best_party 1.1252, cost_aware 1.4007, diversity_selection 3.2555, dynamic_selection 9.0868, equal_weights 6.3735, exhaustive_selection 1.2275, forward_selection 1.5592, learned_weights 7.5757, stacking 7.2800, threshold 1.8323, top_k 1.7124 | 24952832 | – |
| 9 | – | – | 0.1531 | 2.2560 | – | 3411968 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
