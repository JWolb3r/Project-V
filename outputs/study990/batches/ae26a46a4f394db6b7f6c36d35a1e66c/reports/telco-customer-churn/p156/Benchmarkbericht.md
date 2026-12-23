# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70057 | 0.78495 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69470 | 0.78282 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69470 | 0.78282 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70057 | 0.78495 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.67585 | 0.78779 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70057 | 0.78495 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70057 | 0.78495 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70057 | 0.78495 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69933 | 0.78566 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68852 | 0.78495 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70057 | 0.78495 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70057 | 0.78495 |
| 3 | telco-customer-churn | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69470 | 0.78282 |
| 4 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 5 | telco-customer-churn | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 8 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.31781 | -0.07523 |
| 2 | backward_elimination | 4 | paired | +0.00821 | +0.03974 |
| 2 | best_party | 4 | paired | +0.00234 | +0.03762 |
| 2 | cost_aware | 4 | paired | +0.00234 | +0.03762 |
| 2 | diversity_selection | 4 | paired | +0.00821 | +0.03974 |
| 2 | dynamic_selection | 4 | paired | -0.01650 | +0.04258 |
| 2 | equal_weights | 4 | paired | +0.00821 | +0.03974 |
| 2 | exhaustive_selection | 4 | paired | +0.00821 | +0.03974 |
| 2 | forward_selection | 4 | paired | +0.00821 | +0.03974 |
| 2 | learned_weights | 4 | paired | +0.00698 | +0.04045 |
| 2 | stacking | 4 | paired | -0.00384 | +0.03974 |
| 2 | threshold | 4 | paired | +0.00821 | +0.03974 |
| 2 | top_k | 4 | paired | +0.00821 | +0.03974 |
| 3 | – | 4 | paired | +0.00234 | +0.03762 |
| 5 | – | 9 | paired | -0.25411 | -0.02910 |
| 6 | backward_elimination | 8 | paired | -0.31781 | -0.07523 |
| 6 | best_party | 8 | paired | -0.31781 | -0.07523 |
| 6 | cost_aware | 8 | paired | -0.31781 | -0.07523 |
| 6 | diversity_selection | 8 | paired | -0.31781 | -0.07523 |
| 6 | dynamic_selection | 8 | paired | -0.31781 | -0.07523 |
| 6 | equal_weights | 8 | paired | -0.31781 | -0.07523 |
| 6 | exhaustive_selection | 8 | paired | -0.31781 | -0.07523 |
| 6 | forward_selection | 8 | paired | -0.31781 | -0.07523 |
| 6 | learned_weights | 8 | paired | -0.31781 | -0.07523 |
| 6 | stacking | 8 | paired | -0.31781 | -0.07523 |
| 6 | threshold | 8 | paired | -0.31781 | -0.07523 |
| 6 | top_k | 8 | paired | -0.31781 | -0.07523 |
| 7 | backward_elimination | 9 | paired | -0.25411 | -0.02910 |
| 7 | best_party | 9 | paired | -0.25411 | -0.02910 |
| 7 | cost_aware | 9 | paired | -0.25411 | -0.02910 |
| 7 | diversity_selection | 9 | paired | -0.25411 | -0.02910 |
| 7 | dynamic_selection | 9 | paired | -0.25411 | -0.02910 |
| 7 | equal_weights | 9 | paired | -0.25411 | -0.02910 |
| 7 | exhaustive_selection | 9 | paired | -0.25411 | -0.02910 |
| 7 | forward_selection | 9 | paired | -0.25411 | -0.02910 |
| 7 | learned_weights | 9 | paired | -0.25411 | -0.02910 |
| 7 | stacking | 9 | paired | -0.25411 | -0.02910 |
| 7 | threshold | 9 | paired | -0.25411 | -0.02910 |
| 7 | top_k | 9 | paired | -0.25411 | -0.02910 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18791 | -0.02153 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18791 | -0.02153 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18986 | -0.02224 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19192 | -0.02153 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18791 | -0.02153 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18986 | -0.02224 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18791 | -0.02153 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18986 | -0.02224 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18791 | -0.02153 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19614 | -0.02058 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18832 | -0.02129 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18791 | -0.02153 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18791 | -0.02153 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0749 | 0.0672 | – | 147456 | – |
| 2 | – | – | 11.0605 | – | backward_elimination 0.0548, best_party 0.0272, cost_aware 0.0290, diversity_selection 0.0705, dynamic_selection 0.0607, equal_weights 0.0797, exhaustive_selection 0.0671, forward_selection 0.0566, learned_weights 0.0531, stacking 0.0868, threshold 0.0349, top_k 0.0308 | 6598656 | – |
| 3 | – | – | 0.0370 | 0.0267 | – | 32768 | – |
| 4 | – | – | 6.8102 | 0.0590 | – | – | – |
| 5 | – | – | 0.0711 | 0.0546 | – | 28672 | – |
| 6 | – | – | 0.5262 | – | backward_elimination 0.0226, best_party 0.0171, cost_aware 0.0186, diversity_selection 0.0151, dynamic_selection 0.0320, equal_weights 0.1089, exhaustive_selection 0.0801, forward_selection 0.0485, learned_weights 0.0848, stacking 0.1029, threshold 0.0932, top_k 0.0312 | 5976064 | – |
| 7 | – | – | 0.3422 | – | backward_elimination 0.0597, best_party 0.0543, cost_aware 0.0552, diversity_selection 0.0550, dynamic_selection 0.1018, equal_weights 0.0837, exhaustive_selection 0.0411, forward_selection 0.0491, learned_weights 0.0866, stacking 0.1146, threshold 0.1164, top_k 0.0390 | 5988352 | – |
| 8 | – | – | 7.6178 | 0.0602 | – | – | – |
| 9 | – | – | 5.5396 | 0.0306 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
