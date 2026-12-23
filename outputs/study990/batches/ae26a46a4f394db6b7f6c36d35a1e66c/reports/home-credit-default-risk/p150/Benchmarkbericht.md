# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49430 | 0.91955 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49430 | 0.91955 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49430 | 0.91955 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49430 | 0.91955 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49430 | 0.91955 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49430 | 0.91955 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49179 | 0.91948 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52503 | 0.91874 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49430 | 0.91955 |
| 2 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 3 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 4 | home-credit-default-risk | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49430 | 0.91955 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49506 | 0.91956 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49506 | 0.91956 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49506 | 0.91956 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49506 | 0.91956 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49506 | 0.91956 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49506 | 0.91956 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49394 | 0.91960 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52236 | 0.91914 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49506 | 0.91956 |
| 6 | home-credit-default-risk | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49241 | 0.91914 |
| 7 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 8 | home-credit-default-risk | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49506 | 0.91956 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49241 | 0.91914 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49241 | 0.91914 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49241 | 0.91914 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49241 | 0.91914 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49241 | 0.91914 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49241 | 0.91914 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48595 | 0.91940 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52029 | 0.91908 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49241 | 0.91914 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.00210 | -0.00005 |
| 1 | best_party | 3 | paired | -0.00210 | -0.00005 |
| 1 | cost_aware | 3 | paired | -0.00210 | -0.00005 |
| 1 | diversity_selection | 3 | paired | -0.00210 | -0.00005 |
| 1 | dynamic_selection | 3 | paired | -0.01743 | -0.00033 |
| 1 | equal_weights | 3 | paired | -0.01743 | -0.00033 |
| 1 | exhaustive_selection | 3 | paired | -0.00210 | -0.00005 |
| 1 | forward_selection | 3 | paired | -0.00210 | -0.00005 |
| 1 | learned_weights | 3 | paired | -0.00460 | -0.00011 |
| 1 | stacking | 3 | paired | +0.02863 | -0.00086 |
| 1 | threshold | 3 | paired | -0.01743 | -0.00033 |
| 1 | top_k | 3 | paired | -0.00210 | -0.00005 |
| 4 | – | 3 | paired | -0.00210 | -0.00005 |
| 5 | backward_elimination | 2 | paired | -0.00027 | -0.00018 |
| 5 | best_party | 2 | paired | -0.00027 | -0.00018 |
| 5 | cost_aware | 2 | paired | -0.00027 | -0.00018 |
| 5 | diversity_selection | 2 | paired | -0.00027 | -0.00018 |
| 5 | dynamic_selection | 2 | paired | -0.01637 | -0.00047 |
| 5 | equal_weights | 2 | paired | -0.01637 | -0.00047 |
| 5 | exhaustive_selection | 2 | paired | -0.00027 | -0.00018 |
| 5 | forward_selection | 2 | paired | -0.00027 | -0.00018 |
| 5 | learned_weights | 2 | paired | -0.00139 | -0.00015 |
| 5 | stacking | 2 | paired | +0.02702 | -0.00060 |
| 5 | threshold | 2 | paired | -0.01637 | -0.00047 |
| 5 | top_k | 2 | paired | -0.00027 | -0.00018 |
| 6 | – | 7 | paired | -0.00464 | -0.00024 |
| 8 | – | 2 | paired | -0.00027 | -0.00018 |
| 9 | backward_elimination | 7 | paired | -0.00464 | -0.00024 |
| 9 | best_party | 7 | paired | -0.00464 | -0.00024 |
| 9 | cost_aware | 7 | paired | -0.00464 | -0.00024 |
| 9 | diversity_selection | 7 | paired | -0.00464 | -0.00024 |
| 9 | dynamic_selection | 7 | paired | -0.01808 | -0.00011 |
| 9 | equal_weights | 7 | paired | -0.01808 | -0.00011 |
| 9 | exhaustive_selection | 7 | paired | -0.00464 | -0.00024 |
| 9 | forward_selection | 7 | paired | -0.00464 | -0.00024 |
| 9 | learned_weights | 7 | paired | -0.01109 | +0.00002 |
| 9 | stacking | 7 | paired | +0.02325 | -0.00031 |
| 9 | threshold | 7 | paired | -0.01808 | -0.00011 |
| 9 | top_k | 7 | paired | -0.00464 | -0.00024 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00234 | -0.00016 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00234 | -0.00016 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00234 | -0.00016 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00570 | -0.00008 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00234 | -0.00016 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00234 | -0.00016 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00234 | -0.00016 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02630 | -0.00059 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00234 | -0.00016 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00234 | -0.00016 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 15.4509 | – | backward_elimination 0.8568, best_party 0.6019, cost_aware 0.6204, diversity_selection 0.6317, dynamic_selection 2.1716, equal_weights 2.7967, exhaustive_selection 0.4575, forward_selection 0.8329, learned_weights 2.8979, stacking 1.7071, threshold 2.0994, top_k 0.9522 | 35291136 | – |
| 2 | – | – | 28.5435 | 1.7292 | – | – | – |
| 3 | – | – | 18.8514 | 1.4126 | – | – | – |
| 4 | – | – | 0.1324 | 0.8004 | – | 7831552 | – |
| 5 | – | – | 22.0754 | – | backward_elimination 0.7802, best_party 0.6562, cost_aware 0.6839, diversity_selection 0.5380, dynamic_selection 2.1333, equal_weights 1.7520, exhaustive_selection 0.5177, forward_selection 0.5355, learned_weights 1.7900, stacking 1.5768, threshold 1.5544, top_k 0.8679 | 30339072 | – |
| 6 | – | – | 0.1370 | 0.6507 | – | 7401472 | – |
| 7 | – | – | 21.6483 | 1.3000 | – | – | – |
| 8 | – | – | 0.1106 | 0.9430 | – | 7372800 | – |
| 9 | – | – | 14.7422 | – | backward_elimination 0.4740, best_party 0.3847, cost_aware 0.4712, diversity_selection 0.5893, dynamic_selection 2.2162, equal_weights 2.1081, exhaustive_selection 0.4551, forward_selection 0.3720, learned_weights 1.7242, stacking 1.9310, threshold 1.3952, top_k 0.4092 | 15798272 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
