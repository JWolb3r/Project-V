# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49888 | 0.75529 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51973 | 0.76664 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51621 | 0.75868 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51621 | 0.75868 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51621 | 0.75868 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51621 | 0.75868 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.46838 | 0.75094 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49097 | 0.75714 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51621 | 0.75868 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51621 | 0.75868 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51621 | 0.75868 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.46493 | 0.76549 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51621 | 0.75868 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51621 | 0.75868 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49888 | 0.75529 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49888 | 0.75529 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49888 | 0.75529 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49888 | 0.75529 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.41507 | 0.74961 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.45419 | 0.75579 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49888 | 0.75529 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49888 | 0.75529 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49883 | 0.75544 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.46594 | 0.76569 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49888 | 0.75529 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49888 | 0.75529 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50518 | 0.76554 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51973 | 0.76664 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51973 | 0.76664 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50518 | 0.76554 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48771 | 0.75995 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50518 | 0.76554 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50518 | 0.76554 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50518 | 0.76554 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52256 | 0.76716 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48889 | 0.77155 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50518 | 0.76554 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50518 | 0.76554 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 9 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51621 | 0.75868 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.02164 | -0.00561 |
| 2 | – | 8 | paired | +0.00456 | +0.00457 |
| 3 | backward_elimination | 6 | paired | -0.00514 | -0.00258 |
| 3 | best_party | 6 | paired | -0.00514 | -0.00258 |
| 3 | cost_aware | 6 | paired | -0.00514 | -0.00258 |
| 3 | diversity_selection | 6 | paired | -0.00514 | -0.00258 |
| 3 | dynamic_selection | 6 | paired | -0.05298 | -0.01032 |
| 3 | equal_weights | 6 | paired | -0.03038 | -0.00412 |
| 3 | exhaustive_selection | 6 | paired | -0.00514 | -0.00258 |
| 3 | forward_selection | 6 | paired | -0.00514 | -0.00258 |
| 3 | learned_weights | 6 | paired | -0.00514 | -0.00258 |
| 3 | stacking | 6 | paired | -0.05642 | +0.00423 |
| 3 | threshold | 6 | paired | -0.00514 | -0.00258 |
| 3 | top_k | 6 | paired | -0.00514 | -0.00258 |
| 5 | backward_elimination | 4 | paired | -0.02164 | -0.00561 |
| 5 | best_party | 4 | paired | -0.02164 | -0.00561 |
| 5 | cost_aware | 4 | paired | -0.02164 | -0.00561 |
| 5 | diversity_selection | 4 | paired | -0.02164 | -0.00561 |
| 5 | dynamic_selection | 4 | paired | -0.10546 | -0.01129 |
| 5 | equal_weights | 4 | paired | -0.06633 | -0.00511 |
| 5 | exhaustive_selection | 4 | paired | -0.02164 | -0.00561 |
| 5 | forward_selection | 4 | paired | -0.02164 | -0.00561 |
| 5 | learned_weights | 4 | paired | -0.02169 | -0.00546 |
| 5 | stacking | 4 | paired | -0.05458 | +0.00479 |
| 5 | threshold | 4 | paired | -0.02164 | -0.00561 |
| 5 | top_k | 4 | paired | -0.02164 | -0.00561 |
| 7 | backward_elimination | 8 | paired | -0.00999 | +0.00347 |
| 7 | best_party | 8 | paired | +0.00456 | +0.00457 |
| 7 | cost_aware | 8 | paired | +0.00456 | +0.00457 |
| 7 | diversity_selection | 8 | paired | -0.00999 | +0.00347 |
| 7 | dynamic_selection | 8 | paired | -0.02746 | -0.00211 |
| 7 | equal_weights | 8 | paired | -0.00999 | +0.00347 |
| 7 | exhaustive_selection | 8 | paired | -0.00999 | +0.00347 |
| 7 | forward_selection | 8 | paired | -0.00999 | +0.00347 |
| 7 | learned_weights | 8 | paired | +0.00739 | +0.00510 |
| 7 | stacking | 8 | paired | -0.02628 | +0.00949 |
| 7 | threshold | 8 | paired | -0.00999 | +0.00347 |
| 7 | top_k | 8 | paired | -0.00999 | +0.00347 |
| 9 | – | 6 | paired | -0.00514 | -0.00258 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01226 | -0.00157 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01226 | -0.00157 |
| xgboost | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04576 | +0.00617 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01226 | -0.00157 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00741 | -0.00120 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06197 | -0.00791 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01226 | -0.00157 |
| xgboost | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03557 | -0.00192 |
| xgboost | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00648 | -0.00098 |
| xgboost | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01226 | -0.00157 |
| xgboost | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00741 | -0.00120 |
| xgboost | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00741 | -0.00120 |
| xgboost | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01226 | -0.00157 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0228 | 1.6974 | – | – | – |
| 2 | – | – | 0.0224 | 1.9083 | – | – | – |
| 3 | – | – | 19.8762 | – | backward_elimination 1.8862, best_party 1.7839, cost_aware 1.7347, diversity_selection 1.7507, dynamic_selection 3.3732, equal_weights 3.3583, exhaustive_selection 1.7539, forward_selection 1.7891, learned_weights 3.3970, stacking 3.4903, threshold 1.8139, top_k 1.7431 | – | – |
| 4 | – | – | 18.1381 | 1.9047 | – | – | – |
| 5 | – | – | 19.5926 | – | backward_elimination 1.5282, best_party 1.5136, cost_aware 1.5508, diversity_selection 1.6099, dynamic_selection 3.4690, equal_weights 3.4180, exhaustive_selection 1.6011, forward_selection 1.5907, learned_weights 3.3973, stacking 3.3786, threshold 1.5789, top_k 1.6358 | – | – |
| 6 | – | – | 18.6373 | 1.9428 | – | – | – |
| 7 | – | – | 19.3656 | – | backward_elimination 3.4173, best_party 1.8204, cost_aware 1.7937, diversity_selection 3.3260, dynamic_selection 3.4973, equal_weights 3.4910, exhaustive_selection 3.3840, forward_selection 3.4749, learned_weights 3.3847, stacking 3.3491, threshold 3.5381, top_k 3.5165 | – | – |
| 8 | – | – | 18.5796 | 1.9390 | – | – | – |
| 9 | – | – | 0.0218 | 2.0560 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
