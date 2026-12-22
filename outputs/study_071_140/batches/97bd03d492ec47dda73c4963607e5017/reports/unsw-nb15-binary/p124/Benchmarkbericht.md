# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 2 | unsw-nb15-binary | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87933 | 0.88780 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89212 | 0.90027 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87987 | 0.88839 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87987 | 0.88839 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89212 | 0.90027 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89449 | 0.90268 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89212 | 0.90027 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89212 | 0.90027 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89212 | 0.90027 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88487 | 0.89325 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89675 | 0.90516 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89212 | 0.90027 |
| 3 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89212 | 0.90027 |
| 4 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 5 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89349 | 0.90156 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87933 | 0.88780 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87933 | 0.88780 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89349 | 0.90156 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89507 | 0.90316 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89349 | 0.90156 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89349 | 0.90156 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89349 | 0.90156 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88279 | 0.89117 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89777 | 0.90594 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89349 | 0.90156 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89349 | 0.90156 |
| 7 | unsw-nb15-binary | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89738 | 0.90593 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89453 | 0.90252 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88159 | 0.88996 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88159 | 0.88996 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89453 | 0.90252 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89596 | 0.90399 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89453 | 0.90252 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89453 | 0.90252 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89453 | 0.90252 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88739 | 0.89555 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89759 | 0.90570 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89453 | 0.90252 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89453 | 0.90252 |
| 9 | unsw-nb15-binary | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89346 | 0.90257 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.01096 | -0.01069 |
| 3 | backward_elimination | 1 | paired | +0.00130 | +0.00131 |
| 3 | best_party | 1 | paired | -0.01094 | -0.01057 |
| 3 | cost_aware | 1 | paired | -0.01094 | -0.01057 |
| 3 | diversity_selection | 1 | paired | +0.00130 | +0.00131 |
| 3 | dynamic_selection | 1 | paired | +0.00367 | +0.00372 |
| 3 | equal_weights | 1 | paired | +0.00130 | +0.00131 |
| 3 | exhaustive_selection | 1 | paired | +0.00130 | +0.00131 |
| 3 | forward_selection | 1 | paired | +0.00130 | +0.00131 |
| 3 | learned_weights | 1 | paired | -0.00595 | -0.00571 |
| 3 | stacking | 1 | paired | +0.00593 | +0.00619 |
| 3 | threshold | 1 | paired | +0.00130 | +0.00131 |
| 3 | top_k | 1 | paired | +0.00130 | +0.00131 |
| 6 | backward_elimination | 4 | paired | +0.00321 | +0.00307 |
| 6 | best_party | 4 | paired | -0.01096 | -0.01069 |
| 6 | cost_aware | 4 | paired | -0.01096 | -0.01069 |
| 6 | diversity_selection | 4 | paired | +0.00321 | +0.00307 |
| 6 | dynamic_selection | 4 | paired | +0.00478 | +0.00467 |
| 6 | equal_weights | 4 | paired | +0.00321 | +0.00307 |
| 6 | exhaustive_selection | 4 | paired | +0.00321 | +0.00307 |
| 6 | forward_selection | 4 | paired | +0.00321 | +0.00307 |
| 6 | learned_weights | 4 | paired | -0.00749 | -0.00733 |
| 6 | stacking | 4 | paired | +0.00748 | +0.00744 |
| 6 | threshold | 4 | paired | +0.00321 | +0.00307 |
| 6 | top_k | 4 | paired | +0.00321 | +0.00307 |
| 7 | – | 5 | paired | +0.00743 | +0.00777 |
| 8 | backward_elimination | 5 | paired | +0.00458 | +0.00435 |
| 8 | best_party | 5 | paired | -0.00836 | -0.00820 |
| 8 | cost_aware | 5 | paired | -0.00836 | -0.00820 |
| 8 | diversity_selection | 5 | paired | +0.00458 | +0.00435 |
| 8 | dynamic_selection | 5 | paired | +0.00601 | +0.00583 |
| 8 | equal_weights | 5 | paired | +0.00458 | +0.00435 |
| 8 | exhaustive_selection | 5 | paired | +0.00458 | +0.00435 |
| 8 | forward_selection | 5 | paired | +0.00458 | +0.00435 |
| 8 | learned_weights | 5 | paired | -0.00255 | -0.00261 |
| 8 | stacking | 5 | paired | +0.00764 | +0.00754 |
| 8 | threshold | 5 | paired | +0.00458 | +0.00435 |
| 8 | top_k | 5 | paired | +0.00458 | +0.00435 |
| 9 | – | 1 | paired | +0.00264 | +0.00360 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00702 | +0.00706 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00303 | +0.00291 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00482 | +0.00474 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01009 | -0.00982 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00303 | +0.00291 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00303 | +0.00291 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01009 | -0.00982 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00303 | +0.00291 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00303 | +0.00291 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00029 | +0.00023 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00303 | +0.00291 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00303 | +0.00291 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00533 | -0.00522 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.3720 | 0.5525 | – | – | – |
| 2 | – | – | 0.0088 | 0.4709 | – | – | – |
| 3 | – | – | 2.2154 | – | backward_elimination 0.7526, best_party 0.4258, cost_aware 0.4325, diversity_selection 0.6878, dynamic_selection 0.6757, equal_weights 0.6721, exhaustive_selection 0.6650, forward_selection 0.6609, learned_weights 0.6664, stacking 0.6717, threshold 0.6725, top_k 0.6795 | – | – |
| 4 | – | – | 2.3622 | 0.5144 | – | – | – |
| 5 | – | – | 2.4239 | 0.5404 | – | – | – |
| 6 | – | – | 2.2939 | – | backward_elimination 0.6850, best_party 0.4222, cost_aware 0.4102, diversity_selection 0.6976, dynamic_selection 0.6730, equal_weights 0.6957, exhaustive_selection 0.6671, forward_selection 0.6907, learned_weights 0.7121, stacking 0.6792, threshold 0.6580, top_k 0.7026 | – | – |
| 7 | – | – | 0.0098 | 0.2691 | – | – | – |
| 8 | – | – | 2.2117 | – | backward_elimination 0.7028, best_party 0.4361, cost_aware 0.4329, diversity_selection 0.6919, dynamic_selection 0.7035, equal_weights 0.6494, exhaustive_selection 0.6755, forward_selection 0.6685, learned_weights 0.6565, stacking 0.6668, threshold 0.6464, top_k 0.6504 | – | – |
| 9 | – | – | 0.0092 | 0.2707 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
