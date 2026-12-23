# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39329 | 0.74303 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39329 | 0.74303 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39329 | 0.74303 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39329 | 0.74303 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.32140 | 0.69087 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35007 | 0.71654 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39329 | 0.74303 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39329 | 0.74303 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39329 | 0.74303 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42813 | 0.75759 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35007 | 0.71654 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39329 | 0.74303 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38584 | 0.74403 |
| 3 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38100 | 0.74532 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37582 | 0.74523 |
| 5 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.38038 | 0.74496 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38100 | 0.74532 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38100 | 0.74532 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38100 | 0.74532 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38100 | 0.74532 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.32596 | 0.69430 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35217 | 0.71854 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38100 | 0.74532 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38100 | 0.74532 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38100 | 0.74532 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.40713 | 0.76383 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35217 | 0.71854 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38100 | 0.74532 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39982 | 0.74628 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39982 | 0.74628 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39982 | 0.74628 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39982 | 0.74628 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39982 | 0.74628 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.31649 | 0.68992 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.34435 | 0.71317 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39982 | 0.74628 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39982 | 0.74628 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39982 | 0.74628 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.40682 | 0.75510 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39982 | 0.74628 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39982 | 0.74628 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39329 | 0.74303 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.01291 | -0.00193 |
| 1 | best_party | 5 | paired | +0.01291 | -0.00193 |
| 1 | cost_aware | 5 | paired | +0.01291 | -0.00193 |
| 1 | diversity_selection | 5 | paired | +0.01291 | -0.00193 |
| 1 | dynamic_selection | 5 | paired | -0.05898 | -0.05409 |
| 1 | equal_weights | 5 | paired | -0.03031 | -0.02842 |
| 1 | exhaustive_selection | 5 | paired | +0.01291 | -0.00193 |
| 1 | forward_selection | 5 | paired | +0.01291 | -0.00193 |
| 1 | learned_weights | 5 | paired | +0.01291 | -0.00193 |
| 1 | stacking | 5 | paired | +0.04775 | +0.01263 |
| 1 | threshold | 5 | paired | -0.03031 | -0.02842 |
| 1 | top_k | 5 | paired | +0.01291 | -0.00193 |
| 3 | – | 2 | paired | -0.00484 | +0.00129 |
| 6 | backward_elimination | 2 | paired | -0.00484 | +0.00129 |
| 6 | best_party | 2 | paired | -0.00484 | +0.00129 |
| 6 | cost_aware | 2 | paired | -0.00484 | +0.00129 |
| 6 | diversity_selection | 2 | paired | -0.00484 | +0.00129 |
| 6 | dynamic_selection | 2 | paired | -0.05989 | -0.04973 |
| 6 | equal_weights | 2 | paired | -0.03368 | -0.02549 |
| 6 | exhaustive_selection | 2 | paired | -0.00484 | +0.00129 |
| 6 | forward_selection | 2 | paired | -0.00484 | +0.00129 |
| 6 | learned_weights | 2 | paired | -0.00484 | +0.00129 |
| 6 | stacking | 2 | paired | +0.02129 | +0.01980 |
| 6 | threshold | 2 | paired | -0.03368 | -0.02549 |
| 6 | top_k | 2 | paired | -0.00484 | +0.00129 |
| 7 | – | 4 | paired | +0.02400 | +0.00105 |
| 8 | backward_elimination | 4 | paired | +0.02400 | +0.00105 |
| 8 | best_party | 4 | paired | +0.02400 | +0.00105 |
| 8 | cost_aware | 4 | paired | +0.02400 | +0.00105 |
| 8 | diversity_selection | 4 | paired | +0.02400 | +0.00105 |
| 8 | dynamic_selection | 4 | paired | -0.05933 | -0.05532 |
| 8 | equal_weights | 4 | paired | -0.03147 | -0.03206 |
| 8 | exhaustive_selection | 4 | paired | +0.02400 | +0.00105 |
| 8 | forward_selection | 4 | paired | +0.02400 | +0.00105 |
| 8 | learned_weights | 4 | paired | +0.02400 | +0.00105 |
| 8 | stacking | 4 | paired | +0.03101 | +0.00987 |
| 8 | threshold | 4 | paired | +0.02400 | +0.00105 |
| 8 | top_k | 4 | paired | +0.02400 | +0.00105 |
| 9 | – | 5 | paired | +0.01291 | -0.00193 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01069 | +0.00014 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01069 | +0.00014 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01069 | +0.00014 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01069 | +0.00014 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01069 | +0.00014 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01069 | +0.00014 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01333 | -0.01762 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01069 | +0.00014 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01069 | +0.00014 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.03335 | +0.01410 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03182 | -0.02866 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.05940 | -0.05305 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01069 | +0.00014 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 17.7009 | – | backward_elimination 3.2356, best_party 2.9690, cost_aware 3.9107, diversity_selection 3.4040, dynamic_selection 6.6373, equal_weights 6.3902, exhaustive_selection 3.5837, forward_selection 3.8855, learned_weights 6.0070, stacking 7.0996, threshold 5.7070, top_k 3.1119 | 24666112 | – |
| 2 | – | – | 11.1162 | 4.0792 | – | – | – |
| 3 | – | – | 0.1826 | 3.7632 | – | 3981312 | – |
| 4 | – | – | 11.6162 | 4.7482 | – | – | – |
| 5 | – | – | 11.1899 | 4.6438 | – | – | – |
| 6 | – | – | 20.6761 | – | backward_elimination 2.6736, best_party 3.0845, cost_aware 2.6864, diversity_selection 2.7278, dynamic_selection 4.8424, equal_weights 4.8083, exhaustive_selection 2.6653, forward_selection 2.6219, learned_weights 4.6940, stacking 5.0969, threshold 4.8370, top_k 2.5707 | 25473024 | – |
| 7 | – | – | 0.2576 | 3.7021 | – | 3665920 | – |
| 8 | – | – | 17.6709 | – | backward_elimination 2.5035, best_party 2.5447, cost_aware 2.3932, diversity_selection 2.4484, dynamic_selection 4.3720, equal_weights 4.3509, exhaustive_selection 2.3329, forward_selection 2.5518, learned_weights 3.9909, stacking 3.7652, threshold 1.9486, top_k 1.8650 | 24702976 | – |
| 9 | – | – | 0.1748 | 3.7425 | – | 3629056 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
