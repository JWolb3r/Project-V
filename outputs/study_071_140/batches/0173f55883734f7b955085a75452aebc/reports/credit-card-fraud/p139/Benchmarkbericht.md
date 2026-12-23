# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86941 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86941 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86941 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86941 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59609 | 0.99882 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.75692 | 0.99910 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86941 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86941 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87485 | 0.99940 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86704 | 0.99940 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86941 | 0.99937 |
| 1 | credit-card-fraud | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86941 | 0.99937 |
| 2 | credit-card-fraud | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86941 | 0.99937 |
| 3 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87579 | 0.99942 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87579 | 0.99942 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87579 | 0.99942 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87579 | 0.99942 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.58507 | 0.99881 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78952 | 0.99921 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87579 | 0.99942 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87579 | 0.99942 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87579 | 0.99942 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88448 | 0.99947 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87579 | 0.99942 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87579 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87106 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87579 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87106 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87106 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87106 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87106 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.79226 | 0.99923 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.81514 | 0.99928 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87106 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87106 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87390 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87782 | 0.99946 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87106 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87106 | 0.99940 |
| 9 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.00033 | -0.00004 |
| 1 | best_party | 9 | paired | +0.00033 | -0.00004 |
| 1 | cost_aware | 9 | paired | +0.00033 | -0.00004 |
| 1 | diversity_selection | 9 | paired | +0.00033 | -0.00004 |
| 1 | dynamic_selection | 9 | paired | -0.27299 | -0.00058 |
| 1 | equal_weights | 9 | paired | -0.11216 | -0.00030 |
| 1 | exhaustive_selection | 9 | paired | +0.00033 | -0.00004 |
| 1 | forward_selection | 9 | paired | +0.00033 | -0.00004 |
| 1 | learned_weights | 9 | paired | +0.00577 | +0.00000 |
| 1 | stacking | 9 | paired | -0.00204 | +0.00000 |
| 1 | threshold | 9 | paired | +0.00033 | -0.00004 |
| 1 | top_k | 9 | paired | +0.00033 | -0.00004 |
| 2 | – | 9 | paired | +0.00033 | -0.00004 |
| 5 | backward_elimination | 4 | paired | +0.00671 | +0.00002 |
| 5 | best_party | 4 | paired | +0.00671 | +0.00002 |
| 5 | cost_aware | 4 | paired | +0.00671 | +0.00002 |
| 5 | diversity_selection | 4 | paired | +0.00671 | +0.00002 |
| 5 | dynamic_selection | 4 | paired | -0.28401 | -0.00060 |
| 5 | equal_weights | 4 | paired | -0.07956 | -0.00019 |
| 5 | exhaustive_selection | 4 | paired | +0.00671 | +0.00002 |
| 5 | forward_selection | 4 | paired | +0.00671 | +0.00002 |
| 5 | learned_weights | 4 | paired | +0.00671 | +0.00002 |
| 5 | stacking | 4 | paired | +0.01540 | +0.00007 |
| 5 | threshold | 4 | paired | +0.00671 | +0.00002 |
| 5 | top_k | 4 | paired | +0.00671 | +0.00002 |
| 6 | – | 3 | paired | +0.00198 | +0.00000 |
| 7 | – | 4 | paired | +0.00671 | +0.00002 |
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

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00301 | -0.00001 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00301 | -0.00001 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00301 | -0.00001 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00301 | -0.00001 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00301 | -0.00001 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00301 | -0.00001 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00577 | +0.00001 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00736 | +0.00004 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08189 | -0.00020 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00301 | -0.00001 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.21128 | -0.00045 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00301 | -0.00001 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00301 | -0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.0889 | – | backward_elimination 0.2284, best_party 0.1138, cost_aware 0.1013, diversity_selection 0.0998, dynamic_selection 0.3312, equal_weights 0.3188, exhaustive_selection 0.1029, forward_selection 0.1076, learned_weights 0.3168, stacking 0.3101, threshold 0.1035, top_k 0.1114 | – | – |
| 2 | – | – | 0.0180 | 0.1788 | – | – | – |
| 3 | – | – | 2.1484 | 0.1716 | – | – | – |
| 4 | – | – | 1.9972 | 0.1554 | – | – | – |
| 5 | – | – | 3.9948 | – | backward_elimination 0.1959, best_party 0.1563, cost_aware 0.1521, diversity_selection 0.1567, dynamic_selection 0.4513, equal_weights 0.4475, exhaustive_selection 0.1179, forward_selection 0.1417, learned_weights 0.4793, stacking 0.4911, threshold 0.1522, top_k 0.1453 | – | – |
| 6 | – | – | 0.0170 | 0.1684 | – | – | – |
| 7 | – | – | 0.0160 | 0.1318 | – | – | – |
| 8 | – | – | 2.3841 | – | backward_elimination 0.1546, best_party 0.2002, cost_aware 0.1170, diversity_selection 0.1133, dynamic_selection 0.3358, equal_weights 0.3168, exhaustive_selection 0.1021, forward_selection 0.1040, learned_weights 0.3369, stacking 0.3108, threshold 0.1023, top_k 0.1062 | – | – |
| 9 | – | – | 2.5160 | 0.1855 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
