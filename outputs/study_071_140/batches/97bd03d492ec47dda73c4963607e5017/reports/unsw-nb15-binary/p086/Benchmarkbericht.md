# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88868 | 0.89948 |
| 2 | unsw-nb15-binary | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87417 | 0.88531 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88905 | 0.89731 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88844 | 0.89752 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88905 | 0.89731 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88905 | 0.89731 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89569 | 0.90472 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88967 | 0.89863 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88905 | 0.89731 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88905 | 0.89731 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88016 | 0.88851 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89818 | 0.90654 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88967 | 0.89863 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88905 | 0.89731 |
| 4 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89219 | 0.90034 |
| 5 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89308 | 0.90127 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88983 | 0.89800 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87314 | 0.88242 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88983 | 0.89800 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89068 | 0.89907 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89811 | 0.90726 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89296 | 0.90213 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88983 | 0.89800 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88983 | 0.89800 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88133 | 0.89008 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89947 | 0.90783 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89296 | 0.90213 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88983 | 0.89800 |
| 7 | unsw-nb15-binary | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86708 | 0.87577 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89027 | 0.89852 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88416 | 0.89316 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89027 | 0.89852 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89027 | 0.89852 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89460 | 0.90349 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88966 | 0.89841 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89027 | 0.89852 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89027 | 0.89852 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88217 | 0.89081 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89919 | 0.90759 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88966 | 0.89841 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89027 | 0.89852 |
| 9 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89296 | 0.90115 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.00440 | -0.00179 |
| 2 | – | 9 | paired | -0.01879 | -0.01584 |
| 3 | backward_elimination | 4 | paired | -0.00315 | -0.00302 |
| 3 | best_party | 4 | paired | -0.00375 | -0.00282 |
| 3 | cost_aware | 4 | paired | -0.00315 | -0.00302 |
| 3 | diversity_selection | 4 | paired | -0.00315 | -0.00302 |
| 3 | dynamic_selection | 4 | paired | +0.00350 | +0.00438 |
| 3 | equal_weights | 4 | paired | -0.00252 | -0.00171 |
| 3 | exhaustive_selection | 4 | paired | -0.00315 | -0.00302 |
| 3 | forward_selection | 4 | paired | -0.00315 | -0.00302 |
| 3 | learned_weights | 4 | paired | -0.01203 | -0.01182 |
| 3 | stacking | 4 | paired | +0.00598 | +0.00621 |
| 3 | threshold | 4 | paired | -0.00252 | -0.00171 |
| 3 | top_k | 4 | paired | -0.00315 | -0.00302 |
| 6 | backward_elimination | 5 | paired | -0.00324 | -0.00326 |
| 6 | best_party | 5 | paired | -0.01994 | -0.01884 |
| 6 | cost_aware | 5 | paired | -0.00324 | -0.00326 |
| 6 | diversity_selection | 5 | paired | -0.00240 | -0.00220 |
| 6 | dynamic_selection | 5 | paired | +0.00503 | +0.00599 |
| 6 | equal_weights | 5 | paired | -0.00012 | +0.00086 |
| 6 | exhaustive_selection | 5 | paired | -0.00324 | -0.00326 |
| 6 | forward_selection | 5 | paired | -0.00324 | -0.00326 |
| 6 | learned_weights | 5 | paired | -0.01174 | -0.01118 |
| 6 | stacking | 5 | paired | +0.00639 | +0.00656 |
| 6 | threshold | 5 | paired | -0.00012 | +0.00086 |
| 6 | top_k | 5 | paired | -0.00324 | -0.00326 |
| 7 | – | 4 | paired | -0.02511 | -0.02456 |
| 8 | backward_elimination | 9 | paired | -0.00268 | -0.00263 |
| 8 | best_party | 9 | paired | -0.00880 | -0.00799 |
| 8 | cost_aware | 9 | paired | -0.00268 | -0.00263 |
| 8 | diversity_selection | 9 | paired | -0.00268 | -0.00263 |
| 8 | dynamic_selection | 9 | paired | +0.00164 | +0.00234 |
| 8 | equal_weights | 9 | paired | -0.00329 | -0.00274 |
| 8 | exhaustive_selection | 9 | paired | -0.00268 | -0.00263 |
| 8 | forward_selection | 9 | paired | -0.00268 | -0.00263 |
| 8 | learned_weights | 9 | paired | -0.01079 | -0.01034 |
| 8 | stacking | 9 | paired | +0.00623 | +0.00643 |
| 8 | threshold | 9 | paired | -0.00329 | -0.00274 |
| 8 | top_k | 9 | paired | -0.00268 | -0.00263 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00303 | -0.00297 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00303 | -0.00297 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00274 | -0.00262 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01152 | -0.01112 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01083 | -0.00988 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00198 | -0.00120 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00620 | +0.00640 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01610 | -0.01406 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00303 | -0.00297 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00339 | +0.00424 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00198 | -0.00120 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00303 | -0.00297 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00303 | -0.00297 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0244 | 0.7501 | – | – | – |
| 2 | – | – | 0.0278 | 0.8669 | – | – | – |
| 3 | – | – | 12.7269 | – | backward_elimination 1.4103, best_party 0.5862, cost_aware 4.3335, diversity_selection 1.1335, dynamic_selection 2.7044, equal_weights 2.7531, exhaustive_selection 1.1888, forward_selection 1.2496, learned_weights 2.8502, stacking 2.9690, threshold 2.9088, top_k 1.1947 | – | – |
| 4 | – | – | 3.9239 | 1.0259 | – | – | – |
| 5 | – | – | 3.8514 | 0.9417 | – | – | – |
| 6 | – | – | 13.2980 | – | backward_elimination 1.1438, best_party 0.5831, cost_aware 1.1347, diversity_selection 1.7924, dynamic_selection 3.0891, equal_weights 3.0712, exhaustive_selection 1.1915, forward_selection 1.1698, learned_weights 3.1338, stacking 3.1817, threshold 3.1855, top_k 1.3230 | – | – |
| 7 | – | – | 0.0309 | 0.6806 | – | – | – |
| 8 | – | – | 12.3273 | – | backward_elimination 1.1726, best_party 0.5436, cost_aware 1.1086, diversity_selection 1.1269, dynamic_selection 2.7990, equal_weights 2.9252, exhaustive_selection 1.1471, forward_selection 1.1750, learned_weights 2.9551, stacking 2.9811, threshold 2.9381, top_k 1.1819 | – | – |
| 9 | – | – | 3.9186 | 0.8836 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
