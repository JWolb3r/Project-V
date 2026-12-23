# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 3 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 4 | scania-aps-failure | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83920 | 0.98762 |
| 5 | scania-aps-failure | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82442 | 0.98744 |
| 5 | scania-aps-failure | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84359 | 0.98800 |
| 5 | scania-aps-failure | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84359 | 0.98800 |
| 5 | scania-aps-failure | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83416 | 0.98787 |
| 5 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80105 | 0.98644 |
| 5 | scania-aps-failure | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82442 | 0.98744 |
| 5 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83416 | 0.98787 |
| 5 | scania-aps-failure | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83416 | 0.98787 |
| 5 | scania-aps-failure | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82791 | 0.98769 |
| 5 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86909 | 0.98931 |
| 5 | scania-aps-failure | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82442 | 0.98744 |
| 5 | scania-aps-failure | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83136 | 0.98781 |
| 6 | scania-aps-failure | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78027 | 0.98444 |
| 7 | scania-aps-failure | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80634 | 0.98538 |
| 8 | scania-aps-failure | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83355 | 0.98775 |
| 8 | scania-aps-failure | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82675 | 0.98681 |
| 8 | scania-aps-failure | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82675 | 0.98681 |
| 8 | scania-aps-failure | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82675 | 0.98681 |
| 8 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79390 | 0.98587 |
| 8 | scania-aps-failure | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83355 | 0.98775 |
| 8 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83463 | 0.98775 |
| 8 | scania-aps-failure | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82675 | 0.98681 |
| 8 | scania-aps-failure | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83409 | 0.98775 |
| 8 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86830 | 0.98944 |
| 8 | scania-aps-failure | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83355 | 0.98775 |
| 8 | scania-aps-failure | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83463 | 0.98775 |
| 9 | scania-aps-failure | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81978 | 0.98706 |
| 9 | scania-aps-failure | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81671 | 0.98631 |
| 9 | scania-aps-failure | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81671 | 0.98631 |
| 9 | scania-aps-failure | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81671 | 0.98631 |
| 9 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.77961 | 0.98538 |
| 9 | scania-aps-failure | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81978 | 0.98706 |
| 9 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82446 | 0.98725 |
| 9 | scania-aps-failure | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81671 | 0.98631 |
| 9 | scania-aps-failure | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82444 | 0.98731 |
| 9 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85517 | 0.98875 |
| 9 | scania-aps-failure | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81978 | 0.98706 |
| 9 | scania-aps-failure | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81978 | 0.98706 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | – | 2 | paired | +0.00351 | -0.00013 |
| 5 | backward_elimination | 3 | paired | -0.00840 | +0.00006 |
| 5 | best_party | 3 | paired | +0.01076 | +0.00062 |
| 5 | cost_aware | 3 | paired | +0.01076 | +0.00062 |
| 5 | diversity_selection | 3 | paired | +0.00134 | +0.00050 |
| 5 | dynamic_selection | 3 | paired | -0.03177 | -0.00094 |
| 5 | equal_weights | 3 | paired | -0.00840 | +0.00006 |
| 5 | exhaustive_selection | 3 | paired | +0.00134 | +0.00050 |
| 5 | forward_selection | 3 | paired | +0.00134 | +0.00050 |
| 5 | learned_weights | 3 | paired | -0.00491 | +0.00031 |
| 5 | stacking | 3 | paired | +0.03626 | +0.00194 |
| 5 | threshold | 3 | paired | -0.00840 | +0.00006 |
| 5 | top_k | 3 | paired | -0.00146 | +0.00044 |
| 6 | – | 3 | paired | -0.05255 | -0.00294 |
| 7 | – | 1 | paired | -0.02579 | -0.00162 |
| 8 | backward_elimination | 1 | paired | +0.00142 | +0.00075 |
| 8 | best_party | 1 | paired | -0.00538 | -0.00019 |
| 8 | cost_aware | 1 | paired | -0.00538 | -0.00019 |
| 8 | diversity_selection | 1 | paired | -0.00538 | -0.00019 |
| 8 | dynamic_selection | 1 | paired | -0.03823 | -0.00113 |
| 8 | equal_weights | 1 | paired | +0.00142 | +0.00075 |
| 8 | exhaustive_selection | 1 | paired | +0.00250 | +0.00075 |
| 8 | forward_selection | 1 | paired | -0.00538 | -0.00019 |
| 8 | learned_weights | 1 | paired | +0.00196 | +0.00075 |
| 8 | stacking | 1 | paired | +0.03617 | +0.00244 |
| 8 | threshold | 1 | paired | +0.00142 | +0.00075 |
| 8 | top_k | 1 | paired | +0.00250 | +0.00075 |
| 9 | backward_elimination | 2 | paired | -0.01591 | -0.00069 |
| 9 | best_party | 2 | paired | -0.01899 | -0.00144 |
| 9 | cost_aware | 2 | paired | -0.01899 | -0.00144 |
| 9 | diversity_selection | 2 | paired | -0.01899 | -0.00144 |
| 9 | dynamic_selection | 2 | paired | -0.05608 | -0.00238 |
| 9 | equal_weights | 2 | paired | -0.01591 | -0.00069 |
| 9 | exhaustive_selection | 2 | paired | -0.01124 | -0.00050 |
| 9 | forward_selection | 2 | paired | -0.01899 | -0.00144 |
| 9 | learned_weights | 2 | paired | -0.01125 | -0.00044 |
| 9 | stacking | 2 | paired | +0.01948 | +0.00100 |
| 9 | threshold | 2 | paired | -0.01591 | -0.00069 |
| 9 | top_k | 2 | paired | -0.01591 | -0.00069 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00763 | +0.00004 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00763 | +0.00004 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00763 | +0.00004 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00247 | +0.00025 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00453 | -0.00033 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00767 | -0.00038 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00453 | -0.00033 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.03064 | +0.00179 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00473 | +0.00021 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00496 | +0.00017 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00767 | -0.00038 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02495 | -0.00156 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04203 | -0.00148 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.5208 | 19.0182 | – | – | – |
| 2 | – | – | 1.0077 | 14.8084 | – | – | – |
| 3 | – | – | 1.0398 | 19.3712 | – | – | – |
| 4 | – | – | 129.4795 | 4.7708 | – | 5156864 | – |
| 5 | – | – | 4.7564 | – | backward_elimination 36.0348, best_party 6.4103, cost_aware 5.0242, diversity_selection 15.9430, dynamic_selection 28.4313, equal_weights 30.4592, exhaustive_selection 17.2894, forward_selection 18.9474, learned_weights 30.9686, stacking 29.8757, threshold 32.2876, top_k 16.3816 | 23687168 | – |
| 6 | – | – | 0.2710 | 8.5821 | – | 4009984 | – |
| 7 | – | – | 0.3208 | 6.9636 | – | 4423680 | – |
| 8 | – | – | 79.6297 | – | backward_elimination 30.1778, best_party 5.3949, cost_aware 7.8063, diversity_selection 6.2421, dynamic_selection 34.1760, equal_weights 35.0141, exhaustive_selection 17.6347, forward_selection 4.0369, learned_weights 32.6154, stacking 31.0823, threshold 35.1594, top_k 21.8461 | 22663168 | – |
| 9 | – | – | 3.6999 | – | backward_elimination 28.1793, best_party 7.7152, cost_aware 4.9907, diversity_selection 6.6012, dynamic_selection 20.6783, equal_weights 15.4327, exhaustive_selection 8.7006, forward_selection 3.8941, learned_weights 17.0369, stacking 18.3349, threshold 16.8086, top_k 16.2749 | 23867392 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
