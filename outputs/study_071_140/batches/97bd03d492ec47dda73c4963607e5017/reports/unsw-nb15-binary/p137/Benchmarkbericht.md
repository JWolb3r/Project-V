# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88215 | 0.89121 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90088 | 0.90859 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88722 | 0.89560 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88722 | 0.89560 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89158 | 0.89974 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89959 | 0.90748 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89828 | 0.90618 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90088 | 0.90859 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90088 | 0.90859 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88736 | 0.89573 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90061 | 0.90858 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89828 | 0.90618 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90088 | 0.90859 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89484 | 0.90305 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88528 | 0.89375 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88528 | 0.89375 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89095 | 0.89908 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89489 | 0.90308 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89667 | 0.90483 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89484 | 0.90305 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89484 | 0.90305 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88729 | 0.89571 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89719 | 0.90548 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89667 | 0.90483 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89484 | 0.90305 |
| 4 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 5 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90040 | 0.90853 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89521 | 0.90347 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89521 | 0.90347 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90040 | 0.90853 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90134 | 0.90994 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90391 | 0.91244 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90040 | 0.90853 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90040 | 0.90853 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89521 | 0.90347 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90169 | 0.90990 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90391 | 0.91244 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90040 | 0.90853 |
| 7 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 8 | unsw-nb15-binary | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88684 | 0.89684 |
| 9 | unsw-nb15-binary | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88722 | 0.89560 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.00867 | -0.00775 |
| 2 | backward_elimination | 5 | paired | +0.01060 | +0.01009 |
| 2 | best_party | 5 | paired | -0.00306 | -0.00290 |
| 2 | cost_aware | 5 | paired | -0.00306 | -0.00290 |
| 2 | diversity_selection | 5 | paired | +0.00129 | +0.00124 |
| 2 | dynamic_selection | 5 | paired | +0.00930 | +0.00899 |
| 2 | equal_weights | 5 | paired | +0.00800 | +0.00769 |
| 2 | exhaustive_selection | 5 | paired | +0.01060 | +0.01009 |
| 2 | forward_selection | 5 | paired | +0.01060 | +0.01009 |
| 2 | learned_weights | 5 | paired | -0.00293 | -0.00277 |
| 2 | stacking | 5 | paired | +0.01033 | +0.01009 |
| 2 | threshold | 5 | paired | +0.00800 | +0.00769 |
| 2 | top_k | 5 | paired | +0.01060 | +0.01009 |
| 3 | backward_elimination | 4 | paired | +0.00402 | +0.00408 |
| 3 | best_party | 4 | paired | -0.00554 | -0.00521 |
| 3 | cost_aware | 4 | paired | -0.00554 | -0.00521 |
| 3 | diversity_selection | 4 | paired | +0.00013 | +0.00011 |
| 3 | dynamic_selection | 4 | paired | +0.00408 | +0.00412 |
| 3 | equal_weights | 4 | paired | +0.00586 | +0.00587 |
| 3 | exhaustive_selection | 4 | paired | +0.00402 | +0.00408 |
| 3 | forward_selection | 4 | paired | +0.00402 | +0.00408 |
| 3 | learned_weights | 4 | paired | -0.00352 | -0.00325 |
| 3 | stacking | 4 | paired | +0.00638 | +0.00651 |
| 3 | threshold | 4 | paired | +0.00586 | +0.00587 |
| 3 | top_k | 4 | paired | +0.00402 | +0.00408 |
| 6 | backward_elimination | 7 | paired | +0.01045 | +0.01037 |
| 6 | best_party | 7 | paired | +0.00527 | +0.00531 |
| 6 | cost_aware | 7 | paired | +0.00527 | +0.00531 |
| 6 | diversity_selection | 7 | paired | +0.01045 | +0.01037 |
| 6 | dynamic_selection | 7 | paired | +0.01140 | +0.01178 |
| 6 | equal_weights | 7 | paired | +0.01396 | +0.01428 |
| 6 | exhaustive_selection | 7 | paired | +0.01045 | +0.01037 |
| 6 | forward_selection | 7 | paired | +0.01045 | +0.01037 |
| 6 | learned_weights | 7 | paired | +0.00527 | +0.00531 |
| 6 | stacking | 7 | paired | +0.01175 | +0.01173 |
| 6 | threshold | 7 | paired | +0.01396 | +0.01428 |
| 6 | top_k | 7 | paired | +0.01045 | +0.01037 |
| 8 | – | 7 | paired | -0.00310 | -0.00133 |
| 9 | – | 5 | paired | -0.00306 | -0.00290 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00836 | +0.00818 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00826 | +0.00829 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00836 | +0.00818 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00836 | +0.00818 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00039 | -0.00024 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00111 | -0.00093 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00927 | +0.00928 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00396 | +0.00391 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00948 | +0.00944 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00111 | -0.00093 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00836 | +0.00818 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00494 | -0.00399 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00927 | +0.00928 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0091 | 0.4400 | – | – | – |
| 2 | – | – | 2.2076 | – | backward_elimination 0.8646, best_party 0.4137, cost_aware 0.3899, diversity_selection 0.7773, dynamic_selection 1.1781, equal_weights 1.1512, exhaustive_selection 0.7773, forward_selection 0.8245, learned_weights 1.1650, stacking 1.1792, threshold 1.2201, top_k 0.8986 | – | – |
| 3 | – | – | 2.2745 | – | backward_elimination 0.8431, best_party 0.4337, cost_aware 0.4196, diversity_selection 0.8280, dynamic_selection 1.3985, equal_weights 1.2243, exhaustive_selection 0.8273, forward_selection 0.8568, learned_weights 1.2786, stacking 1.4300, threshold 1.3167, top_k 0.8339 | – | – |
| 4 | – | – | 2.3782 | 0.5277 | – | – | – |
| 5 | – | – | 2.3497 | 0.5326 | – | – | – |
| 6 | – | – | 2.3146 | – | backward_elimination 0.8356, best_party 0.4261, cost_aware 0.4042, diversity_selection 0.7830, dynamic_selection 1.2713, equal_weights 1.1654, exhaustive_selection 0.8129, forward_selection 0.8140, learned_weights 1.1933, stacking 1.2340, threshold 1.1890, top_k 0.8091 | – | – |
| 7 | – | – | 2.4320 | 0.5407 | – | – | – |
| 8 | – | – | 0.0090 | 0.4663 | – | – | – |
| 9 | – | – | 0.0100 | 0.4604 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
