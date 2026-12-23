# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.36017 | 0.59188 |
| 2 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 3 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50432 | 0.70319 |
| 3 | forest-cover-type | xgboost | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50432 | 0.70319 |
| 3 | forest-cover-type | xgboost | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50432 | 0.70319 |
| 3 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50432 | 0.70319 |
| 3 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.45092 | 0.71866 |
| 3 | forest-cover-type | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33550 | 0.67097 |
| 3 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50432 | 0.70319 |
| 3 | forest-cover-type | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50432 | 0.70319 |
| 3 | forest-cover-type | xgboost | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50432 | 0.70319 |
| 3 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62357 | 0.74513 |
| 3 | forest-cover-type | xgboost | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50432 | 0.70319 |
| 3 | forest-cover-type | xgboost | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50432 | 0.70319 |
| 4 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49026 | 0.71751 |
| 4 | forest-cover-type | xgboost | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46437 | 0.69745 |
| 4 | forest-cover-type | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49026 | 0.71751 |
| 4 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49026 | 0.71751 |
| 4 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48683 | 0.73028 |
| 4 | forest-cover-type | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35622 | 0.69011 |
| 4 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49026 | 0.71751 |
| 4 | forest-cover-type | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49026 | 0.71751 |
| 4 | forest-cover-type | xgboost | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46805 | 0.70032 |
| 4 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66376 | 0.75769 |
| 4 | forest-cover-type | xgboost | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46437 | 0.69745 |
| 4 | forest-cover-type | xgboost | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49409 | 0.71488 |
| 5 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49714 | 0.68168 |
| 5 | forest-cover-type | xgboost | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49714 | 0.68168 |
| 5 | forest-cover-type | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49714 | 0.68168 |
| 5 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49714 | 0.68168 |
| 5 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42377 | 0.71125 |
| 5 | forest-cover-type | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30185 | 0.67568 |
| 5 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49714 | 0.68168 |
| 5 | forest-cover-type | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49714 | 0.68168 |
| 5 | forest-cover-type | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49844 | 0.68374 |
| 5 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.64583 | 0.74595 |
| 5 | forest-cover-type | xgboost | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49714 | 0.68168 |
| 5 | forest-cover-type | xgboost | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49714 | 0.68168 |
| 6 | forest-cover-type | xgboost | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.24288 | 0.54753 |
| 7 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 8 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 9 | forest-cover-type | xgboost | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30536 | 0.56721 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.39239 | -0.21654 |
| 3 | backward_elimination | 2 | paired | -0.24354 | -0.10954 |
| 3 | best_party | 2 | paired | -0.24354 | -0.10954 |
| 3 | cost_aware | 2 | paired | -0.24354 | -0.10954 |
| 3 | diversity_selection | 2 | paired | -0.24354 | -0.10954 |
| 3 | dynamic_selection | 2 | paired | -0.29693 | -0.09407 |
| 3 | equal_weights | 2 | paired | -0.41236 | -0.14176 |
| 3 | exhaustive_selection | 2 | paired | -0.24354 | -0.10954 |
| 3 | forward_selection | 2 | paired | -0.24354 | -0.10954 |
| 3 | learned_weights | 2 | paired | -0.24354 | -0.10954 |
| 3 | stacking | 2 | paired | -0.12429 | -0.06761 |
| 3 | threshold | 2 | paired | -0.24354 | -0.10954 |
| 3 | top_k | 2 | paired | -0.24354 | -0.10954 |
| 4 | backward_elimination | 8 | paired | -0.26058 | -0.09357 |
| 4 | best_party | 8 | paired | -0.28647 | -0.11363 |
| 4 | cost_aware | 8 | paired | -0.26058 | -0.09357 |
| 4 | diversity_selection | 8 | paired | -0.26058 | -0.09357 |
| 4 | dynamic_selection | 8 | paired | -0.26401 | -0.08080 |
| 4 | equal_weights | 8 | paired | -0.39462 | -0.12097 |
| 4 | exhaustive_selection | 8 | paired | -0.26058 | -0.09357 |
| 4 | forward_selection | 8 | paired | -0.26058 | -0.09357 |
| 4 | learned_weights | 8 | paired | -0.28279 | -0.11076 |
| 4 | stacking | 8 | paired | -0.08707 | -0.05339 |
| 4 | threshold | 8 | paired | -0.28647 | -0.11363 |
| 4 | top_k | 8 | paired | -0.25674 | -0.09620 |
| 5 | backward_elimination | 7 | paired | -0.25543 | -0.12674 |
| 5 | best_party | 7 | paired | -0.25543 | -0.12674 |
| 5 | cost_aware | 7 | paired | -0.25543 | -0.12674 |
| 5 | diversity_selection | 7 | paired | -0.25543 | -0.12674 |
| 5 | dynamic_selection | 7 | paired | -0.32880 | -0.09717 |
| 5 | equal_weights | 7 | paired | -0.45072 | -0.13274 |
| 5 | exhaustive_selection | 7 | paired | -0.25543 | -0.12674 |
| 5 | forward_selection | 7 | paired | -0.25543 | -0.12674 |
| 5 | learned_weights | 7 | paired | -0.25413 | -0.12468 |
| 5 | stacking | 7 | paired | -0.10674 | -0.06247 |
| 5 | threshold | 7 | paired | -0.25543 | -0.12674 |
| 5 | top_k | 7 | paired | -0.25543 | -0.12674 |
| 6 | – | 8 | paired | -0.50795 | -0.26355 |
| 9 | – | 2 | paired | -0.44250 | -0.24553 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.25318 | -0.10995 |
| xgboost | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.41923 | -0.13182 |
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.25318 | -0.10995 |
| xgboost | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26181 | -0.11664 |
| xgboost | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26181 | -0.11664 |
| xgboost | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26015 | -0.11499 |
| xgboost | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.44761 | -0.24187 |
| xgboost | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.25190 | -0.11083 |
| xgboost | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10603 | -0.06115 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.29658 | -0.09068 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.25318 | -0.10995 |
| xgboost | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.25318 | -0.10995 |
| xgboost | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.25318 | -0.10995 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2371 | 1.9450 | – | 16146432 | – |
| 2 | – | – | 39.4922 | 1.8909 | – | – | – |
| 3 | – | – | 99.7423 | – | backward_elimination 1.6012, best_party 1.5629, cost_aware 1.4311, diversity_selection 1.5076, dynamic_selection 7.1495, equal_weights 7.1666, exhaustive_selection 1.4219, forward_selection 1.7106, learned_weights 7.3734, stacking 6.8927, threshold 1.5941, top_k 1.9816 | 19275776 | – |
| 4 | – | – | 117.0600 | – | backward_elimination 2.7315, best_party 1.3901, cost_aware 2.8290, diversity_selection 2.8775, dynamic_selection 6.3667, equal_weights 6.3770, exhaustive_selection 2.8700, forward_selection 2.5760, learned_weights 6.2936, stacking 6.6148, threshold 1.5189, top_k 4.1167 | 19222528 | – |
| 5 | – | – | 94.6337 | – | backward_elimination 1.3501, best_party 1.5426, cost_aware 1.3587, diversity_selection 1.3013, dynamic_selection 5.9864, equal_weights 6.3501, exhaustive_selection 1.2853, forward_selection 1.2644, learned_weights 7.3469, stacking 6.2585, threshold 1.4259, top_k 1.2820 | 18726912 | – |
| 6 | – | – | 0.1582 | 1.7650 | – | 15437824 | – |
| 7 | – | – | 39.9016 | 1.7192 | – | – | – |
| 8 | – | – | 40.5763 | 2.0725 | – | – | – |
| 9 | – | – | 0.1839 | 1.7235 | – | 18284544 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
