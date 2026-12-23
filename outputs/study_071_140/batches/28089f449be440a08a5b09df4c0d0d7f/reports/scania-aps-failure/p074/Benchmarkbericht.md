# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87881 | 0.99069 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87211 | 0.99025 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87211 | 0.99025 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87881 | 0.99069 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82852 | 0.98794 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84416 | 0.98881 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87881 | 0.99069 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87881 | 0.99069 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88018 | 0.99075 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90995 | 0.99256 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87881 | 0.99069 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87881 | 0.99069 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86739 | 0.98994 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86409 | 0.98969 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86409 | 0.98969 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86739 | 0.98994 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83318 | 0.98813 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85015 | 0.98906 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86739 | 0.98994 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86739 | 0.98994 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86402 | 0.98981 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.90870 | 0.99244 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85015 | 0.98906 |
| 4 | scania-aps-failure | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86739 | 0.98994 |
| 5 | scania-aps-failure | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87230 | 0.99019 |
| 6 | scania-aps-failure | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.75564 | 0.98438 |
| 7 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86926 | 0.98975 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86926 | 0.98975 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86926 | 0.98975 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86926 | 0.98975 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81707 | 0.98738 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85088 | 0.98919 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86926 | 0.98975 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86926 | 0.98975 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88018 | 0.99075 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.91298 | 0.99281 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88055 | 0.99075 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86926 | 0.98975 |
| 9 | scania-aps-failure | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86409 | 0.98969 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 7 | paired | -0.01060 | -0.00056 |
| 3 | best_party | 7 | paired | -0.01730 | -0.00100 |
| 3 | cost_aware | 7 | paired | -0.01730 | -0.00100 |
| 3 | diversity_selection | 7 | paired | -0.01060 | -0.00056 |
| 3 | dynamic_selection | 7 | paired | -0.06089 | -0.00331 |
| 3 | equal_weights | 7 | paired | -0.04525 | -0.00244 |
| 3 | exhaustive_selection | 7 | paired | -0.01060 | -0.00056 |
| 3 | forward_selection | 7 | paired | -0.01060 | -0.00056 |
| 3 | learned_weights | 7 | paired | -0.00923 | -0.00050 |
| 3 | stacking | 7 | paired | +0.02054 | +0.00131 |
| 3 | threshold | 7 | paired | -0.01060 | -0.00056 |
| 3 | top_k | 7 | paired | -0.01060 | -0.00056 |
| 4 | backward_elimination | 1 | paired | -0.01886 | -0.00106 |
| 4 | best_party | 1 | paired | -0.02216 | -0.00131 |
| 4 | cost_aware | 1 | paired | -0.02216 | -0.00131 |
| 4 | diversity_selection | 1 | paired | -0.01886 | -0.00106 |
| 4 | dynamic_selection | 1 | paired | -0.05307 | -0.00287 |
| 4 | equal_weights | 1 | paired | -0.03609 | -0.00194 |
| 4 | exhaustive_selection | 1 | paired | -0.01886 | -0.00106 |
| 4 | forward_selection | 1 | paired | -0.01886 | -0.00106 |
| 4 | learned_weights | 1 | paired | -0.02223 | -0.00119 |
| 4 | stacking | 1 | paired | +0.02246 | +0.00144 |
| 4 | threshold | 1 | paired | -0.03609 | -0.00194 |
| 4 | top_k | 1 | paired | -0.01886 | -0.00106 |
| 5 | – | 2 | paired | -0.01740 | -0.00113 |
| 6 | – | 7 | paired | -0.13376 | -0.00687 |
| 8 | backward_elimination | 2 | paired | -0.02044 | -0.00156 |
| 8 | best_party | 2 | paired | -0.02044 | -0.00156 |
| 8 | cost_aware | 2 | paired | -0.02044 | -0.00156 |
| 8 | diversity_selection | 2 | paired | -0.02044 | -0.00156 |
| 8 | dynamic_selection | 2 | paired | -0.07262 | -0.00394 |
| 8 | equal_weights | 2 | paired | -0.03881 | -0.00213 |
| 8 | exhaustive_selection | 2 | paired | -0.02044 | -0.00156 |
| 8 | forward_selection | 2 | paired | -0.02044 | -0.00156 |
| 8 | learned_weights | 2 | paired | -0.00952 | -0.00056 |
| 8 | stacking | 2 | paired | +0.02328 | +0.00150 |
| 8 | threshold | 2 | paired | -0.00914 | -0.00056 |
| 8 | top_k | 2 | paired | -0.02044 | -0.00156 |
| 9 | – | 1 | paired | -0.02216 | -0.00131 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05777 | -0.00310 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01663 | -0.00106 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01663 | -0.00106 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01861 | -0.00102 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06219 | -0.00337 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04005 | -0.00217 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01996 | -0.00129 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01366 | -0.00075 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01663 | -0.00106 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01663 | -0.00106 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01663 | -0.00106 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02209 | +0.00142 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01996 | -0.00129 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 19.7746 | 0.0766 | – | – | – |
| 2 | – | – | 19.7306 | 0.0776 | – | – | – |
| 3 | – | – | 30.6923 | – | backward_elimination 0.0973, best_party 0.0442, cost_aware 0.0441, diversity_selection 0.0998, dynamic_selection 0.1461, equal_weights 0.1434, exhaustive_selection 0.0960, forward_selection 0.0961, learned_weights 0.1423, stacking 0.1563, threshold 0.0958, top_k 0.0952 | – | – |
| 4 | – | – | 30.8871 | – | backward_elimination 0.0954, best_party 0.0450, cost_aware 0.0437, diversity_selection 0.0924, dynamic_selection 0.1421, equal_weights 0.1429, exhaustive_selection 0.0931, forward_selection 0.0916, learned_weights 0.1424, stacking 0.1423, threshold 0.1418, top_k 0.0922 | – | – |
| 5 | – | – | 0.0183 | 0.0541 | – | – | – |
| 6 | – | – | 0.0186 | 0.0575 | – | – | – |
| 7 | – | – | 19.9414 | 0.0794 | – | – | – |
| 8 | – | – | 30.6080 | – | backward_elimination 0.0518, best_party 0.0510, cost_aware 0.0513, diversity_selection 0.0511, dynamic_selection 0.1453, equal_weights 0.1438, exhaustive_selection 0.0518, forward_selection 0.0551, learned_weights 0.1435, stacking 0.1428, threshold 0.0939, top_k 0.0512 | – | – |
| 9 | – | – | 0.0184 | 0.0535 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
