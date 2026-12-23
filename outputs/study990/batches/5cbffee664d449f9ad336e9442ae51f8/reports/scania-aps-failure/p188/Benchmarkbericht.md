# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84916 | 0.98850 |
| 1 | scania-aps-failure | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84916 | 0.98850 |
| 1 | scania-aps-failure | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84916 | 0.98850 |
| 1 | scania-aps-failure | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84916 | 0.98850 |
| 1 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81430 | 0.98694 |
| 1 | scania-aps-failure | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81910 | 0.98719 |
| 1 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84916 | 0.98850 |
| 1 | scania-aps-failure | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84916 | 0.98850 |
| 1 | scania-aps-failure | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84466 | 0.98844 |
| 1 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85173 | 0.98862 |
| 1 | scania-aps-failure | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81910 | 0.98719 |
| 1 | scania-aps-failure | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84916 | 0.98850 |
| 2 | scania-aps-failure | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81889 | 0.98656 |
| 2 | scania-aps-failure | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81889 | 0.98656 |
| 2 | scania-aps-failure | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81889 | 0.98656 |
| 2 | scania-aps-failure | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81889 | 0.98656 |
| 2 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81456 | 0.98669 |
| 2 | scania-aps-failure | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81456 | 0.98669 |
| 2 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81889 | 0.98656 |
| 2 | scania-aps-failure | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81889 | 0.98656 |
| 2 | scania-aps-failure | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83121 | 0.98738 |
| 2 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84864 | 0.98819 |
| 2 | scania-aps-failure | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81456 | 0.98669 |
| 2 | scania-aps-failure | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81889 | 0.98656 |
| 3 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 4 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 5 | scania-aps-failure | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84916 | 0.98850 |
| 6 | scania-aps-failure | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83388 | 0.98738 |
| 7 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 8 | scania-aps-failure | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81541 | 0.98644 |
| 8 | scania-aps-failure | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81541 | 0.98644 |
| 8 | scania-aps-failure | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81541 | 0.98644 |
| 8 | scania-aps-failure | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81541 | 0.98644 |
| 8 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81211 | 0.98662 |
| 8 | scania-aps-failure | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81211 | 0.98662 |
| 8 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81541 | 0.98644 |
| 8 | scania-aps-failure | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81541 | 0.98644 |
| 8 | scania-aps-failure | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82107 | 0.98687 |
| 8 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84302 | 0.98794 |
| 8 | scania-aps-failure | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81211 | 0.98662 |
| 8 | scania-aps-failure | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81541 | 0.98644 |
| 9 | scania-aps-failure | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81541 | 0.98644 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.01346 | +0.00075 |
| 1 | best_party | 4 | paired | +0.01346 | +0.00075 |
| 1 | cost_aware | 4 | paired | +0.01346 | +0.00075 |
| 1 | diversity_selection | 4 | paired | +0.01346 | +0.00075 |
| 1 | dynamic_selection | 4 | paired | -0.02139 | -0.00081 |
| 1 | equal_weights | 4 | paired | -0.01660 | -0.00056 |
| 1 | exhaustive_selection | 4 | paired | +0.01346 | +0.00075 |
| 1 | forward_selection | 4 | paired | +0.01346 | +0.00075 |
| 1 | learned_weights | 4 | paired | +0.00897 | +0.00069 |
| 1 | stacking | 4 | paired | +0.01604 | +0.00087 |
| 1 | threshold | 4 | paired | -0.01660 | -0.00056 |
| 1 | top_k | 4 | paired | +0.01346 | +0.00075 |
| 2 | backward_elimination | 3 | paired | -0.01324 | -0.00044 |
| 2 | best_party | 3 | paired | -0.01324 | -0.00044 |
| 2 | cost_aware | 3 | paired | -0.01324 | -0.00044 |
| 2 | diversity_selection | 3 | paired | -0.01324 | -0.00044 |
| 2 | dynamic_selection | 3 | paired | -0.01757 | -0.00031 |
| 2 | equal_weights | 3 | paired | -0.01757 | -0.00031 |
| 2 | exhaustive_selection | 3 | paired | -0.01324 | -0.00044 |
| 2 | forward_selection | 3 | paired | -0.01324 | -0.00044 |
| 2 | learned_weights | 3 | paired | -0.00092 | +0.00038 |
| 2 | stacking | 3 | paired | +0.01651 | +0.00119 |
| 2 | threshold | 3 | paired | -0.01757 | -0.00031 |
| 2 | top_k | 3 | paired | -0.01324 | -0.00044 |
| 5 | – | 4 | paired | +0.01346 | +0.00075 |
| 6 | – | 3 | paired | +0.00175 | +0.00038 |
| 8 | backward_elimination | 7 | paired | -0.01741 | -0.00094 |
| 8 | best_party | 7 | paired | -0.01741 | -0.00094 |
| 8 | cost_aware | 7 | paired | -0.01741 | -0.00094 |
| 8 | diversity_selection | 7 | paired | -0.01741 | -0.00094 |
| 8 | dynamic_selection | 7 | paired | -0.02071 | -0.00075 |
| 8 | equal_weights | 7 | paired | -0.02071 | -0.00075 |
| 8 | exhaustive_selection | 7 | paired | -0.01741 | -0.00094 |
| 8 | forward_selection | 7 | paired | -0.01741 | -0.00094 |
| 8 | learned_weights | 7 | paired | -0.01175 | -0.00050 |
| 8 | stacking | 7 | paired | +0.01020 | +0.00056 |
| 8 | threshold | 7 | paired | -0.02071 | -0.00075 |
| 8 | top_k | 7 | paired | -0.01741 | -0.00094 |
| 9 | – | 7 | paired | -0.01741 | -0.00094 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00573 | -0.00021 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01425 | +0.00087 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00573 | -0.00021 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00573 | -0.00021 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00573 | -0.00021 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00573 | -0.00021 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00073 | +0.00006 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00573 | -0.00021 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01989 | -0.00062 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01829 | -0.00054 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01829 | -0.00054 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00123 | +0.00019 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00573 | -0.00021 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.6120 | – | backward_elimination 6.2619, best_party 6.0471, cost_aware 7.1479, diversity_selection 7.6459, dynamic_selection 14.7228, equal_weights 12.2926, exhaustive_selection 8.5621, forward_selection 6.5173, learned_weights 17.2804, stacking 14.0099, threshold 12.5099, top_k 6.8136 | 23314432 | – |
| 2 | – | – | 3.0374 | – | backward_elimination 6.4596, best_party 7.1520, cost_aware 8.2463, diversity_selection 7.3631, dynamic_selection 13.2498, equal_weights 16.0446, exhaustive_selection 9.0619, forward_selection 7.4712, learned_weights 14.6925, stacking 16.4601, threshold 13.9068, top_k 7.7330 | 24313856 | – |
| 3 | – | – | 1.4321 | 14.8753 | – | – | – |
| 4 | – | – | 1.6590 | 10.8279 | – | – | – |
| 5 | – | – | 0.3616 | 7.7412 | – | 4677632 | – |
| 6 | – | – | 0.3569 | 7.0868 | – | 4857856 | – |
| 7 | – | – | 1.7889 | 14.8073 | – | – | – |
| 8 | – | – | 3.3581 | – | backward_elimination 8.9870, best_party 8.5566, cost_aware 6.8449, diversity_selection 7.4708, dynamic_selection 15.9104, equal_weights 13.3823, exhaustive_selection 7.1590, forward_selection 8.6268, learned_weights 15.0488, stacking 14.7284, threshold 14.2917, top_k 8.6802 | 23613440 | – |
| 9 | – | – | 0.3801 | 9.3759 | – | 4399104 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
