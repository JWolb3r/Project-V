# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55747 | 0.86995 |
| 3 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.58520 | 0.87803 |
| 3 | bank-marketing | knn | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.58520 | 0.87803 |
| 3 | bank-marketing | knn | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.58520 | 0.87803 |
| 3 | bank-marketing | knn | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.58520 | 0.87803 |
| 3 | bank-marketing | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49177 | 0.88378 |
| 3 | bank-marketing | knn | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53378 | 0.88698 |
| 3 | bank-marketing | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.58520 | 0.87803 |
| 3 | bank-marketing | knn | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.58520 | 0.87803 |
| 3 | bank-marketing | knn | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53310 | 0.88610 |
| 3 | bank-marketing | knn | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54123 | 0.88632 |
| 3 | bank-marketing | knn | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53378 | 0.88698 |
| 3 | bank-marketing | knn | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.58520 | 0.87803 |
| 4 | bank-marketing | knn | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.52238 | 0.87228 |
| 5 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60010 | 0.87305 |
| 5 | bank-marketing | knn | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60010 | 0.87305 |
| 5 | bank-marketing | knn | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60010 | 0.87305 |
| 5 | bank-marketing | knn | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60010 | 0.87305 |
| 5 | bank-marketing | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49198 | 0.88422 |
| 5 | bank-marketing | knn | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54115 | 0.88709 |
| 5 | bank-marketing | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60010 | 0.87305 |
| 5 | bank-marketing | knn | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60010 | 0.87305 |
| 5 | bank-marketing | knn | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55778 | 0.88864 |
| 5 | bank-marketing | knn | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56957 | 0.88743 |
| 5 | bank-marketing | knn | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56740 | 0.88842 |
| 5 | bank-marketing | knn | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60010 | 0.87305 |
| 6 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 7 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60241 | 0.89030 |
| 7 | bank-marketing | knn | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60241 | 0.89030 |
| 7 | bank-marketing | knn | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60241 | 0.89030 |
| 7 | bank-marketing | knn | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60241 | 0.89030 |
| 7 | bank-marketing | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50319 | 0.88610 |
| 7 | bank-marketing | knn | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.52532 | 0.88676 |
| 7 | bank-marketing | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60241 | 0.89030 |
| 7 | bank-marketing | knn | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60241 | 0.89030 |
| 7 | bank-marketing | knn | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56182 | 0.89008 |
| 7 | bank-marketing | knn | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57657 | 0.88942 |
| 7 | bank-marketing | knn | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54189 | 0.88798 |
| 7 | bank-marketing | knn | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60241 | 0.89030 |
| 8 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 9 | bank-marketing | knn | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59176 | 0.88079 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.05645 | -0.01659 |
| 3 | backward_elimination | 8 | paired | -0.02871 | -0.00851 |
| 3 | best_party | 8 | paired | -0.02871 | -0.00851 |
| 3 | cost_aware | 8 | paired | -0.02871 | -0.00851 |
| 3 | diversity_selection | 8 | paired | -0.02871 | -0.00851 |
| 3 | dynamic_selection | 8 | paired | -0.12214 | -0.00276 |
| 3 | equal_weights | 8 | paired | -0.08013 | +0.00044 |
| 3 | exhaustive_selection | 8 | paired | -0.02871 | -0.00851 |
| 3 | forward_selection | 8 | paired | -0.02871 | -0.00851 |
| 3 | learned_weights | 8 | paired | -0.08081 | -0.00044 |
| 3 | stacking | 8 | paired | -0.07268 | -0.00022 |
| 3 | threshold | 8 | paired | -0.08013 | +0.00044 |
| 3 | top_k | 8 | paired | -0.02871 | -0.00851 |
| 4 | – | 1 | paired | -0.09245 | -0.01261 |
| 5 | backward_elimination | 6 | paired | -0.02629 | -0.01404 |
| 5 | best_party | 6 | paired | -0.02629 | -0.01404 |
| 5 | cost_aware | 6 | paired | -0.02629 | -0.01404 |
| 5 | diversity_selection | 6 | paired | -0.02629 | -0.01404 |
| 5 | dynamic_selection | 6 | paired | -0.13442 | -0.00288 |
| 5 | equal_weights | 6 | paired | -0.08524 | +0.00000 |
| 5 | exhaustive_selection | 6 | paired | -0.02629 | -0.01404 |
| 5 | forward_selection | 6 | paired | -0.02629 | -0.01404 |
| 5 | learned_weights | 6 | paired | -0.06862 | +0.00155 |
| 5 | stacking | 6 | paired | -0.05682 | +0.00033 |
| 5 | threshold | 6 | paired | -0.05900 | +0.00133 |
| 5 | top_k | 6 | paired | -0.02629 | -0.01404 |
| 7 | backward_elimination | 1 | paired | -0.01242 | +0.00542 |
| 7 | best_party | 1 | paired | -0.01242 | +0.00542 |
| 7 | cost_aware | 1 | paired | -0.01242 | +0.00542 |
| 7 | diversity_selection | 1 | paired | -0.01242 | +0.00542 |
| 7 | dynamic_selection | 1 | paired | -0.11164 | +0.00122 |
| 7 | equal_weights | 1 | paired | -0.08951 | +0.00188 |
| 7 | exhaustive_selection | 1 | paired | -0.01242 | +0.00542 |
| 7 | forward_selection | 1 | paired | -0.01242 | +0.00542 |
| 7 | learned_weights | 1 | paired | -0.05301 | +0.00520 |
| 7 | stacking | 1 | paired | -0.03827 | +0.00453 |
| 7 | threshold | 1 | paired | -0.07295 | +0.00310 |
| 7 | top_k | 1 | paired | -0.01242 | +0.00542 |
| 9 | – | 6 | paired | -0.03463 | -0.00630 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02247 | -0.00571 |
| knn | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02247 | -0.00571 |
| knn | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05592 | +0.00155 |
| knn | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07069 | +0.00162 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12274 | -0.00147 |
| knn | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06748 | +0.00210 |
| knn | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02247 | -0.00571 |
| knn | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02247 | -0.00571 |
| knn | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02247 | -0.00571 |
| knn | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08496 | +0.00077 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02247 | -0.00571 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02247 | -0.00571 |
| knn | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06118 | -0.01183 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1424 | 1.2733 | – | – | – |
| 2 | – | – | 0.0254 | 0.1763 | – | 458752 | – |
| 3 | – | – | 0.2824 | – | backward_elimination 0.3266, best_party 0.3235, cost_aware 0.2556, diversity_selection 0.2823, dynamic_selection 1.4994, equal_weights 1.5354, exhaustive_selection 0.3293, forward_selection 0.3186, learned_weights 1.5044, stacking 1.5187, threshold 1.4977, top_k 0.3237 | 6602752 | – |
| 4 | – | – | 0.0269 | 0.8846 | – | 417792 | – |
| 5 | – | – | 0.2507 | – | backward_elimination 0.5600, best_party 0.5589, cost_aware 0.6879, diversity_selection 0.6263, dynamic_selection 1.3855, equal_weights 1.3924, exhaustive_selection 0.5970, forward_selection 0.5802, learned_weights 1.4284, stacking 1.4229, threshold 1.1887, top_k 0.5930 | 5447680 | – |
| 6 | – | – | 0.1226 | 1.2634 | – | – | – |
| 7 | – | – | 0.2330 | – | backward_elimination 0.5670, best_party 0.5258, cost_aware 0.5582, diversity_selection 0.5304, dynamic_selection 1.7134, equal_weights 1.7370, exhaustive_selection 0.5439, forward_selection 0.6486, learned_weights 1.8063, stacking 1.7214, threshold 1.4320, top_k 0.7006 | 5750784 | – |
| 8 | – | – | 0.1561 | 1.3430 | – | – | – |
| 9 | – | – | 0.0244 | 0.8910 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
