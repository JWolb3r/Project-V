# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.80361 | 0.81542 |
| 2 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 3 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84038 | 0.85148 |
| 4 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87661 | 0.88812 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84038 | 0.85148 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84038 | 0.85148 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87661 | 0.88812 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87922 | 0.89077 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87661 | 0.88812 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87661 | 0.88812 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87661 | 0.88812 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86643 | 0.87759 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87230 | 0.88331 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87661 | 0.88812 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87661 | 0.88812 |
| 6 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 7 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87526 | 0.88520 |
| 7 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87526 | 0.88520 |
| 7 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87526 | 0.88520 |
| 7 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88114 | 0.89190 |
| 7 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87580 | 0.88625 |
| 7 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.88114 | 0.89190 |
| 7 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87526 | 0.88520 |
| 7 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87526 | 0.88520 |
| 7 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87578 | 0.88575 |
| 7 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87528 | 0.88544 |
| 7 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87526 | 0.88520 |
| 7 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87526 | 0.88520 |
| 8 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.82585 | 0.84405 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85203 | 0.86241 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86197 | 0.87500 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86197 | 0.87500 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85203 | 0.86241 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85869 | 0.86984 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85203 | 0.86241 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85203 | 0.86241 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85203 | 0.86241 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85651 | 0.86810 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85536 | 0.86599 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85203 | 0.86241 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85203 | 0.86241 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.06257 | -0.05997 |
| 3 | – | 6 | paired | -0.02546 | -0.02366 |
| 5 | backward_elimination | 6 | paired | +0.01077 | +0.01297 |
| 5 | best_party | 6 | paired | -0.02546 | -0.02366 |
| 5 | cost_aware | 6 | paired | -0.02546 | -0.02366 |
| 5 | diversity_selection | 6 | paired | +0.01077 | +0.01297 |
| 5 | dynamic_selection | 6 | paired | +0.01338 | +0.01563 |
| 5 | equal_weights | 6 | paired | +0.01077 | +0.01297 |
| 5 | exhaustive_selection | 6 | paired | +0.01077 | +0.01297 |
| 5 | forward_selection | 6 | paired | +0.01077 | +0.01297 |
| 5 | learned_weights | 6 | paired | +0.00059 | +0.00245 |
| 5 | stacking | 6 | paired | +0.00646 | +0.00817 |
| 5 | threshold | 6 | paired | +0.01077 | +0.01297 |
| 5 | top_k | 6 | paired | +0.01077 | +0.01297 |
| 7 | backward_elimination | 4 | paired | +0.00925 | +0.01001 |
| 7 | best_party | 4 | paired | +0.00925 | +0.01001 |
| 7 | cost_aware | 4 | paired | +0.00925 | +0.01001 |
| 7 | diversity_selection | 4 | paired | +0.01513 | +0.01671 |
| 7 | dynamic_selection | 4 | paired | +0.00979 | +0.01106 |
| 7 | equal_weights | 4 | paired | +0.01513 | +0.01671 |
| 7 | exhaustive_selection | 4 | paired | +0.00925 | +0.01001 |
| 7 | forward_selection | 4 | paired | +0.00925 | +0.01001 |
| 7 | learned_weights | 4 | paired | +0.00977 | +0.01056 |
| 7 | stacking | 4 | paired | +0.00927 | +0.01025 |
| 7 | threshold | 4 | paired | +0.00925 | +0.01001 |
| 7 | top_k | 4 | paired | +0.00925 | +0.01001 |
| 8 | – | 4 | paired | -0.04016 | -0.03115 |
| 9 | backward_elimination | 2 | paired | -0.01415 | -0.01298 |
| 9 | best_party | 2 | paired | -0.00421 | -0.00039 |
| 9 | cost_aware | 2 | paired | -0.00421 | -0.00039 |
| 9 | diversity_selection | 2 | paired | -0.01415 | -0.01298 |
| 9 | dynamic_selection | 2 | paired | -0.00748 | -0.00555 |
| 9 | equal_weights | 2 | paired | -0.01415 | -0.01298 |
| 9 | exhaustive_selection | 2 | paired | -0.01415 | -0.01298 |
| 9 | forward_selection | 2 | paired | -0.01415 | -0.01298 |
| 9 | learned_weights | 2 | paired | -0.00967 | -0.00729 |
| 9 | stacking | 2 | paired | -0.01082 | -0.00940 |
| 9 | threshold | 2 | paired | -0.01415 | -0.01298 |
| 9 | top_k | 2 | paired | -0.01415 | -0.01298 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00523 | +0.00704 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00196 | +0.00333 |
| linear_svm | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00681 | -0.00468 |
| linear_svm | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00023 | +0.00190 |
| linear_svm | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00196 | +0.00333 |
| linear_svm | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00196 | +0.00333 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00392 | +0.00557 |
| linear_svm | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00681 | -0.00468 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00196 | +0.00333 |
| linear_svm | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00196 | +0.00333 |
| linear_svm | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04273 | -0.03826 |
| linear_svm | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00164 | +0.00300 |
| linear_svm | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00392 | +0.00557 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0083 | 0.3408 | – | – | – |
| 2 | – | – | 6.9099 | 0.4437 | – | – | – |
| 3 | – | – | 0.0075 | 0.2982 | – | – | – |
| 4 | – | – | 4.0912 | 0.3398 | – | – | – |
| 5 | – | – | 2.9615 | – | backward_elimination 0.4186, best_party 0.2728, cost_aware 0.2808, diversity_selection 0.4040, dynamic_selection 0.4100, equal_weights 0.3657, exhaustive_selection 0.3766, forward_selection 0.3996, learned_weights 0.4052, stacking 0.4472, threshold 0.4389, top_k 0.4099 | – | – |
| 6 | – | – | 8.7577 | 0.3468 | – | – | – |
| 7 | – | – | 2.0783 | – | backward_elimination 0.3632, best_party 0.3190, cost_aware 0.2828, diversity_selection 0.3599, dynamic_selection 0.3510, equal_weights 0.4870, exhaustive_selection 0.3510, forward_selection 0.2993, learned_weights 0.4470, stacking 0.4655, threshold 0.2536, top_k 0.2728 | – | – |
| 8 | – | – | 0.0094 | 0.1387 | – | – | – |
| 9 | – | – | 2.1167 | – | backward_elimination 0.4495, best_party 0.1574, cost_aware 0.1305, diversity_selection 0.3830, dynamic_selection 0.3835, equal_weights 0.4105, exhaustive_selection 0.4467, forward_selection 0.4058, learned_weights 0.4370, stacking 0.3882, threshold 0.3976, top_k 0.3886 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
