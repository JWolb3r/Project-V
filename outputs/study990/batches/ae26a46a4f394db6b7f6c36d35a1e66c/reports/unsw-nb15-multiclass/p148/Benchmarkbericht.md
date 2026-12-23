# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.27657 | 0.65850 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39202 | 0.73099 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.44858 | 0.77240 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39202 | 0.73099 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39202 | 0.73099 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32205 | 0.68775 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36030 | 0.72822 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39202 | 0.73099 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39202 | 0.73099 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.44429 | 0.77010 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43381 | 0.75269 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39202 | 0.73099 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39202 | 0.73099 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49681 | 0.75584 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47987 | 0.75209 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49681 | 0.75584 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49681 | 0.75584 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.37763 | 0.71627 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42564 | 0.75037 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49681 | 0.75584 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49681 | 0.75584 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49358 | 0.75431 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46512 | 0.77003 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49681 | 0.75584 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49681 | 0.75584 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33571 | 0.69819 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48888 | 0.75397 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47074 | 0.74518 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47074 | 0.74518 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48888 | 0.75397 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35201 | 0.71030 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.40988 | 0.74532 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48888 | 0.75397 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48888 | 0.75397 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47532 | 0.74821 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.45810 | 0.76419 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48888 | 0.75397 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48888 | 0.75397 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.44858 | 0.77240 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.24479 | -0.10276 |
| 2 | backward_elimination | 8 | paired | -0.12315 | -0.03108 |
| 2 | best_party | 8 | paired | -0.06659 | +0.01034 |
| 2 | cost_aware | 8 | paired | -0.12315 | -0.03108 |
| 2 | diversity_selection | 8 | paired | -0.12315 | -0.03108 |
| 2 | dynamic_selection | 8 | paired | -0.19313 | -0.07431 |
| 2 | equal_weights | 8 | paired | -0.15487 | -0.03384 |
| 2 | exhaustive_selection | 8 | paired | -0.12315 | -0.03108 |
| 2 | forward_selection | 8 | paired | -0.12315 | -0.03108 |
| 2 | learned_weights | 8 | paired | -0.07088 | +0.00804 |
| 2 | stacking | 8 | paired | -0.08137 | -0.00937 |
| 2 | threshold | 8 | paired | -0.12315 | -0.03108 |
| 2 | top_k | 8 | paired | -0.12315 | -0.03108 |
| 4 | backward_elimination | 6 | paired | -0.02454 | -0.00542 |
| 4 | best_party | 6 | paired | -0.04148 | -0.00917 |
| 4 | cost_aware | 6 | paired | -0.02454 | -0.00542 |
| 4 | diversity_selection | 6 | paired | -0.02454 | -0.00542 |
| 4 | dynamic_selection | 6 | paired | -0.14372 | -0.04499 |
| 4 | equal_weights | 6 | paired | -0.09571 | -0.01089 |
| 4 | exhaustive_selection | 6 | paired | -0.02454 | -0.00542 |
| 4 | forward_selection | 6 | paired | -0.02454 | -0.00542 |
| 4 | learned_weights | 6 | paired | -0.02777 | -0.00695 |
| 4 | stacking | 6 | paired | -0.05624 | +0.00877 |
| 4 | threshold | 6 | paired | -0.02454 | -0.00542 |
| 4 | top_k | 6 | paired | -0.02454 | -0.00542 |
| 5 | – | 3 | paired | -0.18482 | -0.06271 |
| 7 | backward_elimination | 3 | paired | -0.03164 | -0.00694 |
| 7 | best_party | 3 | paired | -0.04978 | -0.01572 |
| 7 | cost_aware | 3 | paired | -0.04978 | -0.01572 |
| 7 | diversity_selection | 3 | paired | -0.03164 | -0.00694 |
| 7 | dynamic_selection | 3 | paired | -0.16851 | -0.05060 |
| 7 | equal_weights | 3 | paired | -0.11064 | -0.01558 |
| 7 | exhaustive_selection | 3 | paired | -0.03164 | -0.00694 |
| 7 | forward_selection | 3 | paired | -0.03164 | -0.00694 |
| 7 | learned_weights | 3 | paired | -0.04520 | -0.01269 |
| 7 | stacking | 3 | paired | -0.06242 | +0.00329 |
| 7 | threshold | 3 | paired | -0.03164 | -0.00694 |
| 7 | top_k | 3 | paired | -0.03164 | -0.00694 |
| 9 | – | 8 | paired | -0.06659 | +0.01034 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06583 | -0.01740 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05978 | -0.01448 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05978 | -0.01448 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06667 | +0.00090 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.16540 | -0.05171 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.12041 | -0.02011 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.16845 | -0.05663 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05978 | -0.01448 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04795 | -0.00387 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05262 | -0.00485 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05978 | -0.01448 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05978 | -0.01448 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05978 | -0.01448 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1534 | 4.5263 | – | 3727360 | – |
| 2 | – | – | 64.3755 | – | backward_elimination 7.2388, best_party 4.5881, cost_aware 6.9948, diversity_selection 7.1688, dynamic_selection 20.4643, equal_weights 18.5156, exhaustive_selection 9.2780, forward_selection 7.2340, learned_weights 22.3295, stacking 19.2989, threshold 6.6787, top_k 7.2092 | 23797760 | – |
| 3 | – | – | 38.8154 | 6.0080 | – | – | – |
| 4 | – | – | 60.0358 | – | backward_elimination 7.9038, best_party 3.6660, cost_aware 8.2843, diversity_selection 7.1083, dynamic_selection 19.8658, equal_weights 20.2392, exhaustive_selection 9.7768, forward_selection 7.9354, learned_weights 16.9336, stacking 20.0151, threshold 7.3500, top_k 6.9264 | 26185728 | – |
| 5 | – | – | 0.1121 | 4.3902 | – | 3489792 | – |
| 6 | – | – | 35.6796 | 4.8951 | – | – | – |
| 7 | – | – | 65.1540 | – | backward_elimination 7.6213, best_party 5.0693, cost_aware 4.0703, diversity_selection 8.4135, dynamic_selection 21.6643, equal_weights 17.5043, exhaustive_selection 8.6256, forward_selection 6.5483, learned_weights 21.9543, stacking 18.9567, threshold 10.1142, top_k 7.7158 | 25247744 | – |
| 8 | – | – | 45.2577 | 5.4001 | – | – | – |
| 9 | – | – | 0.1217 | 2.9421 | – | 3493888 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
