# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64055 | 0.73852 |
| 1 | forest-cover-type | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64055 | 0.73852 |
| 1 | forest-cover-type | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64055 | 0.73852 |
| 1 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64055 | 0.73852 |
| 1 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62607 | 0.75432 |
| 1 | forest-cover-type | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52982 | 0.72838 |
| 1 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64055 | 0.73852 |
| 1 | forest-cover-type | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64055 | 0.73852 |
| 1 | forest-cover-type | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64055 | 0.73852 |
| 1 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68954 | 0.76382 |
| 1 | forest-cover-type | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64055 | 0.73852 |
| 1 | forest-cover-type | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64055 | 0.73852 |
| 2 | forest-cover-type | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.73547 | 0.80094 |
| 3 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69031 | 0.78535 |
| 3 | forest-cover-type | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69031 | 0.78535 |
| 3 | forest-cover-type | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69031 | 0.78535 |
| 3 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69031 | 0.78535 |
| 3 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66366 | 0.78563 |
| 3 | forest-cover-type | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.56780 | 0.75557 |
| 3 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69031 | 0.78535 |
| 3 | forest-cover-type | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69031 | 0.78535 |
| 3 | forest-cover-type | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69031 | 0.78535 |
| 3 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.73723 | 0.79501 |
| 3 | forest-cover-type | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69031 | 0.78535 |
| 3 | forest-cover-type | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69031 | 0.78535 |
| 4 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 5 | forest-cover-type | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69031 | 0.78535 |
| 6 | forest-cover-type | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64055 | 0.73852 |
| 7 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 8 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 9 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.73547 | 0.80094 |
| 9 | forest-cover-type | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.73547 | 0.80094 |
| 9 | forest-cover-type | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.73547 | 0.80094 |
| 9 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.73547 | 0.80094 |
| 9 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68137 | 0.79171 |
| 9 | forest-cover-type | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54581 | 0.76470 |
| 9 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.73547 | 0.80094 |
| 9 | forest-cover-type | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.73547 | 0.80094 |
| 9 | forest-cover-type | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.73547 | 0.80094 |
| 9 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.76272 | 0.80449 |
| 9 | forest-cover-type | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.73547 | 0.80094 |
| 9 | forest-cover-type | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.73547 | 0.80094 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.11202 | -0.06990 |
| 1 | best_party | 7 | paired | -0.11202 | -0.06990 |
| 1 | cost_aware | 7 | paired | -0.11202 | -0.06990 |
| 1 | diversity_selection | 7 | paired | -0.11202 | -0.06990 |
| 1 | dynamic_selection | 7 | paired | -0.12650 | -0.05410 |
| 1 | equal_weights | 7 | paired | -0.22275 | -0.08004 |
| 1 | exhaustive_selection | 7 | paired | -0.11202 | -0.06990 |
| 1 | forward_selection | 7 | paired | -0.11202 | -0.06990 |
| 1 | learned_weights | 7 | paired | -0.11202 | -0.06990 |
| 1 | stacking | 7 | paired | -0.06303 | -0.04460 |
| 1 | threshold | 7 | paired | -0.11202 | -0.06990 |
| 1 | top_k | 7 | paired | -0.11202 | -0.06990 |
| 2 | – | 8 | paired | -0.01536 | -0.01014 |
| 3 | backward_elimination | 4 | paired | -0.05755 | -0.02738 |
| 3 | best_party | 4 | paired | -0.05755 | -0.02738 |
| 3 | cost_aware | 4 | paired | -0.05755 | -0.02738 |
| 3 | diversity_selection | 4 | paired | -0.05755 | -0.02738 |
| 3 | dynamic_selection | 4 | paired | -0.08420 | -0.02711 |
| 3 | equal_weights | 4 | paired | -0.18005 | -0.05717 |
| 3 | exhaustive_selection | 4 | paired | -0.05755 | -0.02738 |
| 3 | forward_selection | 4 | paired | -0.05755 | -0.02738 |
| 3 | learned_weights | 4 | paired | -0.05755 | -0.02738 |
| 3 | stacking | 4 | paired | -0.01063 | -0.01772 |
| 3 | threshold | 4 | paired | -0.05755 | -0.02738 |
| 3 | top_k | 4 | paired | -0.05755 | -0.02738 |
| 5 | – | 4 | paired | -0.05755 | -0.02738 |
| 6 | – | 7 | paired | -0.11202 | -0.06990 |
| 9 | backward_elimination | 8 | paired | -0.01536 | -0.01014 |
| 9 | best_party | 8 | paired | -0.01536 | -0.01014 |
| 9 | cost_aware | 8 | paired | -0.01536 | -0.01014 |
| 9 | diversity_selection | 8 | paired | -0.01536 | -0.01014 |
| 9 | dynamic_selection | 8 | paired | -0.06947 | -0.01937 |
| 9 | equal_weights | 8 | paired | -0.20503 | -0.04638 |
| 9 | exhaustive_selection | 8 | paired | -0.01536 | -0.01014 |
| 9 | forward_selection | 8 | paired | -0.01536 | -0.01014 |
| 9 | learned_weights | 8 | paired | -0.01536 | -0.01014 |
| 9 | stacking | 8 | paired | +0.01188 | -0.00659 |
| 9 | threshold | 8 | paired | -0.01536 | -0.01014 |
| 9 | top_k | 8 | paired | -0.01536 | -0.01014 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.09339 | -0.03353 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02059 | -0.02297 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.20261 | -0.06119 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 21.7233 | – | backward_elimination 0.5762, best_party 0.5709, cost_aware 0.5616, diversity_selection 0.5527, dynamic_selection 1.6344, equal_weights 1.6188, exhaustive_selection 0.5638, forward_selection 0.5552, learned_weights 1.6135, stacking 1.6275, threshold 0.5736, top_k 0.5530 | – | – |
| 2 | – | – | 0.0339 | 0.6588 | – | – | – |
| 3 | – | – | 20.3258 | – | backward_elimination 0.5588, best_party 0.5497, cost_aware 0.5520, diversity_selection 0.5501, dynamic_selection 1.5924, equal_weights 1.5722, exhaustive_selection 0.5521, forward_selection 0.5510, learned_weights 1.6168, stacking 1.7787, threshold 0.5898, top_k 0.6732 | – | – |
| 4 | – | – | 14.4870 | 0.6942 | – | – | – |
| 5 | – | – | 0.0479 | 0.6829 | – | – | – |
| 6 | – | – | 0.0469 | 0.7112 | – | – | – |
| 7 | – | – | 14.9004 | 0.7023 | – | – | – |
| 8 | – | – | 14.4969 | 0.6657 | – | – | – |
| 9 | – | – | 18.8460 | – | backward_elimination 0.6768, best_party 0.8128, cost_aware 0.7800, diversity_selection 0.7564, dynamic_selection 1.5594, equal_weights 1.7913, exhaustive_selection 0.6130, forward_selection 0.7030, learned_weights 1.5528, stacking 1.5138, threshold 0.5643, top_k 0.5699 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
