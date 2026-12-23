# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 2 | home-credit-default-risk | xgboost | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48613 | 0.91934 |
| 3 | home-credit-default-risk | xgboost | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91926 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91926 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91926 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91926 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91926 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91926 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50075 | 0.91903 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91926 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48221 | 0.91942 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48221 | 0.91942 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48221 | 0.91942 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48221 | 0.91942 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48221 | 0.91942 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48221 | 0.91942 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51201 | 0.91901 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48221 | 0.91942 |
| 7 | home-credit-default-risk | xgboost | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47978 | 0.91929 |
| 8 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48613 | 0.91934 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48613 | 0.91934 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48613 | 0.91934 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48613 | 0.91934 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48613 | 0.91934 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48613 | 0.91934 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48141 | 0.91940 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51170 | 0.91880 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48613 | 0.91934 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.00921 | -0.00041 |
| 3 | – | 4 | paired | -0.01743 | -0.00033 |
| 5 | backward_elimination | 8 | paired | -0.01788 | -0.00013 |
| 5 | best_party | 8 | paired | -0.01788 | -0.00013 |
| 5 | cost_aware | 8 | paired | -0.01788 | -0.00013 |
| 5 | diversity_selection | 8 | paired | -0.01788 | -0.00013 |
| 5 | dynamic_selection | 8 | paired | -0.01808 | -0.00011 |
| 5 | equal_weights | 8 | paired | -0.01808 | -0.00011 |
| 5 | exhaustive_selection | 8 | paired | -0.01788 | -0.00013 |
| 5 | forward_selection | 8 | paired | -0.01788 | -0.00013 |
| 5 | learned_weights | 8 | paired | -0.01808 | -0.00011 |
| 5 | stacking | 8 | paired | +0.00371 | -0.00036 |
| 5 | threshold | 8 | paired | -0.01808 | -0.00011 |
| 5 | top_k | 8 | paired | -0.01788 | -0.00013 |
| 6 | backward_elimination | 4 | paired | -0.01419 | -0.00018 |
| 6 | best_party | 4 | paired | -0.01419 | -0.00018 |
| 6 | cost_aware | 4 | paired | -0.01419 | -0.00018 |
| 6 | diversity_selection | 4 | paired | -0.01419 | -0.00018 |
| 6 | dynamic_selection | 4 | paired | -0.01743 | -0.00033 |
| 6 | equal_weights | 4 | paired | -0.01743 | -0.00033 |
| 6 | exhaustive_selection | 4 | paired | -0.01419 | -0.00018 |
| 6 | forward_selection | 4 | paired | -0.01419 | -0.00018 |
| 6 | learned_weights | 4 | paired | -0.01743 | -0.00033 |
| 6 | stacking | 4 | paired | +0.01561 | -0.00059 |
| 6 | threshold | 4 | paired | -0.01743 | -0.00033 |
| 6 | top_k | 4 | paired | -0.01419 | -0.00018 |
| 7 | – | 8 | paired | -0.01727 | -0.00010 |
| 9 | backward_elimination | 1 | paired | -0.00921 | -0.00041 |
| 9 | best_party | 1 | paired | -0.00921 | -0.00041 |
| 9 | cost_aware | 1 | paired | -0.00921 | -0.00041 |
| 9 | diversity_selection | 1 | paired | -0.00921 | -0.00041 |
| 9 | dynamic_selection | 1 | paired | -0.01637 | -0.00047 |
| 9 | equal_weights | 1 | paired | -0.01637 | -0.00047 |
| 9 | exhaustive_selection | 1 | paired | -0.00921 | -0.00041 |
| 9 | forward_selection | 1 | paired | -0.00921 | -0.00041 |
| 9 | learned_weights | 1 | paired | -0.01393 | -0.00034 |
| 9 | stacking | 1 | paired | +0.01636 | -0.00094 |
| 9 | threshold | 1 | paired | -0.01637 | -0.00047 |
| 9 | top_k | 1 | paired | -0.00921 | -0.00041 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01464 | -0.00028 |
| xgboost | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01648 | -0.00026 |
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01376 | -0.00024 |
| xgboost | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01376 | -0.00024 |
| xgboost | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01189 | -0.00063 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01376 | -0.00024 |
| xgboost | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01376 | -0.00024 |
| xgboost | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01376 | -0.00024 |
| xgboost | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01376 | -0.00024 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01376 | -0.00024 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 19.2469 | 1.2301 | – | – | – |
| 2 | – | – | 0.1572 | 1.1373 | – | 7577600 | – |
| 3 | – | – | 0.1043 | 0.5267 | – | 7372800 | – |
| 4 | – | – | 19.8421 | 1.1621 | – | – | – |
| 5 | – | – | 16.4853 | – | backward_elimination 0.4531, best_party 0.7515, cost_aware 0.7402, diversity_selection 0.7767, dynamic_selection 2.7607, equal_weights 2.4385, exhaustive_selection 0.2913, forward_selection 0.7093, learned_weights 2.2291, stacking 2.1534, threshold 2.3382, top_k 0.4486 | 16084992 | – |
| 6 | – | – | 16.6101 | – | backward_elimination 0.5926, best_party 0.5115, cost_aware 0.5060, diversity_selection 0.3949, dynamic_selection 2.5279, equal_weights 2.6891, exhaustive_selection 0.2571, forward_selection 0.4358, learned_weights 2.3465, stacking 2.0103, threshold 3.1116, top_k 0.3733 | 34664448 | – |
| 7 | – | – | 0.1079 | 0.6729 | – | 6754304 | – |
| 8 | – | – | 18.8316 | 1.4400 | – | – | – |
| 9 | – | – | 23.5332 | – | backward_elimination 0.6636, best_party 0.4651, cost_aware 0.7251, diversity_selection 0.8680, dynamic_selection 2.8761, equal_weights 2.6741, exhaustive_selection 0.3639, forward_selection 0.4126, learned_weights 1.8279, stacking 2.2687, threshold 1.9755, top_k 0.4101 | 30158848 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
