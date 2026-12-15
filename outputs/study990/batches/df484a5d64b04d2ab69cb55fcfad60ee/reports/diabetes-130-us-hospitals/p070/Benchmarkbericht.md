# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29565 | 0.56141 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31304 | 0.57001 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29035 | 0.55725 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29035 | 0.55725 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29035 | 0.55725 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29035 | 0.55725 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29035 | 0.55725 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.25525 | 0.54722 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26287 | 0.54937 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29035 | 0.55725 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29035 | 0.55725 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29035 | 0.55725 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38946 | 0.58764 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26287 | 0.54937 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29035 | 0.55725 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30811 | 0.56626 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30811 | 0.56626 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30811 | 0.56626 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30811 | 0.56626 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.25463 | 0.54982 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26951 | 0.55486 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30811 | 0.56626 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30811 | 0.56626 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30811 | 0.56626 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38357 | 0.58699 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26951 | 0.55486 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30811 | 0.56626 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30811 | 0.56626 |
| 7 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30626 | 0.56435 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30992 | 0.56555 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30992 | 0.56555 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30992 | 0.56555 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30992 | 0.56555 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.25864 | 0.55013 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26918 | 0.55407 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30992 | 0.56555 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30992 | 0.56555 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30992 | 0.56555 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38480 | 0.58515 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30992 | 0.56555 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30992 | 0.56555 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30992 | 0.56555 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 7 | paired | -0.01591 | -0.00710 |
| 4 | backward_elimination | 7 | paired | -0.01591 | -0.00710 |
| 4 | best_party | 7 | paired | -0.01591 | -0.00710 |
| 4 | cost_aware | 7 | paired | -0.01591 | -0.00710 |
| 4 | diversity_selection | 7 | paired | -0.01591 | -0.00710 |
| 4 | dynamic_selection | 7 | paired | -0.05101 | -0.01713 |
| 4 | equal_weights | 7 | paired | -0.04339 | -0.01497 |
| 4 | exhaustive_selection | 7 | paired | -0.01591 | -0.00710 |
| 4 | forward_selection | 7 | paired | -0.01591 | -0.00710 |
| 4 | learned_weights | 7 | paired | -0.01591 | -0.00710 |
| 4 | stacking | 7 | paired | +0.08320 | +0.02329 |
| 4 | threshold | 7 | paired | -0.04339 | -0.01497 |
| 4 | top_k | 7 | paired | -0.01591 | -0.00710 |
| 5 | backward_elimination | 2 | paired | -0.00493 | -0.00375 |
| 5 | best_party | 2 | paired | -0.00493 | -0.00375 |
| 5 | cost_aware | 2 | paired | -0.00493 | -0.00375 |
| 5 | diversity_selection | 2 | paired | -0.00493 | -0.00375 |
| 5 | dynamic_selection | 2 | paired | -0.05841 | -0.02019 |
| 5 | equal_weights | 2 | paired | -0.04353 | -0.01515 |
| 5 | exhaustive_selection | 2 | paired | -0.00493 | -0.00375 |
| 5 | forward_selection | 2 | paired | -0.00493 | -0.00375 |
| 5 | learned_weights | 2 | paired | -0.00493 | -0.00375 |
| 5 | stacking | 2 | paired | +0.07053 | +0.01698 |
| 5 | threshold | 2 | paired | -0.04353 | -0.01515 |
| 5 | top_k | 2 | paired | -0.00493 | -0.00375 |
| 6 | – | 2 | paired | -0.00493 | -0.00375 |
| 8 | backward_elimination | 1 | paired | +0.01427 | +0.00414 |
| 8 | best_party | 1 | paired | +0.01427 | +0.00414 |
| 8 | cost_aware | 1 | paired | +0.01427 | +0.00414 |
| 8 | diversity_selection | 1 | paired | +0.01427 | +0.00414 |
| 8 | dynamic_selection | 1 | paired | -0.03701 | -0.01128 |
| 8 | equal_weights | 1 | paired | -0.02647 | -0.00734 |
| 8 | exhaustive_selection | 1 | paired | +0.01427 | +0.00414 |
| 8 | forward_selection | 1 | paired | +0.01427 | +0.00414 |
| 8 | learned_weights | 1 | paired | +0.01427 | +0.00414 |
| 8 | stacking | 1 | paired | +0.08915 | +0.02375 |
| 8 | threshold | 1 | paired | +0.01427 | +0.00414 |
| 8 | top_k | 1 | paired | +0.01427 | +0.00414 |
| 9 | – | 1 | paired | +0.01427 | +0.00414 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00219 | -0.00224 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00219 | -0.00224 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00219 | -0.00224 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.08096 | +0.02134 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00219 | -0.00224 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00219 | -0.00224 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00219 | -0.00224 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03779 | -0.01249 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02421 | -0.00866 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04881 | -0.01620 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00219 | -0.00224 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00219 | -0.00224 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00219 | -0.00224 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.0010 | 0.7005 | – | – | – |
| 2 | – | – | 13.8133 | 0.7427 | – | – | – |
| 3 | – | – | 0.1168 | 0.7110 | – | 12464128 | – |
| 4 | – | – | 17.0150 | – | backward_elimination 0.4408, best_party 0.4443, cost_aware 0.4880, diversity_selection 0.4052, dynamic_selection 0.6830, equal_weights 0.6713, exhaustive_selection 0.3839, forward_selection 0.3673, learned_weights 0.8288, stacking 0.7498, threshold 0.7006, top_k 0.3699 | 97337344 | – |
| 5 | – | – | 15.8180 | – | backward_elimination 0.3503, best_party 0.3481, cost_aware 0.3357, diversity_selection 0.3853, dynamic_selection 0.6078, equal_weights 0.7189, exhaustive_selection 0.3524, forward_selection 0.3527, learned_weights 0.6217, stacking 0.6053, threshold 0.6134, top_k 0.3698 | 88637440 | – |
| 6 | – | – | 0.0935 | 0.5731 | – | 12722176 | – |
| 7 | – | – | 17.9696 | 0.8269 | – | – | – |
| 8 | – | – | 13.9162 | – | backward_elimination 0.3557, best_party 0.3649, cost_aware 0.3603, diversity_selection 0.3855, dynamic_selection 0.6119, equal_weights 0.6029, exhaustive_selection 0.3452, forward_selection 0.3595, learned_weights 0.6198, stacking 0.6036, threshold 0.3379, top_k 0.3474 | 92721152 | – |
| 9 | – | – | 0.0820 | 0.4679 | – | 12066816 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
