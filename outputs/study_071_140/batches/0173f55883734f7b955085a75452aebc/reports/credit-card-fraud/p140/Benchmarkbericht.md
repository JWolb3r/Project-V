# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87106 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86941 | 0.99937 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86941 | 0.99937 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86941 | 0.99937 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86941 | 0.99937 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59609 | 0.99882 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.75692 | 0.99910 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86941 | 0.99937 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86941 | 0.99937 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87485 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86704 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86941 | 0.99937 |
| 2 | credit-card-fraud | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86941 | 0.99937 |
| 3 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86941 | 0.99937 |
| 5 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87579 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87579 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87579 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87579 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.58507 | 0.99881 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78952 | 0.99921 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87579 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87579 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87579 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88448 | 0.99947 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87579 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87579 | 0.99942 |
| 7 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87106 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87106 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87106 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87106 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.79226 | 0.99923 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81514 | 0.99928 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87106 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87106 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87390 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87782 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87106 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87106 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87579 | 0.99942 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | +0.00198 | +0.00000 |
| 2 | backward_elimination | 7 | paired | +0.00033 | -0.00004 |
| 2 | best_party | 7 | paired | +0.00033 | -0.00004 |
| 2 | cost_aware | 7 | paired | +0.00033 | -0.00004 |
| 2 | diversity_selection | 7 | paired | +0.00033 | -0.00004 |
| 2 | dynamic_selection | 7 | paired | -0.27299 | -0.00058 |
| 2 | equal_weights | 7 | paired | -0.11216 | -0.00030 |
| 2 | exhaustive_selection | 7 | paired | +0.00033 | -0.00004 |
| 2 | forward_selection | 7 | paired | +0.00033 | -0.00004 |
| 2 | learned_weights | 7 | paired | +0.00577 | +0.00000 |
| 2 | stacking | 7 | paired | -0.00204 | +0.00000 |
| 2 | threshold | 7 | paired | +0.00033 | -0.00004 |
| 2 | top_k | 7 | paired | +0.00033 | -0.00004 |
| 4 | – | 7 | paired | +0.00033 | -0.00004 |
| 6 | backward_elimination | 5 | paired | +0.00671 | +0.00002 |
| 6 | best_party | 5 | paired | +0.00671 | +0.00002 |
| 6 | cost_aware | 5 | paired | +0.00671 | +0.00002 |
| 6 | diversity_selection | 5 | paired | +0.00671 | +0.00002 |
| 6 | dynamic_selection | 5 | paired | -0.28401 | -0.00060 |
| 6 | equal_weights | 5 | paired | -0.07956 | -0.00019 |
| 6 | exhaustive_selection | 5 | paired | +0.00671 | +0.00002 |
| 6 | forward_selection | 5 | paired | +0.00671 | +0.00002 |
| 6 | learned_weights | 5 | paired | +0.00671 | +0.00002 |
| 6 | stacking | 5 | paired | +0.01540 | +0.00007 |
| 6 | threshold | 5 | paired | +0.00671 | +0.00002 |
| 6 | top_k | 5 | paired | +0.00671 | +0.00002 |
| 8 | backward_elimination | 3 | paired | +0.00198 | +0.00000 |
| 8 | best_party | 3 | paired | +0.00198 | +0.00000 |
| 8 | cost_aware | 3 | paired | +0.00198 | +0.00000 |
| 8 | diversity_selection | 3 | paired | +0.00198 | +0.00000 |
| 8 | dynamic_selection | 3 | paired | -0.07682 | -0.00018 |
| 8 | equal_weights | 3 | paired | -0.05395 | -0.00012 |
| 8 | exhaustive_selection | 3 | paired | +0.00198 | +0.00000 |
| 8 | forward_selection | 3 | paired | +0.00198 | +0.00000 |
| 8 | learned_weights | 3 | paired | +0.00482 | +0.00002 |
| 8 | stacking | 3 | paired | +0.00874 | +0.00005 |
| 8 | threshold | 3 | paired | +0.00198 | +0.00000 |
| 8 | top_k | 3 | paired | +0.00198 | +0.00000 |
| 9 | – | 5 | paired | +0.00671 | +0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00577 | +0.00001 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00301 | -0.00001 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00301 | -0.00001 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00301 | -0.00001 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00301 | -0.00001 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00301 | -0.00001 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00301 | -0.00001 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.21128 | -0.00045 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08189 | -0.00020 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00301 | -0.00001 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00301 | -0.00001 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00301 | -0.00001 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00736 | +0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0183 | 0.1999 | – | – | – |
| 2 | – | – | 2.9491 | – | backward_elimination 0.1064, best_party 0.1131, cost_aware 0.1049, diversity_selection 0.1106, dynamic_selection 0.3179, equal_weights 0.3189, exhaustive_selection 0.1961, forward_selection 0.1578, learned_weights 0.4331, stacking 0.5528, threshold 0.1533, top_k 0.1330 | – | – |
| 3 | – | – | 2.0470 | 0.1582 | – | – | – |
| 4 | – | – | 0.0198 | 0.1739 | – | – | – |
| 5 | – | – | 2.0862 | 0.1437 | – | – | – |
| 6 | – | – | 3.5707 | – | backward_elimination 0.1389, best_party 0.1248, cost_aware 0.1531, diversity_selection 0.1714, dynamic_selection 0.5042, equal_weights 0.4849, exhaustive_selection 0.1302, forward_selection 0.1145, learned_weights 0.4816, stacking 0.4417, threshold 0.1751, top_k 0.1232 | – | – |
| 7 | – | – | 2.4460 | 0.1907 | – | – | – |
| 8 | – | – | 2.4514 | – | backward_elimination 0.1085, best_party 0.1039, cost_aware 0.1026, diversity_selection 0.1013, dynamic_selection 0.4130, equal_weights 0.3179, exhaustive_selection 0.1028, forward_selection 0.1057, learned_weights 0.3135, stacking 0.3140, threshold 0.1115, top_k 0.1050 | – | – |
| 9 | – | – | 0.0134 | 0.1383 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
