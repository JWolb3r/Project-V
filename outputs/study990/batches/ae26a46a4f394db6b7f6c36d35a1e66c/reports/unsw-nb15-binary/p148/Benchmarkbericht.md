# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89737 | 0.90564 |
| 2 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89945 | 0.90747 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89737 | 0.90564 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89737 | 0.90564 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89945 | 0.90747 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90689 | 0.91527 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90646 | 0.91474 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89945 | 0.90747 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89945 | 0.90747 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89737 | 0.90564 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90552 | 0.91363 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90646 | 0.91474 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89945 | 0.90747 |
| 4 | unsw-nb15-binary | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89068 | 0.89956 |
| 5 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89764 | 0.90595 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89724 | 0.90605 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89378 | 0.90251 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89378 | 0.90251 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90317 | 0.91196 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90478 | 0.91360 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89764 | 0.90595 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89764 | 0.90595 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89365 | 0.90238 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90082 | 0.90917 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90478 | 0.91360 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89764 | 0.90595 |
| 7 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 8 | unsw-nb15-binary | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88813 | 0.89711 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90060 | 0.90893 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88902 | 0.89738 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88902 | 0.89738 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89943 | 0.90803 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90281 | 0.91176 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90154 | 0.91073 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90060 | 0.90893 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90060 | 0.90893 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88910 | 0.89746 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90046 | 0.90880 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89540 | 0.90424 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89332 | 0.90160 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.00743 | +0.00747 |
| 3 | backward_elimination | 7 | paired | +0.00951 | +0.00931 |
| 3 | best_party | 7 | paired | +0.00743 | +0.00747 |
| 3 | cost_aware | 7 | paired | +0.00743 | +0.00747 |
| 3 | diversity_selection | 7 | paired | +0.00951 | +0.00931 |
| 3 | dynamic_selection | 7 | paired | +0.01694 | +0.01710 |
| 3 | equal_weights | 7 | paired | +0.01651 | +0.01658 |
| 3 | exhaustive_selection | 7 | paired | +0.00951 | +0.00931 |
| 3 | forward_selection | 7 | paired | +0.00951 | +0.00931 |
| 3 | learned_weights | 7 | paired | +0.00743 | +0.00747 |
| 3 | stacking | 7 | paired | +0.01558 | +0.01547 |
| 3 | threshold | 7 | paired | +0.01651 | +0.01658 |
| 3 | top_k | 7 | paired | +0.00951 | +0.00931 |
| 4 | – | 2 | paired | -0.00014 | +0.00060 |
| 6 | backward_elimination | 5 | paired | +0.00736 | +0.00746 |
| 6 | best_party | 5 | paired | +0.00696 | +0.00755 |
| 6 | cost_aware | 5 | paired | +0.00350 | +0.00402 |
| 6 | diversity_selection | 5 | paired | +0.00350 | +0.00402 |
| 6 | dynamic_selection | 5 | paired | +0.01288 | +0.01347 |
| 6 | equal_weights | 5 | paired | +0.01449 | +0.01510 |
| 6 | exhaustive_selection | 5 | paired | +0.00736 | +0.00746 |
| 6 | forward_selection | 5 | paired | +0.00736 | +0.00746 |
| 6 | learned_weights | 5 | paired | +0.00337 | +0.00388 |
| 6 | stacking | 5 | paired | +0.01053 | +0.01068 |
| 6 | threshold | 5 | paired | +0.01449 | +0.01510 |
| 6 | top_k | 5 | paired | +0.00736 | +0.00746 |
| 8 | – | 5 | paired | -0.00215 | -0.00138 |
| 9 | backward_elimination | 2 | paired | +0.00978 | +0.00996 |
| 9 | best_party | 2 | paired | -0.00180 | -0.00158 |
| 9 | cost_aware | 2 | paired | -0.00180 | -0.00158 |
| 9 | diversity_selection | 2 | paired | +0.00862 | +0.00907 |
| 9 | dynamic_selection | 2 | paired | +0.01200 | +0.01280 |
| 9 | equal_weights | 2 | paired | +0.01073 | +0.01177 |
| 9 | exhaustive_selection | 2 | paired | +0.00978 | +0.00996 |
| 9 | forward_selection | 2 | paired | +0.00978 | +0.00996 |
| 9 | learned_weights | 2 | paired | -0.00171 | -0.00150 |
| 9 | stacking | 2 | paired | +0.00965 | +0.00984 |
| 9 | threshold | 2 | paired | +0.00459 | +0.00528 |
| 9 | top_k | 2 | paired | +0.00250 | +0.00263 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00645 | +0.00647 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01391 | +0.01448 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00888 | +0.00891 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00303 | +0.00329 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01192 | +0.01199 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00888 | +0.00891 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01394 | +0.01446 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00721 | +0.00746 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00888 | +0.00891 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00171 | +0.00223 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01186 | +0.01232 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00420 | +0.00448 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00304 | +0.00330 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0412 | 0.8084 | – | 4345856 | – |
| 2 | – | – | 5.8077 | 1.9542 | – | – | – |
| 3 | – | – | 5.8037 | – | backward_elimination 1.5511, best_party 0.5977, cost_aware 0.7113, diversity_selection 2.2151, dynamic_selection 4.8619, equal_weights 3.4858, exhaustive_selection 2.0157, forward_selection 3.0223, learned_weights 4.6185, stacking 4.4745, threshold 4.3674, top_k 2.6713 | 24809472 | – |
| 4 | – | – | 0.0596 | 0.7694 | – | 3653632 | – |
| 5 | – | – | 5.5118 | 2.1710 | – | – | – |
| 6 | – | – | 7.4976 | – | backward_elimination 2.6404, best_party 0.6741, cost_aware 0.9396, diversity_selection 1.1927, dynamic_selection 4.6302, equal_weights 4.2637, exhaustive_selection 1.9460, forward_selection 3.6222, learned_weights 4.0241, stacking 3.7272, threshold 3.2260, top_k 1.7277 | 24809472 | – |
| 7 | – | – | 6.7143 | 2.3702 | – | – | – |
| 8 | – | – | 0.1237 | 0.9615 | – | 3686400 | – |
| 9 | – | – | 7.7389 | – | backward_elimination 3.4330, best_party 1.3940, cost_aware 1.9242, diversity_selection 2.3922, dynamic_selection 4.5299, equal_weights 4.1932, exhaustive_selection 2.9292, forward_selection 2.9187, learned_weights 4.0163, stacking 3.9756, threshold 4.2059, top_k 2.5686 | 26046464 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
