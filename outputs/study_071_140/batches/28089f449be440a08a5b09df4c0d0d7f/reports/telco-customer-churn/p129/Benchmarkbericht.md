# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71743 | 0.79986 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72867 | 0.80412 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72867 | 0.80412 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72867 | 0.80412 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72867 | 0.80412 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66074 | 0.78566 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70292 | 0.79631 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72867 | 0.80412 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72867 | 0.80412 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.73119 | 0.80837 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71781 | 0.80341 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70292 | 0.79631 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72867 | 0.80412 |
| 3 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 4 | telco-customer-churn | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72655 | 0.79915 |
| 5 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 6 | telco-customer-churn | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72867 | 0.80412 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72655 | 0.79915 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72655 | 0.79915 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72655 | 0.79915 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72655 | 0.79915 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68669 | 0.78921 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71905 | 0.79844 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72655 | 0.79915 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72655 | 0.79915 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72486 | 0.80199 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71425 | 0.79915 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71905 | 0.79844 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72655 | 0.79915 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70893 | 0.79631 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71743 | 0.79986 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71743 | 0.79986 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70893 | 0.79631 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67977 | 0.79631 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70893 | 0.79631 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70893 | 0.79631 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70893 | 0.79631 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72577 | 0.80767 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72313 | 0.80625 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70893 | 0.79631 |
| 8 | telco-customer-churn | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70893 | 0.79631 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | +0.01489 | +0.01348 |
| 2 | backward_elimination | 5 | paired | -0.01741 | -0.00994 |
| 2 | best_party | 5 | paired | -0.01741 | -0.00994 |
| 2 | cost_aware | 5 | paired | -0.01741 | -0.00994 |
| 2 | diversity_selection | 5 | paired | -0.01741 | -0.00994 |
| 2 | dynamic_selection | 5 | paired | -0.08534 | -0.02839 |
| 2 | equal_weights | 5 | paired | -0.04316 | -0.01774 |
| 2 | exhaustive_selection | 5 | paired | -0.01741 | -0.00994 |
| 2 | forward_selection | 5 | paired | -0.01741 | -0.00994 |
| 2 | learned_weights | 5 | paired | -0.01489 | -0.00568 |
| 2 | stacking | 5 | paired | -0.02827 | -0.01065 |
| 2 | threshold | 5 | paired | -0.04316 | -0.01774 |
| 2 | top_k | 5 | paired | -0.01741 | -0.00994 |
| 4 | – | 3 | paired | +0.00415 | +0.00426 |
| 6 | – | 5 | paired | -0.01741 | -0.00994 |
| 7 | backward_elimination | 3 | paired | +0.00415 | +0.00426 |
| 7 | best_party | 3 | paired | +0.00415 | +0.00426 |
| 7 | cost_aware | 3 | paired | +0.00415 | +0.00426 |
| 7 | diversity_selection | 3 | paired | +0.00415 | +0.00426 |
| 7 | dynamic_selection | 3 | paired | -0.03572 | -0.00568 |
| 7 | equal_weights | 3 | paired | -0.00336 | +0.00355 |
| 7 | exhaustive_selection | 3 | paired | +0.00415 | +0.00426 |
| 7 | forward_selection | 3 | paired | +0.00415 | +0.00426 |
| 7 | learned_weights | 3 | paired | +0.00246 | +0.00710 |
| 7 | stacking | 3 | paired | -0.00815 | +0.00426 |
| 7 | threshold | 3 | paired | -0.00336 | +0.00355 |
| 7 | top_k | 3 | paired | +0.00415 | +0.00426 |
| 8 | backward_elimination | 9 | paired | +0.00639 | +0.00994 |
| 8 | best_party | 9 | paired | +0.01489 | +0.01348 |
| 8 | cost_aware | 9 | paired | +0.01489 | +0.01348 |
| 8 | diversity_selection | 9 | paired | +0.00639 | +0.00994 |
| 8 | dynamic_selection | 9 | paired | -0.02277 | +0.00994 |
| 8 | equal_weights | 9 | paired | +0.00639 | +0.00994 |
| 8 | exhaustive_selection | 9 | paired | +0.00639 | +0.00994 |
| 8 | forward_selection | 9 | paired | +0.00639 | +0.00994 |
| 8 | learned_weights | 9 | paired | +0.02322 | +0.02129 |
| 8 | stacking | 9 | paired | +0.02059 | +0.01987 |
| 8 | threshold | 9 | paired | +0.00639 | +0.00994 |
| 8 | top_k | 9 | paired | +0.00639 | +0.00994 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00054 | +0.00260 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00054 | +0.00260 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00229 | +0.00142 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04794 | -0.00804 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00229 | +0.00142 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00528 | +0.00449 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01338 | -0.00142 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00229 | +0.00142 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00360 | +0.00757 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00054 | +0.00260 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00229 | +0.00142 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00229 | +0.00142 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01338 | -0.00142 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0041 | 0.0137 | – | – | – |
| 2 | – | – | 0.0938 | – | backward_elimination 0.0099, best_party 0.0080, cost_aware 0.0086, diversity_selection 0.0085, dynamic_selection 0.0166, equal_weights 0.0167, exhaustive_selection 0.0078, forward_selection 0.0083, learned_weights 0.0164, stacking 0.0166, threshold 0.0172, top_k 0.0086 | – | – |
| 3 | – | – | 0.0895 | 0.0142 | – | – | – |
| 4 | – | – | 0.0036 | 0.0097 | – | – | – |
| 5 | – | – | 0.0898 | 0.0135 | – | – | – |
| 6 | – | – | 0.0038 | 0.0099 | – | – | – |
| 7 | – | – | 0.0897 | – | backward_elimination 0.0086, best_party 0.0085, cost_aware 0.0079, diversity_selection 0.0076, dynamic_selection 0.0155, equal_weights 0.0153, exhaustive_selection 0.0082, forward_selection 0.0080, learned_weights 0.0160, stacking 0.0150, threshold 0.0152, top_k 0.0082 | – | – |
| 8 | – | – | 0.0821 | – | backward_elimination 0.0173, best_party 0.0090, cost_aware 0.0092, diversity_selection 0.0169, dynamic_selection 0.0177, equal_weights 0.0174, exhaustive_selection 0.0171, forward_selection 0.0170, learned_weights 0.0174, stacking 0.0168, threshold 0.0172, top_k 0.0169 | – | – |
| 9 | – | – | 0.0977 | 0.0121 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
