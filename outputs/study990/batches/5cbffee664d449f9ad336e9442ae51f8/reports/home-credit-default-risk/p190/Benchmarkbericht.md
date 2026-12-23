# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50362 | 0.91337 |
| 1 | home-credit-default-risk | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50362 | 0.91337 |
| 1 | home-credit-default-risk | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50362 | 0.91337 |
| 1 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50362 | 0.91337 |
| 1 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.48057 | 0.91926 |
| 1 | home-credit-default-risk | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.48073 | 0.91913 |
| 1 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50362 | 0.91337 |
| 1 | home-credit-default-risk | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50362 | 0.91337 |
| 1 | home-credit-default-risk | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.48448 | 0.91854 |
| 1 | home-credit-default-risk | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.48073 | 0.91913 |
| 1 | home-credit-default-risk | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50362 | 0.91337 |
| 2 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 3 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50359 | 0.91332 |
| 3 | home-credit-default-risk | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50359 | 0.91332 |
| 3 | home-credit-default-risk | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50359 | 0.91332 |
| 3 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50359 | 0.91332 |
| 3 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47955 | 0.91919 |
| 3 | home-credit-default-risk | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47990 | 0.91901 |
| 3 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50359 | 0.91332 |
| 3 | home-credit-default-risk | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50359 | 0.91332 |
| 3 | home-credit-default-risk | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.48465 | 0.91846 |
| 3 | home-credit-default-risk | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47990 | 0.91901 |
| 3 | home-credit-default-risk | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50359 | 0.91332 |
| 4 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 5 | home-credit-default-risk | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50359 | 0.91332 |
| 6 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |
| 7 | home-credit-default-risk | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50554 | 0.91293 |
| 8 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50554 | 0.91293 |
| 8 | home-credit-default-risk | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50554 | 0.91293 |
| 8 | home-credit-default-risk | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50554 | 0.91293 |
| 8 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50554 | 0.91293 |
| 8 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47915 | 0.91921 |
| 8 | home-credit-default-risk | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47952 | 0.91909 |
| 8 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50554 | 0.91293 |
| 8 | home-credit-default-risk | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50554 | 0.91293 |
| 8 | home-credit-default-risk | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.48297 | 0.91810 |
| 8 | home-credit-default-risk | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47952 | 0.91909 |
| 8 | home-credit-default-risk | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50554 | 0.91293 |
| 9 | home-credit-default-risk | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50362 | 0.91337 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.00535 | +0.00016 |
| 1 | best_party | 2 | paired | +0.00535 | +0.00016 |
| 1 | cost_aware | 2 | paired | +0.00535 | +0.00016 |
| 1 | diversity_selection | 2 | paired | +0.00535 | +0.00016 |
| 1 | dynamic_selection | 2 | paired | -0.01770 | +0.00605 |
| 1 | equal_weights | 2 | paired | -0.01754 | +0.00592 |
| 1 | exhaustive_selection | 2 | paired | +0.00535 | +0.00016 |
| 1 | forward_selection | 2 | paired | +0.00535 | +0.00016 |
| 1 | learned_weights | 2 | paired | -0.01379 | +0.00533 |
| 1 | stacking | 2 | paired | -0.01930 | +0.00606 |
| 1 | threshold | 2 | paired | -0.01754 | +0.00592 |
| 1 | top_k | 2 | paired | +0.00535 | +0.00016 |
| 3 | backward_elimination | 4 | paired | +0.00269 | -0.00002 |
| 3 | best_party | 4 | paired | +0.00269 | -0.00002 |
| 3 | cost_aware | 4 | paired | +0.00269 | -0.00002 |
| 3 | diversity_selection | 4 | paired | +0.00269 | -0.00002 |
| 3 | dynamic_selection | 4 | paired | -0.02135 | +0.00585 |
| 3 | equal_weights | 4 | paired | -0.02100 | +0.00567 |
| 3 | exhaustive_selection | 4 | paired | +0.00269 | -0.00002 |
| 3 | forward_selection | 4 | paired | +0.00269 | -0.00002 |
| 3 | learned_weights | 4 | paired | -0.01625 | +0.00512 |
| 3 | stacking | 4 | paired | -0.02193 | +0.00593 |
| 3 | threshold | 4 | paired | -0.02100 | +0.00567 |
| 3 | top_k | 4 | paired | +0.00269 | -0.00002 |
| 5 | – | 4 | paired | +0.00269 | -0.00002 |
| 7 | – | 6 | paired | +0.00612 | -0.00052 |
| 8 | backward_elimination | 6 | paired | +0.00612 | -0.00052 |
| 8 | best_party | 6 | paired | +0.00612 | -0.00052 |
| 8 | cost_aware | 6 | paired | +0.00612 | -0.00052 |
| 8 | diversity_selection | 6 | paired | +0.00612 | -0.00052 |
| 8 | dynamic_selection | 6 | paired | -0.02027 | +0.00576 |
| 8 | equal_weights | 6 | paired | -0.01990 | +0.00564 |
| 8 | exhaustive_selection | 6 | paired | +0.00612 | -0.00052 |
| 8 | forward_selection | 6 | paired | +0.00612 | -0.00052 |
| 8 | learned_weights | 6 | paired | -0.01645 | +0.00465 |
| 8 | stacking | 6 | paired | -0.02045 | +0.00582 |
| 8 | threshold | 6 | paired | -0.01990 | +0.00564 |
| 8 | top_k | 6 | paired | +0.00612 | -0.00052 |
| 9 | – | 2 | paired | +0.00535 | +0.00016 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01948 | +0.00574 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00472 | -0.00012 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01948 | +0.00574 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00472 | -0.00012 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00472 | -0.00012 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00472 | -0.00012 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00472 | -0.00012 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01550 | +0.00503 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00472 | -0.00012 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00472 | -0.00012 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01977 | +0.00589 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00472 | -0.00012 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.1080 | – | backward_elimination 178.7226, best_party 170.5683, cost_aware 172.0473, diversity_selection 172.2282, dynamic_selection 289.4981, equal_weights 272.6360, exhaustive_selection 177.3635, forward_selection 175.4002, learned_weights 296.0725, stacking 291.6317, threshold 281.5367, top_k 164.1553 | 30212096 | – |
| 2 | – | – | 4.4231 | 244.7664 | – | – | – |
| 3 | – | – | 4.1075 | – | backward_elimination 189.2823, best_party 183.2013, cost_aware 177.2389, diversity_selection 174.8526, dynamic_selection 270.4956, equal_weights 281.3435, exhaustive_selection 172.5253, forward_selection 171.4447, learned_weights 272.2369, stacking 276.4339, threshold 278.2166, top_k 189.3959 | 35115008 | – |
| 4 | – | – | 6.1577 | 252.5444 | – | – | – |
| 5 | – | – | 0.9118 | 180.9480 | – | 7372800 | – |
| 6 | – | – | 5.3102 | 248.7927 | – | – | – |
| 7 | – | – | 0.9129 | 163.6463 | – | 7372800 | – |
| 8 | – | – | 4.0916 | – | backward_elimination 173.6158, best_party 165.8336, cost_aware 166.5475, diversity_selection 161.8372, dynamic_selection 281.6351, equal_weights 288.0153, exhaustive_selection 159.5058, forward_selection 163.1670, learned_weights 286.6319, stacking 289.2512, threshold 270.7023, top_k 146.1073 | 21979136 | – |
| 9 | – | – | 0.8244 | 177.4979 | – | 7380992 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
