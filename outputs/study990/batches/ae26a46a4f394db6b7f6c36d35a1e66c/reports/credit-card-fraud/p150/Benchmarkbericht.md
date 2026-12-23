# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81514 | 0.99928 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88046 | 0.99944 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88046 | 0.99944 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88046 | 0.99944 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68453 | 0.99898 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.76902 | 0.99916 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88046 | 0.99944 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88046 | 0.99944 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88154 | 0.99946 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88570 | 0.99949 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88046 | 0.99944 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88046 | 0.99944 |
| 2 | credit-card-fraud | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77395 | 0.99902 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77395 | 0.99902 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61736 | 0.99886 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72657 | 0.99907 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83316 | 0.99932 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83612 | 0.99935 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87390 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87390 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87390 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87390 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69330 | 0.99900 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.76450 | 0.99916 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87390 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87390 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86908 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88082 | 0.99947 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87390 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87390 | 0.99942 |
| 7 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88046 | 0.99944 |
| 9 | credit-card-fraud | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87390 | 0.99942 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.05395 | -0.00012 |
| 1 | best_party | 7 | paired | +0.01138 | +0.00004 |
| 1 | cost_aware | 7 | paired | +0.01138 | +0.00004 |
| 1 | diversity_selection | 7 | paired | +0.01138 | +0.00004 |
| 1 | dynamic_selection | 7 | paired | -0.18455 | -0.00042 |
| 1 | equal_weights | 7 | paired | -0.10006 | -0.00025 |
| 1 | exhaustive_selection | 7 | paired | +0.01138 | +0.00004 |
| 1 | forward_selection | 7 | paired | +0.01138 | +0.00004 |
| 1 | learned_weights | 7 | paired | +0.01246 | +0.00005 |
| 1 | stacking | 7 | paired | +0.01662 | +0.00009 |
| 1 | threshold | 7 | paired | +0.01138 | +0.00004 |
| 1 | top_k | 7 | paired | +0.01138 | +0.00004 |
| 2 | – | 4 | paired | -0.09513 | -0.00039 |
| 3 | backward_elimination | 4 | paired | -0.02713 | -0.00004 |
| 3 | best_party | 4 | paired | -0.09513 | -0.00039 |
| 3 | cost_aware | 4 | paired | -0.02713 | -0.00004 |
| 3 | diversity_selection | 4 | paired | -0.02713 | -0.00004 |
| 3 | dynamic_selection | 4 | paired | -0.25172 | -0.00054 |
| 3 | equal_weights | 4 | paired | -0.14251 | -0.00033 |
| 3 | exhaustive_selection | 4 | paired | -0.02713 | -0.00004 |
| 3 | forward_selection | 4 | paired | -0.02713 | -0.00004 |
| 3 | learned_weights | 4 | paired | -0.03592 | -0.00009 |
| 3 | stacking | 4 | paired | -0.02713 | -0.00004 |
| 3 | threshold | 4 | paired | -0.03296 | -0.00005 |
| 3 | top_k | 4 | paired | -0.02713 | -0.00004 |
| 6 | backward_elimination | 5 | paired | +0.00482 | +0.00002 |
| 6 | best_party | 5 | paired | +0.00482 | +0.00002 |
| 6 | cost_aware | 5 | paired | +0.00482 | +0.00002 |
| 6 | diversity_selection | 5 | paired | +0.00482 | +0.00002 |
| 6 | dynamic_selection | 5 | paired | -0.17578 | -0.00040 |
| 6 | equal_weights | 5 | paired | -0.10459 | -0.00025 |
| 6 | exhaustive_selection | 5 | paired | +0.00482 | +0.00002 |
| 6 | forward_selection | 5 | paired | +0.00482 | +0.00002 |
| 6 | learned_weights | 5 | paired | +0.00000 | +0.00000 |
| 6 | stacking | 5 | paired | +0.01174 | +0.00007 |
| 6 | threshold | 5 | paired | +0.00482 | +0.00002 |
| 6 | top_k | 5 | paired | +0.00482 | +0.00002 |
| 8 | – | 7 | paired | +0.01138 | +0.00004 |
| 9 | – | 5 | paired | +0.00482 | +0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02631 | -0.00011 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02542 | -0.00005 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00365 | +0.00001 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.20402 | -0.00046 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.11572 | -0.00028 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00365 | +0.00001 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00365 | +0.00001 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00782 | -0.00001 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02631 | -0.00011 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00365 | +0.00001 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00559 | +0.00000 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00041 | +0.00004 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00365 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.0442 | – | backward_elimination 0.4551, best_party 0.1456, cost_aware 0.1459, diversity_selection 0.1606, dynamic_selection 0.8008, equal_weights 0.8278, exhaustive_selection 0.1680, forward_selection 0.1404, learned_weights 0.7183, stacking 0.7681, threshold 0.1329, top_k 0.1154 | 11481088 | – |
| 2 | – | – | 0.0745 | 0.2761 | – | 9228288 | – |
| 3 | – | – | 6.1522 | – | backward_elimination 0.2741, best_party 0.1421, cost_aware 0.2968, diversity_selection 0.3105, dynamic_selection 0.7606, equal_weights 0.7010, exhaustive_selection 0.2696, forward_selection 0.2489, learned_weights 0.6068, stacking 0.6713, threshold 0.4064, top_k 0.2822 | 11751424 | – |
| 4 | – | – | 4.8090 | 0.3193 | – | – | – |
| 5 | – | – | 4.5995 | 0.3219 | – | – | – |
| 6 | – | – | 5.9315 | – | backward_elimination 0.1184, best_party 0.1136, cost_aware 0.1147, diversity_selection 0.1301, dynamic_selection 0.7079, equal_weights 0.6579, exhaustive_selection 0.1461, forward_selection 0.1456, learned_weights 0.9789, stacking 0.8318, threshold 0.1319, top_k 0.1165 | 8802304 | – |
| 7 | – | – | 4.1956 | 0.2706 | – | – | – |
| 8 | – | – | 0.0426 | 0.2884 | – | 9486336 | – |
| 9 | – | – | 0.0326 | 0.2352 | – | 5857280 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
