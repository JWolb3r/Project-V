# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67269 | 0.76792 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67269 | 0.76792 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67269 | 0.76792 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67269 | 0.76792 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67269 | 0.76792 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67269 | 0.76792 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65896 | 0.76863 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65896 | 0.76863 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67269 | 0.76792 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67269 | 0.76792 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69930 | 0.78495 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69930 | 0.78495 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69930 | 0.78495 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69930 | 0.78495 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.45096 | 0.74095 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.42633 | 0.73527 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69930 | 0.78495 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69930 | 0.78495 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68905 | 0.78779 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68905 | 0.78779 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69930 | 0.78495 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69930 | 0.78495 |
| 3 | telco-customer-churn | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67269 | 0.76792 |
| 4 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 5 | telco-customer-churn | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 7 | telco-customer-churn | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72268 | 0.79631 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72268 | 0.79631 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72268 | 0.79631 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72268 | 0.79631 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72355 | 0.80483 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67921 | 0.79844 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71687 | 0.80837 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72268 | 0.79631 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72268 | 0.79631 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71565 | 0.80057 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72615 | 0.80625 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71687 | 0.80837 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72268 | 0.79631 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.06861 | -0.04187 |
| 1 | best_party | 6 | paired | -0.06861 | -0.04187 |
| 1 | cost_aware | 6 | paired | -0.06861 | -0.04187 |
| 1 | diversity_selection | 6 | paired | -0.06861 | -0.04187 |
| 1 | dynamic_selection | 6 | paired | -0.31781 | -0.07523 |
| 1 | equal_weights | 6 | paired | -0.31781 | -0.07523 |
| 1 | exhaustive_selection | 6 | paired | -0.06861 | -0.04187 |
| 1 | forward_selection | 6 | paired | -0.06861 | -0.04187 |
| 1 | learned_weights | 6 | paired | -0.08234 | -0.04116 |
| 1 | stacking | 6 | paired | -0.08234 | -0.04116 |
| 1 | threshold | 6 | paired | -0.06861 | -0.04187 |
| 1 | top_k | 6 | paired | -0.06861 | -0.04187 |
| 2 | backward_elimination | 4 | paired | +0.00694 | +0.03974 |
| 2 | best_party | 4 | paired | +0.00694 | +0.03974 |
| 2 | cost_aware | 4 | paired | +0.00694 | +0.03974 |
| 2 | diversity_selection | 4 | paired | +0.00694 | +0.03974 |
| 2 | dynamic_selection | 4 | paired | -0.24140 | -0.00426 |
| 2 | equal_weights | 4 | paired | -0.26603 | -0.00994 |
| 2 | exhaustive_selection | 4 | paired | +0.00694 | +0.03974 |
| 2 | forward_selection | 4 | paired | +0.00694 | +0.03974 |
| 2 | learned_weights | 4 | paired | -0.00331 | +0.04258 |
| 2 | stacking | 4 | paired | -0.00331 | +0.04258 |
| 2 | threshold | 4 | paired | +0.00694 | +0.03974 |
| 2 | top_k | 4 | paired | +0.00694 | +0.03974 |
| 3 | – | 6 | paired | -0.06861 | -0.04187 |
| 5 | – | 4 | paired | -0.26887 | -0.01065 |
| 7 | – | 9 | paired | +0.04509 | +0.03265 |
| 8 | backward_elimination | 9 | paired | +0.04509 | +0.03265 |
| 8 | best_party | 9 | paired | +0.04509 | +0.03265 |
| 8 | cost_aware | 9 | paired | +0.04509 | +0.03265 |
| 8 | diversity_selection | 9 | paired | +0.04595 | +0.04116 |
| 8 | dynamic_selection | 9 | paired | +0.00161 | +0.03478 |
| 8 | equal_weights | 9 | paired | +0.03928 | +0.04471 |
| 8 | exhaustive_selection | 9 | paired | +0.04509 | +0.03265 |
| 8 | forward_selection | 9 | paired | +0.04509 | +0.03265 |
| 8 | learned_weights | 9 | paired | +0.03805 | +0.03691 |
| 8 | stacking | 9 | paired | +0.04856 | +0.04258 |
| 8 | threshold | 9 | paired | +0.03928 | +0.04471 |
| 8 | top_k | 9 | paired | +0.04509 | +0.03265 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01586 | +0.01278 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00553 | +0.01017 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00553 | +0.01017 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00553 | +0.01017 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00746 | +0.01419 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00524 | +0.01301 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00553 | +0.01017 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18587 | -0.01490 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01236 | +0.01467 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09746 | -0.00662 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18152 | -0.01348 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00553 | +0.01017 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00553 | +0.01017 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.4792 | – | backward_elimination 0.0237, best_party 0.0320, cost_aware 0.0241, diversity_selection 0.0237, dynamic_selection 0.0546, equal_weights 0.0578, exhaustive_selection 0.0225, forward_selection 0.0233, learned_weights 0.0498, stacking 0.0453, threshold 0.0209, top_k 0.0209 | 5103616 | – |
| 2 | – | – | 5.5490 | – | backward_elimination 0.0176, best_party 0.0162, cost_aware 0.0167, diversity_selection 0.0172, dynamic_selection 0.0466, equal_weights 0.0484, exhaustive_selection 0.0197, forward_selection 0.0202, learned_weights 0.0542, stacking 0.0558, threshold 0.0612, top_k 0.0404 | 6795264 | – |
| 3 | – | – | 0.0175 | 0.0199 | – | 24576 | – |
| 4 | – | – | 3.8664 | 0.0276 | – | – | – |
| 5 | – | – | 0.0163 | 0.0201 | – | 180224 | – |
| 6 | – | – | 4.6775 | 0.0449 | – | – | – |
| 7 | – | – | 0.0284 | 0.0174 | – | 0 | – |
| 8 | – | – | 14.6264 | – | backward_elimination 0.0163, best_party 0.0239, cost_aware 0.0131, diversity_selection 0.0217, dynamic_selection 0.0378, equal_weights 0.0368, exhaustive_selection 0.0272, forward_selection 0.0381, learned_weights 0.1082, stacking 0.1071, threshold 0.1238, top_k 0.0304 | 6393856 | – |
| 9 | – | – | 7.7287 | 0.0968 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
