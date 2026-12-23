# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49839 | 0.75556 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49839 | 0.75556 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49839 | 0.75556 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49839 | 0.75556 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39050 | 0.73250 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41760 | 0.75703 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49839 | 0.75556 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49839 | 0.75556 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49827 | 0.75935 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47184 | 0.77244 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49022 | 0.75986 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49839 | 0.75556 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47818 | 0.75643 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50113 | 0.75803 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50586 | 0.75665 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47818 | 0.75643 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.37316 | 0.72358 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.40350 | 0.74592 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47818 | 0.75643 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47818 | 0.75643 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50339 | 0.75908 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47404 | 0.77183 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50586 | 0.75665 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47818 | 0.75643 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52741 | 0.76344 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52741 | 0.76344 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52741 | 0.76344 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52741 | 0.76344 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.38061 | 0.71913 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39932 | 0.74603 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52741 | 0.76344 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52741 | 0.76344 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52354 | 0.76521 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.46749 | 0.76629 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52741 | 0.76344 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52741 | 0.76344 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.37096 | 0.71669 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39368 | 0.73793 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.46521 | 0.75606 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.01678 | -0.00651 |
| 1 | best_party | 7 | paired | -0.01678 | -0.00651 |
| 1 | cost_aware | 7 | paired | -0.01678 | -0.00651 |
| 1 | diversity_selection | 7 | paired | -0.01678 | -0.00651 |
| 1 | dynamic_selection | 7 | paired | -0.12467 | -0.02956 |
| 1 | equal_weights | 7 | paired | -0.09757 | -0.00503 |
| 1 | exhaustive_selection | 7 | paired | -0.01678 | -0.00651 |
| 1 | forward_selection | 7 | paired | -0.01678 | -0.00651 |
| 1 | learned_weights | 7 | paired | -0.01690 | -0.00271 |
| 1 | stacking | 7 | paired | -0.04333 | +0.01037 |
| 1 | threshold | 7 | paired | -0.02495 | -0.00221 |
| 1 | top_k | 7 | paired | -0.01678 | -0.00651 |
| 2 | backward_elimination | 6 | paired | -0.04317 | -0.00482 |
| 2 | best_party | 6 | paired | -0.02023 | -0.00323 |
| 2 | cost_aware | 6 | paired | -0.01550 | -0.00461 |
| 2 | diversity_selection | 6 | paired | -0.04317 | -0.00482 |
| 2 | dynamic_selection | 6 | paired | -0.14819 | -0.03768 |
| 2 | equal_weights | 6 | paired | -0.11785 | -0.01534 |
| 2 | exhaustive_selection | 6 | paired | -0.04317 | -0.00482 |
| 2 | forward_selection | 6 | paired | -0.04317 | -0.00482 |
| 2 | learned_weights | 6 | paired | -0.01796 | -0.00218 |
| 2 | stacking | 6 | paired | -0.04731 | +0.01057 |
| 2 | threshold | 6 | paired | -0.01550 | -0.00461 |
| 2 | top_k | 6 | paired | -0.04317 | -0.00482 |
| 4 | backward_elimination | 3 | paired | +0.00689 | +0.00254 |
| 4 | best_party | 3 | paired | +0.00689 | +0.00254 |
| 4 | cost_aware | 3 | paired | +0.00689 | +0.00254 |
| 4 | diversity_selection | 3 | paired | +0.00689 | +0.00254 |
| 4 | dynamic_selection | 3 | paired | -0.13991 | -0.04177 |
| 4 | equal_weights | 3 | paired | -0.12120 | -0.01487 |
| 4 | exhaustive_selection | 3 | paired | +0.00689 | +0.00254 |
| 4 | forward_selection | 3 | paired | +0.00689 | +0.00254 |
| 4 | learned_weights | 3 | paired | +0.00301 | +0.00431 |
| 4 | stacking | 3 | paired | -0.05303 | +0.00539 |
| 4 | threshold | 3 | paired | +0.00689 | +0.00254 |
| 4 | top_k | 3 | paired | +0.00689 | +0.00254 |
| 5 | – | 7 | paired | -0.14421 | -0.04537 |
| 8 | – | 6 | paired | -0.12767 | -0.02333 |
| 9 | – | 3 | paired | -0.05531 | -0.00484 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01769 | -0.00293 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01119 | -0.00143 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01769 | -0.00293 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00846 | -0.00286 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11221 | -0.01175 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04789 | +0.00878 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01769 | -0.00293 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01004 | -0.00240 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01769 | -0.00293 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01769 | -0.00293 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13759 | -0.03633 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01062 | -0.00020 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10907 | -0.02452 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 68.0811 | – | backward_elimination 5.7767, best_party 5.3507, cost_aware 4.0001, diversity_selection 4.2127, dynamic_selection 23.1372, equal_weights 24.4240, exhaustive_selection 5.1608, forward_selection 4.9189, learned_weights 22.8242, stacking 23.5424, threshold 10.1285, top_k 4.1285 | 23588864 | – |
| 2 | – | – | 58.9483 | – | backward_elimination 15.2179, best_party 4.3220, cost_aware 8.8612, diversity_selection 15.1985, dynamic_selection 20.1982, equal_weights 21.7260, exhaustive_selection 14.0825, forward_selection 13.9930, learned_weights 23.2763, stacking 22.8249, threshold 8.3750, top_k 13.9602 | 27783168 | – |
| 3 | – | – | 43.8433 | 5.6060 | – | – | – |
| 4 | – | – | 62.9122 | – | backward_elimination 3.9289, best_party 5.3626, cost_aware 4.5591, diversity_selection 4.5309, dynamic_selection 24.2275, equal_weights 22.1158, exhaustive_selection 4.4980, forward_selection 5.4767, learned_weights 23.0232, stacking 23.1357, threshold 4.2639, top_k 5.0545 | 25595904 | – |
| 5 | – | – | 0.2718 | 5.5999 | – | 6160384 | – |
| 6 | – | – | 42.1339 | 4.9062 | – | – | – |
| 7 | – | – | 40.9579 | 6.3506 | – | – | – |
| 8 | – | – | 0.2414 | 5.3095 | – | 5042176 | – |
| 9 | – | – | 0.1320 | 5.8106 | – | 5357568 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
