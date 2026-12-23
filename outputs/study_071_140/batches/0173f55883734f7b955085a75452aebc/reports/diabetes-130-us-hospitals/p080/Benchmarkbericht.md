# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32879 | 0.56781 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32879 | 0.56781 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32879 | 0.56781 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32879 | 0.56781 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.25364 | 0.54929 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.25599 | 0.54963 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32879 | 0.56781 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32879 | 0.56781 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.30252 | 0.56486 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.38391 | 0.58776 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32879 | 0.56781 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32879 | 0.56781 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26339 | 0.55116 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.23844 | 0.54071 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35290 | 0.57360 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35290 | 0.57360 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35290 | 0.57360 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35290 | 0.57360 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.25582 | 0.54693 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26439 | 0.55035 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35290 | 0.57360 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35290 | 0.57360 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33152 | 0.57125 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.38347 | 0.58402 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35290 | 0.57360 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35290 | 0.57360 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.30602 | 0.55604 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.30602 | 0.55604 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.30602 | 0.55604 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.30602 | 0.55604 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.25390 | 0.54889 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26366 | 0.55219 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.30602 | 0.55604 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.30602 | 0.55604 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26371 | 0.55200 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.38221 | 0.58645 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.28113 | 0.55343 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.30602 | 0.55604 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.27431 | 0.55496 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.03248 | +0.00596 |
| 1 | best_party | 2 | paired | +0.03248 | +0.00596 |
| 1 | cost_aware | 2 | paired | +0.03248 | +0.00596 |
| 1 | diversity_selection | 2 | paired | +0.03248 | +0.00596 |
| 1 | dynamic_selection | 2 | paired | -0.04267 | -0.01256 |
| 1 | equal_weights | 2 | paired | -0.04032 | -0.01222 |
| 1 | exhaustive_selection | 2 | paired | +0.03248 | +0.00596 |
| 1 | forward_selection | 2 | paired | +0.03248 | +0.00596 |
| 1 | learned_weights | 2 | paired | +0.00621 | +0.00301 |
| 1 | stacking | 2 | paired | +0.08760 | +0.02591 |
| 1 | threshold | 2 | paired | +0.03248 | +0.00596 |
| 1 | top_k | 2 | paired | +0.03248 | +0.00596 |
| 3 | – | 2 | paired | -0.03291 | -0.01069 |
| 4 | – | 8 | paired | -0.06796 | -0.02383 |
| 6 | backward_elimination | 8 | paired | +0.04650 | +0.00905 |
| 6 | best_party | 8 | paired | +0.04650 | +0.00905 |
| 6 | cost_aware | 8 | paired | +0.04650 | +0.00905 |
| 6 | diversity_selection | 8 | paired | +0.04650 | +0.00905 |
| 6 | dynamic_selection | 8 | paired | -0.05058 | -0.01762 |
| 6 | equal_weights | 8 | paired | -0.04201 | -0.01419 |
| 6 | exhaustive_selection | 8 | paired | +0.04650 | +0.00905 |
| 6 | forward_selection | 8 | paired | +0.04650 | +0.00905 |
| 6 | learned_weights | 8 | paired | +0.02512 | +0.00670 |
| 6 | stacking | 8 | paired | +0.07707 | +0.01948 |
| 6 | threshold | 8 | paired | +0.04650 | +0.00905 |
| 6 | top_k | 8 | paired | +0.04650 | +0.00905 |
| 7 | backward_elimination | 5 | paired | -0.00642 | -0.01392 |
| 7 | best_party | 5 | paired | -0.00642 | -0.01392 |
| 7 | cost_aware | 5 | paired | -0.00642 | -0.01392 |
| 7 | diversity_selection | 5 | paired | -0.00642 | -0.01392 |
| 7 | dynamic_selection | 5 | paired | -0.05854 | -0.02107 |
| 7 | equal_weights | 5 | paired | -0.04878 | -0.01777 |
| 7 | exhaustive_selection | 5 | paired | -0.00642 | -0.01392 |
| 7 | forward_selection | 5 | paired | -0.00642 | -0.01392 |
| 7 | learned_weights | 5 | paired | -0.04872 | -0.01797 |
| 7 | stacking | 5 | paired | +0.06977 | +0.01648 |
| 7 | threshold | 5 | paired | -0.03131 | -0.01653 |
| 7 | top_k | 5 | paired | -0.00642 | -0.01392 |
| 9 | – | 5 | paired | -0.03813 | -0.01500 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00580 | -0.00275 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.02419 | +0.00037 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.07815 | +0.02062 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.02419 | +0.00037 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05060 | -0.01708 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04370 | -0.01473 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.02419 | +0.00037 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04633 | -0.01651 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.02419 | +0.00037 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01589 | -0.00051 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.02419 | +0.00037 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.02419 | +0.00037 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.02419 | +0.00037 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.5035 | – | backward_elimination 0.2180, best_party 0.2091, cost_aware 0.2146, diversity_selection 0.2118, dynamic_selection 0.6368, equal_weights 0.5754, exhaustive_selection 0.2017, forward_selection 0.1976, learned_weights 0.5752, stacking 0.5940, threshold 0.3357, top_k 0.2958 | – | – |
| 2 | – | – | 8.0751 | 0.4745 | – | – | – |
| 3 | – | – | 0.0598 | 0.3819 | – | – | – |
| 4 | – | – | 0.0507 | 0.3477 | – | – | – |
| 5 | – | – | 8.9258 | 0.4234 | – | – | – |
| 6 | – | – | 10.0515 | – | backward_elimination 0.2164, best_party 0.2154, cost_aware 0.2279, diversity_selection 0.2442, dynamic_selection 0.7245, equal_weights 0.7013, exhaustive_selection 0.2148, forward_selection 0.2150, learned_weights 0.6746, stacking 0.6910, threshold 0.2542, top_k 0.2195 | – | – |
| 7 | – | – | 11.1850 | – | backward_elimination 0.2883, best_party 0.2489, cost_aware 0.3088, diversity_selection 0.3431, dynamic_selection 0.6805, equal_weights 0.6414, exhaustive_selection 0.2468, forward_selection 0.2187, learned_weights 0.6250, stacking 0.6377, threshold 0.4515, top_k 0.2726 | – | – |
| 8 | – | – | 9.0639 | 0.4294 | – | – | – |
| 9 | – | – | 0.0359 | 0.2235 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
