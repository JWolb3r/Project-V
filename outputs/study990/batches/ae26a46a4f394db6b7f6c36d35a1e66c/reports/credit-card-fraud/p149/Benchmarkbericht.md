# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77395 | 0.99902 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61736 | 0.99886 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72657 | 0.99907 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83316 | 0.99932 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83612 | 0.99935 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 2 | credit-card-fraud | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87390 | 0.99942 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.81514 | 0.99928 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88046 | 0.99944 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88046 | 0.99944 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88046 | 0.99944 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68453 | 0.99898 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.76902 | 0.99916 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88046 | 0.99944 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88046 | 0.99944 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88154 | 0.99946 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88570 | 0.99949 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88046 | 0.99944 |
| 3 | credit-card-fraud | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88046 | 0.99944 |
| 4 | credit-card-fraud | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77395 | 0.99902 |
| 5 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88046 | 0.99944 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87390 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87390 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87390 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87390 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69330 | 0.99900 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.76450 | 0.99916 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87390 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87390 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86908 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88082 | 0.99947 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87390 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87390 | 0.99942 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.02713 | -0.00004 |
| 1 | best_party | 5 | paired | -0.09513 | -0.00039 |
| 1 | cost_aware | 5 | paired | -0.02713 | -0.00004 |
| 1 | diversity_selection | 5 | paired | -0.02713 | -0.00004 |
| 1 | dynamic_selection | 5 | paired | -0.25172 | -0.00054 |
| 1 | equal_weights | 5 | paired | -0.14251 | -0.00033 |
| 1 | exhaustive_selection | 5 | paired | -0.02713 | -0.00004 |
| 1 | forward_selection | 5 | paired | -0.02713 | -0.00004 |
| 1 | learned_weights | 5 | paired | -0.03592 | -0.00009 |
| 1 | stacking | 5 | paired | -0.02713 | -0.00004 |
| 1 | threshold | 5 | paired | -0.03296 | -0.00005 |
| 1 | top_k | 5 | paired | -0.02713 | -0.00004 |
| 2 | – | 6 | paired | +0.00482 | +0.00002 |
| 3 | backward_elimination | 7 | paired | -0.05395 | -0.00012 |
| 3 | best_party | 7 | paired | +0.01138 | +0.00004 |
| 3 | cost_aware | 7 | paired | +0.01138 | +0.00004 |
| 3 | diversity_selection | 7 | paired | +0.01138 | +0.00004 |
| 3 | dynamic_selection | 7 | paired | -0.18455 | -0.00042 |
| 3 | equal_weights | 7 | paired | -0.10006 | -0.00025 |
| 3 | exhaustive_selection | 7 | paired | +0.01138 | +0.00004 |
| 3 | forward_selection | 7 | paired | +0.01138 | +0.00004 |
| 3 | learned_weights | 7 | paired | +0.01246 | +0.00005 |
| 3 | stacking | 7 | paired | +0.01662 | +0.00009 |
| 3 | threshold | 7 | paired | +0.01138 | +0.00004 |
| 3 | top_k | 7 | paired | +0.01138 | +0.00004 |
| 4 | – | 5 | paired | -0.09513 | -0.00039 |
| 8 | – | 7 | paired | +0.01138 | +0.00004 |
| 9 | backward_elimination | 6 | paired | +0.00482 | +0.00002 |
| 9 | best_party | 6 | paired | +0.00482 | +0.00002 |
| 9 | cost_aware | 6 | paired | +0.00482 | +0.00002 |
| 9 | diversity_selection | 6 | paired | +0.00482 | +0.00002 |
| 9 | dynamic_selection | 6 | paired | -0.17578 | -0.00040 |
| 9 | equal_weights | 6 | paired | -0.10459 | -0.00025 |
| 9 | exhaustive_selection | 6 | paired | +0.00482 | +0.00002 |
| 9 | forward_selection | 6 | paired | +0.00482 | +0.00002 |
| 9 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 6 | paired | +0.01174 | +0.00007 |
| 9 | threshold | 6 | paired | +0.00482 | +0.00002 |
| 9 | top_k | 6 | paired | +0.00482 | +0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00782 | -0.00001 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00559 | +0.00000 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00365 | +0.00001 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00365 | +0.00001 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00365 | +0.00001 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02542 | -0.00005 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02631 | -0.00011 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00365 | +0.00001 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00365 | +0.00001 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00041 | +0.00004 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.20402 | -0.00046 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02631 | -0.00011 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.11572 | -0.00028 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.2467 | – | backward_elimination 0.3105, best_party 0.1233, cost_aware 0.3134, diversity_selection 0.3000, dynamic_selection 0.7962, equal_weights 0.7382, exhaustive_selection 0.3141, forward_selection 0.2939, learned_weights 0.6091, stacking 0.5967, threshold 0.4573, top_k 0.2845 | 11628544 | – |
| 2 | – | – | 0.0359 | 0.2614 | – | 9445376 | – |
| 3 | – | – | 5.8037 | – | backward_elimination 0.3802, best_party 0.1192, cost_aware 0.1303, diversity_selection 0.1558, dynamic_selection 0.6488, equal_weights 0.6880, exhaustive_selection 0.1445, forward_selection 0.1336, learned_weights 0.7111, stacking 0.6204, threshold 0.1279, top_k 0.1347 | 9940992 | – |
| 4 | – | – | 0.0453 | 0.3076 | – | 7577600 | – |
| 5 | – | – | 4.5189 | 0.3277 | – | – | – |
| 6 | – | – | 4.6949 | 0.3556 | – | – | – |
| 7 | – | – | 3.9488 | 0.2978 | – | – | – |
| 8 | – | – | 0.0407 | 0.2691 | – | 9506816 | – |
| 9 | – | – | 5.8520 | – | backward_elimination 0.1209, best_party 0.1322, cost_aware 0.1401, diversity_selection 0.1269, dynamic_selection 0.6715, equal_weights 0.7075, exhaustive_selection 0.2941, forward_selection 0.1354, learned_weights 0.7019, stacking 0.6521, threshold 0.1300, top_k 0.1291 | 10878976 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
