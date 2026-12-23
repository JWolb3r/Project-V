# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82579 | 0.83709 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.75212 | 0.76271 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83218 | 0.84404 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83218 | 0.84404 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81692 | 0.82719 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80872 | 0.81855 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83218 | 0.84404 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83218 | 0.84404 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83199 | 0.84386 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85234 | 0.86464 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82579 | 0.83709 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82579 | 0.83709 |
| 4 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 5 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67236 | 0.69049 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81105 | 0.82096 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.77477 | 0.78468 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81688 | 0.82770 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81105 | 0.82096 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81691 | 0.82769 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78713 | 0.79542 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81105 | 0.82096 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81105 | 0.82096 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83432 | 0.84778 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83646 | 0.84835 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81105 | 0.82096 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81105 | 0.82096 |
| 7 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79233 | 0.82306 |
| 8 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.65202 | 0.66955 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80635 | 0.81602 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81088 | 0.82549 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81088 | 0.82549 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82301 | 0.83480 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80498 | 0.81590 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80635 | 0.81602 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82301 | 0.83480 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82301 | 0.83480 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81575 | 0.83018 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83378 | 0.84560 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81088 | 0.82549 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81088 | 0.82549 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | -0.04022 | -0.03810 |
| 3 | best_party | 2 | paired | -0.11389 | -0.11248 |
| 3 | cost_aware | 2 | paired | -0.03383 | -0.03116 |
| 3 | diversity_selection | 2 | paired | -0.03383 | -0.03116 |
| 3 | dynamic_selection | 2 | paired | -0.04909 | -0.04800 |
| 3 | equal_weights | 2 | paired | -0.05729 | -0.05664 |
| 3 | exhaustive_selection | 2 | paired | -0.03383 | -0.03116 |
| 3 | forward_selection | 2 | paired | -0.03383 | -0.03116 |
| 3 | learned_weights | 2 | paired | -0.03402 | -0.03133 |
| 3 | stacking | 2 | paired | -0.01367 | -0.01055 |
| 3 | threshold | 2 | paired | -0.04022 | -0.03810 |
| 3 | top_k | 2 | paired | -0.04022 | -0.03810 |
| 5 | – | 4 | paired | -0.19348 | -0.18465 |
| 6 | backward_elimination | 4 | paired | -0.05479 | -0.05418 |
| 6 | best_party | 4 | paired | -0.09107 | -0.09046 |
| 6 | cost_aware | 4 | paired | -0.04896 | -0.04744 |
| 6 | diversity_selection | 4 | paired | -0.05479 | -0.05418 |
| 6 | dynamic_selection | 4 | paired | -0.04893 | -0.04745 |
| 6 | equal_weights | 4 | paired | -0.07871 | -0.07972 |
| 6 | exhaustive_selection | 4 | paired | -0.05479 | -0.05418 |
| 6 | forward_selection | 4 | paired | -0.05479 | -0.05418 |
| 6 | learned_weights | 4 | paired | -0.03152 | -0.02736 |
| 6 | stacking | 4 | paired | -0.02938 | -0.02679 |
| 6 | threshold | 4 | paired | -0.05479 | -0.05418 |
| 6 | top_k | 4 | paired | -0.05479 | -0.05418 |
| 7 | – | 2 | paired | -0.07368 | -0.05213 |
| 8 | – | 1 | paired | -0.21416 | -0.20584 |
| 9 | backward_elimination | 1 | paired | -0.05983 | -0.05938 |
| 9 | best_party | 1 | paired | -0.05529 | -0.04990 |
| 9 | cost_aware | 1 | paired | -0.05529 | -0.04990 |
| 9 | diversity_selection | 1 | paired | -0.04317 | -0.04060 |
| 9 | dynamic_selection | 1 | paired | -0.06120 | -0.05949 |
| 9 | equal_weights | 1 | paired | -0.05983 | -0.05938 |
| 9 | exhaustive_selection | 1 | paired | -0.04317 | -0.04060 |
| 9 | forward_selection | 1 | paired | -0.04317 | -0.04060 |
| 9 | learned_weights | 1 | paired | -0.05043 | -0.04521 |
| 9 | stacking | 1 | paired | -0.03240 | -0.02979 |
| 9 | threshold | 1 | paired | -0.05529 | -0.04990 |
| 9 | top_k | 1 | paired | -0.05529 | -0.04990 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05161 | -0.05055 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05308 | -0.05165 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03866 | -0.03464 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04393 | -0.04198 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06528 | -0.06524 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05010 | -0.04739 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.08675 | -0.08428 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04393 | -0.04198 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02515 | -0.02238 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.16044 | -0.14754 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04393 | -0.04198 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04603 | -0.04283 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05010 | -0.04739 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.4010 | 0.3849 | – | – | – |
| 2 | – | – | 5.9286 | 0.3989 | – | – | – |
| 3 | – | – | 2.4834 | – | backward_elimination 1.1141, best_party 0.2545, cost_aware 0.5292, diversity_selection 0.5643, dynamic_selection 1.2801, equal_weights 1.3465, exhaustive_selection 0.4975, forward_selection 0.5205, learned_weights 1.2877, stacking 1.2602, threshold 1.0277, top_k 1.0673 | – | – |
| 4 | – | – | 9.7034 | 0.3976 | – | – | – |
| 5 | – | – | 0.0084 | 0.3000 | – | – | – |
| 6 | – | – | 2.6257 | – | backward_elimination 0.9675, best_party 0.2947, cost_aware 0.7060, diversity_selection 1.0343, dynamic_selection 1.3136, equal_weights 1.2578, exhaustive_selection 1.1734, forward_selection 1.0206, learned_weights 1.2699, stacking 1.2088, threshold 0.9279, top_k 1.0333 | – | – |
| 7 | – | – | 0.0075 | 0.2898 | – | – | – |
| 8 | – | – | 0.0146 | 0.4064 | – | – | – |
| 9 | – | – | 2.3524 | – | backward_elimination 1.2207, best_party 0.2585, cost_aware 0.2316, diversity_selection 0.4881, dynamic_selection 1.1910, equal_weights 1.1963, exhaustive_selection 0.4800, forward_selection 0.4872, learned_weights 1.2261, stacking 1.3087, threshold 0.2599, top_k 0.2305 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
