# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49853 | 0.75272 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49853 | 0.75272 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49853 | 0.75272 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49853 | 0.75272 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.38492 | 0.69688 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33493 | 0.71977 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49853 | 0.75272 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49853 | 0.75272 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49853 | 0.75272 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.44917 | 0.76164 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49853 | 0.75272 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49853 | 0.75272 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.05891 | 0.32818 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.41008 | 0.74739 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.41008 | 0.74739 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.41008 | 0.74739 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40910 | 0.75612 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31553 | 0.68711 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31197 | 0.69178 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.41008 | 0.74739 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.41008 | 0.74739 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40999 | 0.74798 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.43051 | 0.75986 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.41008 | 0.74739 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.41008 | 0.74739 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51605 | 0.75731 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51605 | 0.75731 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51605 | 0.75731 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51605 | 0.75731 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40314 | 0.70560 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34743 | 0.71825 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51605 | 0.75731 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51605 | 0.75731 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51605 | 0.75731 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46423 | 0.76953 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51605 | 0.75731 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51605 | 0.75731 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.05936 | 0.32932 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42600 | 0.74278 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.02199 | -0.00818 |
| 1 | best_party | 3 | paired | -0.02199 | -0.00818 |
| 1 | cost_aware | 3 | paired | -0.02199 | -0.00818 |
| 1 | diversity_selection | 3 | paired | -0.02199 | -0.00818 |
| 1 | dynamic_selection | 3 | paired | -0.13560 | -0.06402 |
| 1 | equal_weights | 3 | paired | -0.18559 | -0.04113 |
| 1 | exhaustive_selection | 3 | paired | -0.02199 | -0.00818 |
| 1 | forward_selection | 3 | paired | -0.02199 | -0.00818 |
| 1 | learned_weights | 3 | paired | -0.02199 | -0.00818 |
| 1 | stacking | 3 | paired | -0.07136 | +0.00074 |
| 1 | threshold | 3 | paired | -0.02199 | -0.00818 |
| 1 | top_k | 3 | paired | -0.02199 | -0.00818 |
| 2 | – | 3 | paired | -0.46161 | -0.43272 |
| 4 | backward_elimination | 7 | paired | -0.10509 | -0.01467 |
| 4 | best_party | 7 | paired | -0.10509 | -0.01467 |
| 4 | cost_aware | 7 | paired | -0.10509 | -0.01467 |
| 4 | diversity_selection | 7 | paired | -0.10607 | -0.00594 |
| 4 | dynamic_selection | 7 | paired | -0.19964 | -0.07495 |
| 4 | equal_weights | 7 | paired | -0.20321 | -0.07029 |
| 4 | exhaustive_selection | 7 | paired | -0.10509 | -0.01467 |
| 4 | forward_selection | 7 | paired | -0.10509 | -0.01467 |
| 4 | learned_weights | 7 | paired | -0.10518 | -0.01409 |
| 4 | stacking | 7 | paired | -0.08466 | -0.00221 |
| 4 | threshold | 7 | paired | -0.10509 | -0.01467 |
| 4 | top_k | 7 | paired | -0.10509 | -0.01467 |
| 5 | backward_elimination | 6 | paired | -0.00531 | -0.00395 |
| 5 | best_party | 6 | paired | -0.00531 | -0.00395 |
| 5 | cost_aware | 6 | paired | -0.00531 | -0.00395 |
| 5 | diversity_selection | 6 | paired | -0.00531 | -0.00395 |
| 5 | dynamic_selection | 6 | paired | -0.11821 | -0.05566 |
| 5 | equal_weights | 6 | paired | -0.17392 | -0.04301 |
| 5 | exhaustive_selection | 6 | paired | -0.00531 | -0.00395 |
| 5 | forward_selection | 6 | paired | -0.00531 | -0.00395 |
| 5 | learned_weights | 6 | paired | -0.00531 | -0.00395 |
| 5 | stacking | 6 | paired | -0.05712 | +0.00827 |
| 5 | threshold | 6 | paired | -0.00531 | -0.00395 |
| 5 | top_k | 6 | paired | -0.00531 | -0.00395 |
| 8 | – | 6 | paired | -0.46199 | -0.43194 |
| 9 | – | 7 | paired | -0.08917 | -0.01929 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04413 | -0.00893 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04416 | -0.00874 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04413 | -0.00893 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04413 | -0.00893 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.33759 | -0.29465 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15115 | -0.06488 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04413 | -0.00893 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04445 | -0.00602 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04413 | -0.00893 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04413 | -0.00893 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04413 | -0.00893 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18757 | -0.05147 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07105 | +0.00227 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 53.0509 | – | backward_elimination 4.6227, best_party 4.1873, cost_aware 3.5118, diversity_selection 3.8171, dynamic_selection 16.6283, equal_weights 15.5430, exhaustive_selection 3.7153, forward_selection 3.4765, learned_weights 14.7863, stacking 15.5457, threshold 3.6941, top_k 2.9899 | 25337856 | – |
| 2 | – | – | 0.2325 | 3.1306 | – | 4554752 | – |
| 3 | – | – | 37.8207 | 6.9643 | – | – | – |
| 4 | – | – | 54.3924 | – | backward_elimination 3.1094, best_party 3.6994, cost_aware 2.8813, diversity_selection 5.8904, dynamic_selection 15.7019, equal_weights 15.5035, exhaustive_selection 3.7253, forward_selection 3.5395, learned_weights 16.2890, stacking 16.4913, threshold 3.2605, top_k 3.6714 | 25538560 | – |
| 5 | – | – | 48.2407 | – | backward_elimination 3.0903, best_party 3.4599, cost_aware 3.6096, diversity_selection 3.5433, dynamic_selection 15.6207, equal_weights 15.1804, exhaustive_selection 3.2709, forward_selection 2.9909, learned_weights 21.2743, stacking 20.1272, threshold 4.9105, top_k 5.0601 | 25190400 | – |
| 6 | – | – | 36.0359 | 5.7770 | – | – | – |
| 7 | – | – | 38.1806 | 5.7636 | – | – | – |
| 8 | – | – | 0.0768 | 2.4196 | – | 5521408 | – |
| 9 | – | – | 0.0920 | 3.9942 | – | 4820992 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
