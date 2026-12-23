# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.21670 | 0.21702 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.24696 | 0.24863 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.21670 | 0.21702 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.24696 | 0.24863 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.24696 | 0.24863 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.30045 | 0.30417 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.24696 | 0.24863 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.24696 | 0.24863 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.24696 | 0.24863 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.21920 | 0.21775 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.24385 | 0.53920 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.24696 | 0.24863 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.24696 | 0.24863 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19850 | 0.20178 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23161 | 0.22941 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23161 | 0.22941 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23161 | 0.22941 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23161 | 0.22941 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.21580 | 0.22338 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.27157 | 0.27141 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.21580 | 0.22338 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23161 | 0.22941 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23161 | 0.22941 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23021 | 0.22822 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23468 | 0.54326 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23161 | 0.22941 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23161 | 0.22941 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.20424 | 0.21070 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19850 | 0.20178 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19850 | 0.20178 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.20424 | 0.21070 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.25462 | 0.25494 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.20424 | 0.21070 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.20424 | 0.21070 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.20424 | 0.21070 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19709 | 0.20085 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.23448 | 0.54254 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19850 | 0.20178 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.20424 | 0.21070 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.02749 | -0.02589 |
| 3 | backward_elimination | 1 | paired | +0.00276 | +0.00573 |
| 3 | best_party | 1 | paired | -0.02749 | -0.02589 |
| 3 | cost_aware | 1 | paired | +0.00276 | +0.00573 |
| 3 | diversity_selection | 1 | paired | +0.00276 | +0.00573 |
| 3 | dynamic_selection | 1 | paired | +0.05625 | +0.06126 |
| 3 | equal_weights | 1 | paired | +0.00276 | +0.00573 |
| 3 | exhaustive_selection | 1 | paired | +0.00276 | +0.00573 |
| 3 | forward_selection | 1 | paired | +0.00276 | +0.00573 |
| 3 | learned_weights | 1 | paired | -0.02499 | -0.02515 |
| 3 | stacking | 1 | paired | -0.00034 | +0.29629 |
| 3 | threshold | 1 | paired | +0.00276 | +0.00573 |
| 3 | top_k | 1 | paired | +0.00276 | +0.00573 |
| 4 | – | 9 | paired | -0.00566 | -0.00616 |
| 6 | – | 5 | paired | +0.01897 | +0.01130 |
| 7 | backward_elimination | 5 | paired | +0.01897 | +0.01130 |
| 7 | best_party | 5 | paired | +0.01897 | +0.01130 |
| 7 | cost_aware | 5 | paired | +0.01897 | +0.01130 |
| 7 | diversity_selection | 5 | paired | +0.00315 | +0.00528 |
| 7 | dynamic_selection | 5 | paired | +0.05892 | +0.05330 |
| 7 | equal_weights | 5 | paired | +0.00315 | +0.00528 |
| 7 | exhaustive_selection | 5 | paired | +0.01897 | +0.01130 |
| 7 | forward_selection | 5 | paired | +0.01897 | +0.01130 |
| 7 | learned_weights | 5 | paired | +0.01756 | +0.01012 |
| 7 | stacking | 5 | paired | +0.02203 | +0.32516 |
| 7 | threshold | 5 | paired | +0.01897 | +0.01130 |
| 7 | top_k | 5 | paired | +0.01897 | +0.01130 |
| 8 | backward_elimination | 9 | paired | +0.00008 | +0.00276 |
| 8 | best_party | 9 | paired | -0.00566 | -0.00616 |
| 8 | cost_aware | 9 | paired | -0.00566 | -0.00616 |
| 8 | diversity_selection | 9 | paired | +0.00008 | +0.00276 |
| 8 | dynamic_selection | 9 | paired | +0.05046 | +0.04700 |
| 8 | equal_weights | 9 | paired | +0.00008 | +0.00276 |
| 8 | exhaustive_selection | 9 | paired | +0.00008 | +0.00276 |
| 8 | forward_selection | 9 | paired | +0.00008 | +0.00276 |
| 8 | learned_weights | 9 | paired | -0.00707 | -0.00709 |
| 8 | stacking | 9 | paired | +0.03032 | +0.33460 |
| 8 | threshold | 9 | paired | -0.00566 | -0.00616 |
| 8 | top_k | 9 | paired | +0.00008 | +0.00276 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00536 | +0.00362 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00536 | +0.00362 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00473 | -0.00691 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00727 | +0.00660 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00200 | +0.00459 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00727 | +0.00660 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.05521 | +0.05386 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00483 | -0.00738 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00200 | +0.00459 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01734 | +0.31868 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00473 | -0.00691 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00727 | +0.00660 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00727 | +0.00660 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.7224 | 1.9572 | – | – | – |
| 2 | – | – | 0.1373 | 0.8022 | – | 23916544 | – |
| 3 | – | – | 2.4285 | – | backward_elimination 1.6959, best_party 0.7737, cost_aware 1.5946, diversity_selection 1.5603, dynamic_selection 1.6878, equal_weights 1.6201, exhaustive_selection 1.5543, forward_selection 1.4770, learned_weights 1.3476, stacking 1.6753, threshold 1.7331, top_k 1.3666 | 97755136 | – |
| 4 | – | – | 0.0468 | 0.7817 | – | 27803648 | – |
| 5 | – | – | 4.8328 | 1.2351 | – | – | – |
| 6 | – | – | 0.0620 | 0.8501 | – | 24719360 | – |
| 7 | – | – | 1.7212 | – | backward_elimination 0.8025, best_party 0.7282, cost_aware 0.8922, diversity_selection 1.6605, dynamic_selection 1.5551, equal_weights 1.6373, exhaustive_selection 0.7726, forward_selection 0.8405, learned_weights 1.6034, stacking 1.4845, threshold 0.7119, top_k 0.7735 | 95870976 | – |
| 8 | – | – | 1.5767 | – | backward_elimination 1.5138, best_party 0.8433, cost_aware 0.6526, diversity_selection 1.4597, dynamic_selection 1.4745, equal_weights 1.4438, exhaustive_selection 1.4976, forward_selection 1.4275, learned_weights 1.2824, stacking 1.4294, threshold 0.8023, top_k 1.4671 | 96079872 | – |
| 9 | – | – | 4.2701 | 1.2887 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
