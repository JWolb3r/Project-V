# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 2 | unsw-nb15-binary | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90110 | 0.90960 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89591 | 0.90411 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89591 | 0.90411 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89591 | 0.90411 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89989 | 0.90782 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90151 | 0.90945 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89989 | 0.90782 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89591 | 0.90411 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89591 | 0.90411 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89632 | 0.90447 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90182 | 0.90984 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89989 | 0.90782 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89591 | 0.90411 |
| 4 | unsw-nb15-binary | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89591 | 0.90411 |
| 5 | unsw-nb15-binary | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90072 | 0.90929 |
| 6 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89730 | 0.90542 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89730 | 0.90542 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89730 | 0.90542 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90005 | 0.90803 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90095 | 0.90897 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90005 | 0.90803 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89730 | 0.90542 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89730 | 0.90542 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89742 | 0.90554 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90261 | 0.91065 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.90005 | 0.90803 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89730 | 0.90542 |
| 8 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89724 | 0.90527 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87332 | 0.88181 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87332 | 0.88181 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89724 | 0.90527 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89804 | 0.90611 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89724 | 0.90527 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89724 | 0.90527 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89724 | 0.90527 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88323 | 0.89159 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89905 | 0.90713 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89724 | 0.90527 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89724 | 0.90527 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.01028 | +0.01064 |
| 3 | backward_elimination | 8 | paired | +0.00597 | +0.00594 |
| 3 | best_party | 8 | paired | +0.00597 | +0.00594 |
| 3 | cost_aware | 8 | paired | +0.00597 | +0.00594 |
| 3 | diversity_selection | 8 | paired | +0.00994 | +0.00966 |
| 3 | dynamic_selection | 8 | paired | +0.01156 | +0.01129 |
| 3 | equal_weights | 8 | paired | +0.00994 | +0.00966 |
| 3 | exhaustive_selection | 8 | paired | +0.00597 | +0.00594 |
| 3 | forward_selection | 8 | paired | +0.00597 | +0.00594 |
| 3 | learned_weights | 8 | paired | +0.00638 | +0.00630 |
| 3 | stacking | 8 | paired | +0.01187 | +0.01168 |
| 3 | threshold | 8 | paired | +0.00994 | +0.00966 |
| 3 | top_k | 8 | paired | +0.00597 | +0.00594 |
| 4 | – | 8 | paired | +0.00597 | +0.00594 |
| 5 | – | 6 | paired | +0.01044 | +0.01079 |
| 7 | backward_elimination | 1 | paired | +0.00649 | +0.00646 |
| 7 | best_party | 1 | paired | +0.00649 | +0.00646 |
| 7 | cost_aware | 1 | paired | +0.00649 | +0.00646 |
| 7 | diversity_selection | 1 | paired | +0.00923 | +0.00907 |
| 7 | dynamic_selection | 1 | paired | +0.01013 | +0.01000 |
| 7 | equal_weights | 1 | paired | +0.00923 | +0.00907 |
| 7 | exhaustive_selection | 1 | paired | +0.00649 | +0.00646 |
| 7 | forward_selection | 1 | paired | +0.00649 | +0.00646 |
| 7 | learned_weights | 1 | paired | +0.00661 | +0.00658 |
| 7 | stacking | 1 | paired | +0.01179 | +0.01169 |
| 7 | threshold | 1 | paired | +0.00923 | +0.00907 |
| 7 | top_k | 1 | paired | +0.00649 | +0.00646 |
| 9 | backward_elimination | 6 | paired | +0.00695 | +0.00678 |
| 9 | best_party | 6 | paired | -0.01697 | -0.01668 |
| 9 | cost_aware | 6 | paired | -0.01697 | -0.01668 |
| 9 | diversity_selection | 6 | paired | +0.00695 | +0.00678 |
| 9 | dynamic_selection | 6 | paired | +0.00776 | +0.00762 |
| 9 | equal_weights | 6 | paired | +0.00695 | +0.00678 |
| 9 | exhaustive_selection | 6 | paired | +0.00695 | +0.00678 |
| 9 | forward_selection | 6 | paired | +0.00695 | +0.00678 |
| 9 | learned_weights | 6 | paired | -0.00706 | -0.00690 |
| 9 | stacking | 6 | paired | +0.00876 | +0.00863 |
| 9 | threshold | 6 | paired | +0.00695 | +0.00678 |
| 9 | top_k | 6 | paired | +0.00695 | +0.00678 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00871 | +0.00850 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00647 | +0.00639 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00198 | +0.00199 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00982 | +0.00964 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00647 | +0.00639 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00890 | +0.00913 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00871 | +0.00850 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00150 | -0.00143 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00150 | -0.00143 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00647 | +0.00639 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00871 | +0.00850 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01081 | +0.01067 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00647 | +0.00639 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.3155 | 0.5510 | – | – | – |
| 2 | – | – | 0.0090 | 0.3010 | – | – | – |
| 3 | – | – | 2.1471 | – | backward_elimination 0.2898, best_party 0.2712, cost_aware 0.2715, diversity_selection 0.6955, dynamic_selection 0.6943, equal_weights 0.6638, exhaustive_selection 0.2751, forward_selection 0.2708, learned_weights 0.6435, stacking 0.6890, threshold 0.7012, top_k 0.2827 | – | – |
| 4 | – | – | 0.0089 | 0.3151 | – | – | – |
| 5 | – | – | 0.0093 | 0.4946 | – | – | – |
| 6 | – | – | 2.3209 | 0.5565 | – | – | – |
| 7 | – | – | 2.1055 | – | backward_elimination 0.4234, best_party 0.3880, cost_aware 0.4477, diversity_selection 0.6932, dynamic_selection 0.7409, equal_weights 0.7236, exhaustive_selection 0.4425, forward_selection 0.4236, learned_weights 0.7577, stacking 0.6933, threshold 0.7035, top_k 0.4106 | – | – |
| 8 | – | – | 2.3711 | 0.5557 | – | – | – |
| 9 | – | – | 2.1763 | – | backward_elimination 0.7481, best_party 0.2833, cost_aware 0.2986, diversity_selection 0.6935, dynamic_selection 0.7573, equal_weights 0.7005, exhaustive_selection 0.6971, forward_selection 0.7561, learned_weights 0.6615, stacking 0.6803, threshold 0.7003, top_k 0.6827 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
