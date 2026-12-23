# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32064 | 0.55339 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32064 | 0.55339 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32064 | 0.55339 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32064 | 0.55339 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24013 | 0.54145 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.23648 | 0.54042 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32064 | 0.55339 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32064 | 0.55339 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.26943 | 0.55079 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.38450 | 0.58710 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32064 | 0.55339 |
| 1 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32064 | 0.55339 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.26943 | 0.55079 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.23952 | 0.54338 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33791 | 0.56860 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33791 | 0.56860 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33791 | 0.56860 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33791 | 0.56860 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24256 | 0.54530 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.25219 | 0.54924 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33791 | 0.56860 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33791 | 0.56860 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31581 | 0.56806 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.38395 | 0.58638 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31829 | 0.56155 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33791 | 0.56860 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31459 | 0.55224 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31459 | 0.55224 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31459 | 0.55224 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31459 | 0.55224 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24351 | 0.54578 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24225 | 0.54563 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31459 | 0.55224 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31459 | 0.55224 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27682 | 0.55585 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.38029 | 0.58506 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31459 | 0.55224 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31459 | 0.55224 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27682 | 0.55585 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.01424 | -0.01116 |
| 1 | best_party | 9 | paired | +0.01424 | -0.01116 |
| 1 | cost_aware | 9 | paired | +0.01424 | -0.01116 |
| 1 | diversity_selection | 9 | paired | +0.01424 | -0.01116 |
| 1 | dynamic_selection | 9 | paired | -0.06628 | -0.02310 |
| 1 | equal_weights | 9 | paired | -0.06992 | -0.02412 |
| 1 | exhaustive_selection | 9 | paired | +0.01424 | -0.01116 |
| 1 | forward_selection | 9 | paired | +0.01424 | -0.01116 |
| 1 | learned_weights | 9 | paired | -0.03697 | -0.01375 |
| 1 | stacking | 9 | paired | +0.07810 | +0.02256 |
| 1 | threshold | 9 | paired | +0.01424 | -0.01116 |
| 1 | top_k | 9 | paired | +0.01424 | -0.01116 |
| 3 | – | 9 | paired | -0.03697 | -0.01375 |
| 4 | – | 2 | paired | -0.05679 | -0.01847 |
| 6 | backward_elimination | 2 | paired | +0.04160 | +0.00675 |
| 6 | best_party | 2 | paired | +0.04160 | +0.00675 |
| 6 | cost_aware | 2 | paired | +0.04160 | +0.00675 |
| 6 | diversity_selection | 2 | paired | +0.04160 | +0.00675 |
| 6 | dynamic_selection | 2 | paired | -0.05375 | -0.01655 |
| 6 | equal_weights | 2 | paired | -0.04412 | -0.01261 |
| 6 | exhaustive_selection | 2 | paired | +0.04160 | +0.00675 |
| 6 | forward_selection | 2 | paired | +0.04160 | +0.00675 |
| 6 | learned_weights | 2 | paired | +0.01950 | +0.00621 |
| 6 | stacking | 2 | paired | +0.08764 | +0.02453 |
| 6 | threshold | 2 | paired | +0.02198 | -0.00030 |
| 6 | top_k | 2 | paired | +0.04160 | +0.00675 |
| 7 | backward_elimination | 5 | paired | +0.00215 | -0.01772 |
| 7 | best_party | 5 | paired | +0.00215 | -0.01772 |
| 7 | cost_aware | 5 | paired | +0.00215 | -0.01772 |
| 7 | diversity_selection | 5 | paired | +0.00215 | -0.01772 |
| 7 | dynamic_selection | 5 | paired | -0.06893 | -0.02418 |
| 7 | equal_weights | 5 | paired | -0.07019 | -0.02433 |
| 7 | exhaustive_selection | 5 | paired | +0.00215 | -0.01772 |
| 7 | forward_selection | 5 | paired | +0.00215 | -0.01772 |
| 7 | learned_weights | 5 | paired | -0.03562 | -0.01412 |
| 7 | stacking | 5 | paired | +0.06785 | +0.01510 |
| 7 | threshold | 5 | paired | +0.00215 | -0.01772 |
| 7 | top_k | 5 | paired | +0.00215 | -0.01772 |
| 8 | – | 5 | paired | -0.03562 | -0.01412 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.07786 | +0.02073 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04313 | -0.01545 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01933 | -0.00738 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01933 | -0.00738 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01933 | -0.00738 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01933 | -0.00738 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.06141 | -0.02036 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01933 | -0.00738 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.06299 | -0.02128 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01279 | -0.00972 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01933 | -0.00738 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01770 | -0.00722 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01933 | -0.00738 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 12.0663 | – | backward_elimination 0.1683, best_party 0.1746, cost_aware 0.1624, diversity_selection 0.1645, dynamic_selection 0.9521, equal_weights 0.9151, exhaustive_selection 0.1623, forward_selection 0.1617, learned_weights 0.9194, stacking 0.9382, threshold 0.1633, top_k 0.1626 | – | – |
| 2 | – | – | 7.0640 | 0.3496 | – | – | – |
| 3 | – | – | 0.0399 | 0.2360 | – | – | – |
| 4 | – | – | 0.0430 | 0.2577 | – | – | – |
| 5 | – | – | 7.8314 | 0.3988 | – | – | – |
| 6 | – | – | 11.2790 | – | backward_elimination 0.0999, best_party 0.0988, cost_aware 0.0982, diversity_selection 0.0984, dynamic_selection 0.9802, equal_weights 0.8884, exhaustive_selection 0.0963, forward_selection 0.0864, learned_weights 0.7561, stacking 0.7614, threshold 0.2459, top_k 0.0836 | – | – |
| 7 | – | – | 11.9988 | – | backward_elimination 0.1274, best_party 0.1289, cost_aware 0.1290, diversity_selection 0.1260, dynamic_selection 0.7243, equal_weights 0.7196, exhaustive_selection 0.1216, forward_selection 0.1215, learned_weights 0.7212, stacking 0.7336, threshold 0.1218, top_k 0.1235 | – | – |
| 8 | – | – | 0.0707 | 0.2420 | – | – | – |
| 9 | – | – | 7.5272 | 0.3815 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
