# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36435 | 0.57379 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36435 | 0.57379 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36435 | 0.57379 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36435 | 0.57379 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.29088 | 0.55887 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.30968 | 0.56567 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36435 | 0.57379 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36435 | 0.57379 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33906 | 0.57526 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.39968 | 0.58779 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36435 | 0.57379 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36435 | 0.57379 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37410 | 0.57944 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36454 | 0.57348 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36454 | 0.57348 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36454 | 0.57348 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36454 | 0.57348 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.30033 | 0.56466 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31666 | 0.57087 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36454 | 0.57348 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36454 | 0.57348 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34287 | 0.57816 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40249 | 0.59136 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34609 | 0.57934 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36454 | 0.57348 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33108 | 0.55735 |
| 5 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 7 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34832 | 0.56692 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37410 | 0.57944 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37410 | 0.57944 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37410 | 0.57944 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37410 | 0.57944 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.30562 | 0.56646 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32552 | 0.57376 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37410 | 0.57944 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37410 | 0.57944 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36352 | 0.58057 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.39641 | 0.58990 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37410 | 0.57944 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37410 | 0.57944 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.03118 | -0.01497 |
| 1 | best_party | 5 | paired | -0.03118 | -0.01497 |
| 1 | cost_aware | 5 | paired | -0.03118 | -0.01497 |
| 1 | diversity_selection | 5 | paired | -0.03118 | -0.01497 |
| 1 | dynamic_selection | 5 | paired | -0.10465 | -0.02990 |
| 1 | equal_weights | 5 | paired | -0.08585 | -0.02310 |
| 1 | exhaustive_selection | 5 | paired | -0.03118 | -0.01497 |
| 1 | forward_selection | 5 | paired | -0.03118 | -0.01497 |
| 1 | learned_weights | 5 | paired | -0.05647 | -0.01351 |
| 1 | stacking | 5 | paired | +0.00416 | -0.00098 |
| 1 | threshold | 5 | paired | -0.03118 | -0.01497 |
| 1 | top_k | 5 | paired | -0.03118 | -0.01497 |
| 2 | – | 8 | paired | -0.02191 | -0.01076 |
| 3 | backward_elimination | 6 | paired | -0.02922 | -0.01882 |
| 3 | best_party | 6 | paired | -0.02922 | -0.01882 |
| 3 | cost_aware | 6 | paired | -0.02922 | -0.01882 |
| 3 | diversity_selection | 6 | paired | -0.02922 | -0.01882 |
| 3 | dynamic_selection | 6 | paired | -0.09343 | -0.02764 |
| 3 | equal_weights | 6 | paired | -0.07710 | -0.02143 |
| 3 | exhaustive_selection | 6 | paired | -0.02922 | -0.01882 |
| 3 | forward_selection | 6 | paired | -0.02922 | -0.01882 |
| 3 | learned_weights | 6 | paired | -0.05088 | -0.01414 |
| 3 | stacking | 6 | paired | +0.00874 | -0.00094 |
| 3 | threshold | 6 | paired | -0.04767 | -0.01296 |
| 3 | top_k | 6 | paired | -0.02922 | -0.01882 |
| 4 | – | 5 | paired | -0.06444 | -0.03142 |
| 7 | – | 6 | paired | -0.04544 | -0.02537 |
| 9 | backward_elimination | 8 | paired | -0.02191 | -0.01076 |
| 9 | best_party | 8 | paired | -0.02191 | -0.01076 |
| 9 | cost_aware | 8 | paired | -0.02191 | -0.01076 |
| 9 | diversity_selection | 8 | paired | -0.02191 | -0.01076 |
| 9 | dynamic_selection | 8 | paired | -0.09039 | -0.02374 |
| 9 | equal_weights | 8 | paired | -0.07049 | -0.01644 |
| 9 | exhaustive_selection | 8 | paired | -0.02191 | -0.01076 |
| 9 | forward_selection | 8 | paired | -0.02191 | -0.01076 |
| 9 | learned_weights | 8 | paired | -0.03249 | -0.00962 |
| 9 | stacking | 8 | paired | +0.00039 | -0.00030 |
| 9 | threshold | 8 | paired | -0.02191 | -0.01076 |
| 9 | top_k | 8 | paired | -0.02191 | -0.01076 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.07781 | -0.02032 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04393 | -0.02252 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02744 | -0.01485 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03359 | -0.01290 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02744 | -0.01485 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02744 | -0.01485 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00443 | -0.00074 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04661 | -0.01242 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.09615 | -0.02709 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02744 | -0.01485 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02744 | -0.01485 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02744 | -0.01485 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02744 | -0.01485 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.7369 | – | backward_elimination 0.0692, best_party 0.0737, cost_aware 0.0683, diversity_selection 0.0673, dynamic_selection 0.2510, equal_weights 0.2522, exhaustive_selection 0.0687, forward_selection 0.0662, learned_weights 0.2475, stacking 0.2459, threshold 0.0690, top_k 0.0692 | – | – |
| 2 | – | – | 0.0101 | 0.1388 | – | – | – |
| 3 | – | – | 7.7069 | – | backward_elimination 0.0715, best_party 0.0718, cost_aware 0.0713, diversity_selection 0.0698, dynamic_selection 0.2460, equal_weights 0.2427, exhaustive_selection 0.0706, forward_selection 0.0722, learned_weights 0.2431, stacking 0.2449, threshold 0.1755, top_k 0.0715 | – | – |
| 4 | – | – | 0.0097 | 0.1401 | – | – | – |
| 5 | – | – | 10.6185 | 0.1827 | – | – | – |
| 6 | – | – | 8.6346 | 0.1786 | – | – | – |
| 7 | – | – | 0.0088 | 0.1264 | – | – | – |
| 8 | – | – | 8.6476 | 0.1833 | – | – | – |
| 9 | – | – | 7.9124 | – | backward_elimination 0.1007, best_party 0.1060, cost_aware 0.1012, diversity_selection 0.1059, dynamic_selection 0.2366, equal_weights 0.2353, exhaustive_selection 0.1013, forward_selection 0.1060, learned_weights 0.2314, stacking 0.2352, threshold 0.1009, top_k 0.1067 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
