# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66047 | 0.74237 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71930 | 0.79631 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71930 | 0.79631 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71930 | 0.79631 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69541 | 0.78708 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.67433 | 0.79063 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69541 | 0.78708 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71930 | 0.79631 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71930 | 0.79631 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71726 | 0.79844 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69741 | 0.79205 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69541 | 0.78708 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71930 | 0.79631 |
| 3 | telco-customer-churn | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 8 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.01712 | -0.02129 |
| 2 | backward_elimination | 9 | paired | +0.04171 | +0.03265 |
| 2 | best_party | 9 | paired | +0.04171 | +0.03265 |
| 2 | cost_aware | 9 | paired | +0.04171 | +0.03265 |
| 2 | diversity_selection | 9 | paired | +0.01781 | +0.02342 |
| 2 | dynamic_selection | 9 | paired | -0.00326 | +0.02697 |
| 2 | equal_weights | 9 | paired | +0.01781 | +0.02342 |
| 2 | exhaustive_selection | 9 | paired | +0.04171 | +0.03265 |
| 2 | forward_selection | 9 | paired | +0.04171 | +0.03265 |
| 2 | learned_weights | 9 | paired | +0.03966 | +0.03478 |
| 2 | stacking | 9 | paired | +0.01981 | +0.02839 |
| 2 | threshold | 9 | paired | +0.01781 | +0.02342 |
| 2 | top_k | 9 | paired | +0.04171 | +0.03265 |
| 3 | – | 4 | paired | -0.26887 | -0.01065 |
| 5 | backward_elimination | 4 | paired | -0.26887 | -0.01065 |
| 5 | best_party | 4 | paired | -0.26887 | -0.01065 |
| 5 | cost_aware | 4 | paired | -0.26887 | -0.01065 |
| 5 | diversity_selection | 4 | paired | -0.26887 | -0.01065 |
| 5 | dynamic_selection | 4 | paired | -0.26887 | -0.01065 |
| 5 | equal_weights | 4 | paired | -0.26887 | -0.01065 |
| 5 | exhaustive_selection | 4 | paired | -0.26887 | -0.01065 |
| 5 | forward_selection | 4 | paired | -0.26887 | -0.01065 |
| 5 | learned_weights | 4 | paired | -0.26887 | -0.01065 |
| 5 | stacking | 4 | paired | -0.26887 | -0.01065 |
| 5 | threshold | 4 | paired | -0.26887 | -0.01065 |
| 5 | top_k | 4 | paired | -0.26887 | -0.01065 |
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
| 7 | – | 8 | paired | -0.31781 | -0.07523 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.18166 | -0.01774 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.18962 | -0.02082 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.19665 | -0.01964 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.18166 | -0.01774 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.18234 | -0.01703 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.18962 | -0.02082 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.18166 | -0.01774 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.18166 | -0.01774 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.18166 | -0.01774 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.20127 | -0.03572 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.18166 | -0.01774 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.18896 | -0.01916 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.18962 | -0.02082 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0647 | 0.0239 | – | 20480 | – |
| 2 | – | – | 11.2969 | – | backward_elimination 0.0237, best_party 0.0223, cost_aware 0.0271, diversity_selection 0.0404, dynamic_selection 0.0390, equal_weights 0.0418, exhaustive_selection 0.0263, forward_selection 0.0306, learned_weights 0.0447, stacking 0.0370, threshold 0.0596, top_k 0.0200 | 5181440 | – |
| 3 | – | – | 0.0477 | 0.0235 | – | 20480 | – |
| 4 | – | – | 4.6410 | 0.0859 | – | – | – |
| 5 | – | – | 0.5345 | – | backward_elimination 0.0253, best_party 0.0216, cost_aware 0.0238, diversity_selection 0.0207, dynamic_selection 0.0537, equal_weights 0.0474, exhaustive_selection 0.0292, forward_selection 0.0339, learned_weights 0.1062, stacking 0.1012, threshold 0.1110, top_k 0.0315 | 5550080 | – |
| 6 | – | – | 0.5010 | – | backward_elimination 0.0528, best_party 0.0360, cost_aware 0.0319, diversity_selection 0.0461, dynamic_selection 0.0297, equal_weights 0.0302, exhaustive_selection 0.0153, forward_selection 0.0164, learned_weights 0.0325, stacking 0.0311, threshold 0.0295, top_k 0.0157 | 5099520 | – |
| 7 | – | – | 0.0457 | 0.0219 | – | 147456 | – |
| 8 | – | – | 6.2777 | 0.0466 | – | – | – |
| 9 | – | – | 6.9554 | 0.0624 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
