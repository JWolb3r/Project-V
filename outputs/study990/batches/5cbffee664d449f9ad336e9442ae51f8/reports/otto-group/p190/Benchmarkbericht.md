# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 2 | otto-group | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66929 | 0.75485 |
| 2 | otto-group | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64947 | 0.73319 |
| 2 | otto-group | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64947 | 0.73319 |
| 2 | otto-group | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66929 | 0.75485 |
| 2 | otto-group | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64703 | 0.75024 |
| 2 | otto-group | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66929 | 0.75485 |
| 2 | otto-group | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66929 | 0.75485 |
| 2 | otto-group | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66929 | 0.75485 |
| 2 | otto-group | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67631 | 0.75517 |
| 2 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69522 | 0.76883 |
| 2 | otto-group | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64947 | 0.73319 |
| 2 | otto-group | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66929 | 0.75485 |
| 3 | otto-group | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65565 | 0.73295 |
| 4 | otto-group | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64838 | 0.73239 |
| 5 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 6 | otto-group | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67577 | 0.75315 |
| 6 | otto-group | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65565 | 0.73295 |
| 6 | otto-group | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65565 | 0.73295 |
| 6 | otto-group | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67577 | 0.75315 |
| 6 | otto-group | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65464 | 0.74596 |
| 6 | otto-group | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67577 | 0.75315 |
| 6 | otto-group | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67577 | 0.75315 |
| 6 | otto-group | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67577 | 0.75315 |
| 6 | otto-group | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67565 | 0.74968 |
| 6 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69754 | 0.76495 |
| 6 | otto-group | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65565 | 0.73295 |
| 6 | otto-group | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67577 | 0.75315 |
| 7 | otto-group | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68076 | 0.75751 |
| 7 | otto-group | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64838 | 0.73239 |
| 7 | otto-group | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68076 | 0.75751 |
| 7 | otto-group | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68076 | 0.75751 |
| 7 | otto-group | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65176 | 0.75420 |
| 7 | otto-group | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68076 | 0.75751 |
| 7 | otto-group | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68076 | 0.75751 |
| 7 | otto-group | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68076 | 0.75751 |
| 7 | otto-group | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67395 | 0.75275 |
| 7 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69772 | 0.76761 |
| 7 | otto-group | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64838 | 0.73239 |
| 7 | otto-group | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68076 | 0.75751 |
| 8 | otto-group | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64947 | 0.73319 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.03756 | -0.01244 |
| 2 | best_party | 1 | paired | -0.05738 | -0.03410 |
| 2 | cost_aware | 1 | paired | -0.05738 | -0.03410 |
| 2 | diversity_selection | 1 | paired | -0.03756 | -0.01244 |
| 2 | dynamic_selection | 1 | paired | -0.05981 | -0.01705 |
| 2 | equal_weights | 1 | paired | -0.03756 | -0.01244 |
| 2 | exhaustive_selection | 1 | paired | -0.03756 | -0.01244 |
| 2 | forward_selection | 1 | paired | -0.03756 | -0.01244 |
| 2 | learned_weights | 1 | paired | -0.03054 | -0.01212 |
| 2 | stacking | 1 | paired | -0.01163 | +0.00154 |
| 2 | threshold | 1 | paired | -0.05738 | -0.03410 |
| 2 | top_k | 1 | paired | -0.03756 | -0.01244 |
| 3 | – | 9 | paired | -0.05190 | -0.03458 |
| 4 | – | 5 | paired | -0.05975 | -0.03515 |
| 6 | backward_elimination | 9 | paired | -0.03178 | -0.01438 |
| 6 | best_party | 9 | paired | -0.05190 | -0.03458 |
| 6 | cost_aware | 9 | paired | -0.05190 | -0.03458 |
| 6 | diversity_selection | 9 | paired | -0.03178 | -0.01438 |
| 6 | dynamic_selection | 9 | paired | -0.05291 | -0.02157 |
| 6 | equal_weights | 9 | paired | -0.03178 | -0.01438 |
| 6 | exhaustive_selection | 9 | paired | -0.03178 | -0.01438 |
| 6 | forward_selection | 9 | paired | -0.03178 | -0.01438 |
| 6 | learned_weights | 9 | paired | -0.03190 | -0.01786 |
| 6 | stacking | 9 | paired | -0.01001 | -0.00259 |
| 6 | threshold | 9 | paired | -0.05190 | -0.03458 |
| 6 | top_k | 9 | paired | -0.03178 | -0.01438 |
| 7 | backward_elimination | 5 | paired | -0.02737 | -0.01002 |
| 7 | best_party | 5 | paired | -0.05975 | -0.03515 |
| 7 | cost_aware | 5 | paired | -0.02737 | -0.01002 |
| 7 | diversity_selection | 5 | paired | -0.02737 | -0.01002 |
| 7 | dynamic_selection | 5 | paired | -0.05637 | -0.01333 |
| 7 | equal_weights | 5 | paired | -0.02737 | -0.01002 |
| 7 | exhaustive_selection | 5 | paired | -0.02737 | -0.01002 |
| 7 | forward_selection | 5 | paired | -0.02737 | -0.01002 |
| 7 | learned_weights | 5 | paired | -0.03418 | -0.01479 |
| 7 | stacking | 5 | paired | -0.01041 | +0.00008 |
| 7 | threshold | 5 | paired | -0.05975 | -0.03515 |
| 7 | top_k | 5 | paired | -0.02737 | -0.01002 |
| 8 | – | 1 | paired | -0.05738 | -0.03410 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03223 | -0.01228 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03221 | -0.01492 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.05634 | -0.03461 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01068 | -0.00032 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03223 | -0.01228 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03223 | -0.01228 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.05634 | -0.03461 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.05634 | -0.03461 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03223 | -0.01228 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.05636 | -0.01732 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04555 | -0.02623 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03223 | -0.01228 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03223 | -0.01228 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4017 | 3.1807 | – | – | – |
| 2 | – | – | 0.4917 | – | backward_elimination 6.2872, best_party 3.3625, cost_aware 3.4219, diversity_selection 7.5826, dynamic_selection 6.9996, equal_weights 5.9155, exhaustive_selection 5.9492, forward_selection 6.2595, learned_weights 7.2319, stacking 5.3333, threshold 3.6065, top_k 7.5152 | 11141120 | – |
| 3 | – | – | 0.0806 | 2.8653 | – | 1196032 | – |
| 4 | – | – | 0.1050 | 3.9532 | – | 1130496 | – |
| 5 | – | – | 0.5196 | 6.0313 | – | – | – |
| 6 | – | – | 0.5944 | – | backward_elimination 6.8079, best_party 3.0677, cost_aware 3.5218, diversity_selection 7.6217, dynamic_selection 5.7168, equal_weights 5.0250, exhaustive_selection 5.2042, forward_selection 6.1619, learned_weights 5.5063, stacking 6.1552, threshold 2.7758, top_k 5.3712 | 12533760 | – |
| 7 | – | – | 0.6262 | – | backward_elimination 6.4878, best_party 2.9808, cost_aware 5.0855, diversity_selection 6.0265, dynamic_selection 5.3888, equal_weights 5.8494, exhaustive_selection 6.1790, forward_selection 7.7378, learned_weights 6.3210, stacking 6.1126, threshold 2.5086, top_k 5.5423 | 11198464 | – |
| 8 | – | – | 0.1265 | 3.1956 | – | 1294336 | – |
| 9 | – | – | 0.4319 | 4.6073 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
