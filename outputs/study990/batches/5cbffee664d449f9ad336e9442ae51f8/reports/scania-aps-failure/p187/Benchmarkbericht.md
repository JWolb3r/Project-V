# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81541 | 0.98644 |
| 2 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 3 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 4 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 5 | scania-aps-failure | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81889 | 0.98656 |
| 5 | scania-aps-failure | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81889 | 0.98656 |
| 5 | scania-aps-failure | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81889 | 0.98656 |
| 5 | scania-aps-failure | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81889 | 0.98656 |
| 5 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81456 | 0.98669 |
| 5 | scania-aps-failure | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81456 | 0.98669 |
| 5 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81889 | 0.98656 |
| 5 | scania-aps-failure | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81889 | 0.98656 |
| 5 | scania-aps-failure | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83121 | 0.98738 |
| 5 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84864 | 0.98819 |
| 5 | scania-aps-failure | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81456 | 0.98669 |
| 5 | scania-aps-failure | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81889 | 0.98656 |
| 6 | scania-aps-failure | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84916 | 0.98850 |
| 6 | scania-aps-failure | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84916 | 0.98850 |
| 6 | scania-aps-failure | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84916 | 0.98850 |
| 6 | scania-aps-failure | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84916 | 0.98850 |
| 6 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81430 | 0.98694 |
| 6 | scania-aps-failure | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81910 | 0.98719 |
| 6 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84916 | 0.98850 |
| 6 | scania-aps-failure | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84916 | 0.98850 |
| 6 | scania-aps-failure | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84466 | 0.98844 |
| 6 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85173 | 0.98862 |
| 6 | scania-aps-failure | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81910 | 0.98719 |
| 6 | scania-aps-failure | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84916 | 0.98850 |
| 7 | scania-aps-failure | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84916 | 0.98850 |
| 8 | scania-aps-failure | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81541 | 0.98644 |
| 8 | scania-aps-failure | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81541 | 0.98644 |
| 8 | scania-aps-failure | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81541 | 0.98644 |
| 8 | scania-aps-failure | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81541 | 0.98644 |
| 8 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81211 | 0.98662 |
| 8 | scania-aps-failure | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81211 | 0.98662 |
| 8 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81541 | 0.98644 |
| 8 | scania-aps-failure | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81541 | 0.98644 |
| 8 | scania-aps-failure | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82107 | 0.98687 |
| 8 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84302 | 0.98794 |
| 8 | scania-aps-failure | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81211 | 0.98662 |
| 8 | scania-aps-failure | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81541 | 0.98644 |
| 9 | scania-aps-failure | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83388 | 0.98738 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.01741 | -0.00094 |
| 5 | backward_elimination | 2 | paired | -0.01324 | -0.00044 |
| 5 | best_party | 2 | paired | -0.01324 | -0.00044 |
| 5 | cost_aware | 2 | paired | -0.01324 | -0.00044 |
| 5 | diversity_selection | 2 | paired | -0.01324 | -0.00044 |
| 5 | dynamic_selection | 2 | paired | -0.01757 | -0.00031 |
| 5 | equal_weights | 2 | paired | -0.01757 | -0.00031 |
| 5 | exhaustive_selection | 2 | paired | -0.01324 | -0.00044 |
| 5 | forward_selection | 2 | paired | -0.01324 | -0.00044 |
| 5 | learned_weights | 2 | paired | -0.00092 | +0.00038 |
| 5 | stacking | 2 | paired | +0.01651 | +0.00119 |
| 5 | threshold | 2 | paired | -0.01757 | -0.00031 |
| 5 | top_k | 2 | paired | -0.01324 | -0.00044 |
| 6 | backward_elimination | 3 | paired | +0.01346 | +0.00075 |
| 6 | best_party | 3 | paired | +0.01346 | +0.00075 |
| 6 | cost_aware | 3 | paired | +0.01346 | +0.00075 |
| 6 | diversity_selection | 3 | paired | +0.01346 | +0.00075 |
| 6 | dynamic_selection | 3 | paired | -0.02139 | -0.00081 |
| 6 | equal_weights | 3 | paired | -0.01660 | -0.00056 |
| 6 | exhaustive_selection | 3 | paired | +0.01346 | +0.00075 |
| 6 | forward_selection | 3 | paired | +0.01346 | +0.00075 |
| 6 | learned_weights | 3 | paired | +0.00897 | +0.00069 |
| 6 | stacking | 3 | paired | +0.01604 | +0.00087 |
| 6 | threshold | 3 | paired | -0.01660 | -0.00056 |
| 6 | top_k | 3 | paired | +0.01346 | +0.00075 |
| 7 | – | 3 | paired | +0.01346 | +0.00075 |
| 8 | backward_elimination | 4 | paired | -0.01741 | -0.00094 |
| 8 | best_party | 4 | paired | -0.01741 | -0.00094 |
| 8 | cost_aware | 4 | paired | -0.01741 | -0.00094 |
| 8 | diversity_selection | 4 | paired | -0.01741 | -0.00094 |
| 8 | dynamic_selection | 4 | paired | -0.02071 | -0.00075 |
| 8 | equal_weights | 4 | paired | -0.02071 | -0.00075 |
| 8 | exhaustive_selection | 4 | paired | -0.01741 | -0.00094 |
| 8 | forward_selection | 4 | paired | -0.01741 | -0.00094 |
| 8 | learned_weights | 4 | paired | -0.01175 | -0.00050 |
| 8 | stacking | 4 | paired | +0.01020 | +0.00056 |
| 8 | threshold | 4 | paired | -0.02071 | -0.00075 |
| 8 | top_k | 4 | paired | -0.01741 | -0.00094 |
| 9 | – | 2 | paired | +0.00175 | +0.00038 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01425 | +0.00087 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01829 | -0.00054 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00573 | -0.00021 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01829 | -0.00054 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00573 | -0.00021 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00573 | -0.00021 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00573 | -0.00021 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01989 | -0.00062 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00073 | +0.00006 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00573 | -0.00021 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00573 | -0.00021 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00573 | -0.00021 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00123 | +0.00019 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3362 | 6.3923 | – | 4042752 | – |
| 2 | – | – | 0.9633 | 10.3742 | – | – | – |
| 3 | – | – | 1.0121 | 14.2239 | – | – | – |
| 4 | – | – | 1.1170 | 11.3093 | – | – | – |
| 5 | – | – | 4.0663 | – | backward_elimination 8.5394, best_party 6.9409, cost_aware 7.5476, diversity_selection 5.9752, dynamic_selection 13.2572, equal_weights 12.9441, exhaustive_selection 6.4133, forward_selection 7.1512, learned_weights 15.5998, stacking 15.6000, threshold 15.6501, top_k 7.7472 | 23945216 | – |
| 6 | – | – | 2.4426 | – | backward_elimination 8.2783, best_party 6.7540, cost_aware 6.6188, diversity_selection 8.3382, dynamic_selection 15.6190, equal_weights 14.4656, exhaustive_selection 6.4087, forward_selection 8.4885, learned_weights 14.6061, stacking 13.8203, threshold 15.4315, top_k 7.5502 | 23556096 | – |
| 7 | – | – | 0.2815 | 6.2436 | – | 4911104 | – |
| 8 | – | – | 2.3473 | – | backward_elimination 7.1284, best_party 7.3407, cost_aware 8.4360, diversity_selection 7.4185, dynamic_selection 12.4730, equal_weights 13.5407, exhaustive_selection 7.8299, forward_selection 6.1561, learned_weights 15.5022, stacking 13.4856, threshold 14.3733, top_k 6.1278 | 23605248 | – |
| 9 | – | – | 0.2273 | 8.0075 | – | 3477504 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
