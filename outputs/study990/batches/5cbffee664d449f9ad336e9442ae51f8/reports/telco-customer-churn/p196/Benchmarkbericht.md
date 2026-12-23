# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70539 | 0.77999 |
| 1 | telco-customer-churn | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70539 | 0.77999 |
| 1 | telco-customer-churn | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70539 | 0.77999 |
| 1 | telco-customer-churn | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70539 | 0.77999 |
| 1 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.64661 | 0.77857 |
| 1 | telco-customer-churn | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69673 | 0.79134 |
| 1 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70539 | 0.77999 |
| 1 | telco-customer-churn | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70539 | 0.77999 |
| 1 | telco-customer-churn | knn | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70751 | 0.79418 |
| 1 | telco-customer-churn | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69249 | 0.79063 |
| 1 | telco-customer-churn | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68780 | 0.78495 |
| 1 | telco-customer-churn | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70539 | 0.77999 |
| 2 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 3 | telco-customer-churn | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70539 | 0.77999 |
| 4 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 5 | telco-customer-churn | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66738 | 0.75089 |
| 6 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 7 | telco-customer-churn | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65655 | 0.76153 |
| 8 | telco-customer-churn | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68288 | 0.78282 |
| 8 | telco-customer-churn | knn | 42 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66485 | 0.76082 |
| 8 | telco-customer-churn | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66485 | 0.76082 |
| 8 | telco-customer-churn | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68288 | 0.78282 |
| 8 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.63662 | 0.77644 |
| 8 | telco-customer-churn | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68288 | 0.78282 |
| 8 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66485 | 0.76082 |
| 8 | telco-customer-churn | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66485 | 0.76082 |
| 8 | telco-customer-churn | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68288 | 0.78282 |
| 8 | telco-customer-churn | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68295 | 0.78211 |
| 8 | telco-customer-churn | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68288 | 0.78282 |
| 8 | telco-customer-churn | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66485 | 0.76082 |
| 9 | telco-customer-churn | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69181 | 0.78992 |
| 9 | telco-customer-churn | knn | 123 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68823 | 0.76650 |
| 9 | telco-customer-churn | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68823 | 0.76650 |
| 9 | telco-customer-churn | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68823 | 0.76650 |
| 9 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.64226 | 0.77928 |
| 9 | telco-customer-churn | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69181 | 0.78992 |
| 9 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68823 | 0.76650 |
| 9 | telco-customer-churn | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68823 | 0.76650 |
| 9 | telco-customer-churn | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70072 | 0.78779 |
| 9 | telco-customer-churn | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69812 | 0.79063 |
| 9 | telco-customer-churn | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69117 | 0.78850 |
| 9 | telco-customer-churn | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68823 | 0.76650 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.00305 | +0.00142 |
| 1 | best_party | 6 | paired | -0.00305 | +0.00142 |
| 1 | cost_aware | 6 | paired | -0.00305 | +0.00142 |
| 1 | diversity_selection | 6 | paired | -0.00305 | +0.00142 |
| 1 | dynamic_selection | 6 | paired | -0.06184 | +0.00000 |
| 1 | equal_weights | 6 | paired | -0.01172 | +0.01278 |
| 1 | exhaustive_selection | 6 | paired | -0.00305 | +0.00142 |
| 1 | forward_selection | 6 | paired | -0.00305 | +0.00142 |
| 1 | learned_weights | 6 | paired | -0.00094 | +0.01561 |
| 1 | stacking | 6 | paired | -0.01596 | +0.01207 |
| 1 | threshold | 6 | paired | -0.02064 | +0.00639 |
| 1 | top_k | 6 | paired | -0.00305 | +0.00142 |
| 3 | – | 6 | paired | -0.00305 | +0.00142 |
| 5 | – | 4 | paired | -0.03458 | -0.02484 |
| 7 | – | 2 | paired | -0.03924 | -0.00284 |
| 8 | backward_elimination | 2 | paired | -0.01291 | +0.01845 |
| 8 | best_party | 2 | paired | -0.03094 | -0.00355 |
| 8 | cost_aware | 2 | paired | -0.03094 | -0.00355 |
| 8 | diversity_selection | 2 | paired | -0.01291 | +0.01845 |
| 8 | dynamic_selection | 2 | paired | -0.05917 | +0.01207 |
| 8 | equal_weights | 2 | paired | -0.01291 | +0.01845 |
| 8 | exhaustive_selection | 2 | paired | -0.03094 | -0.00355 |
| 8 | forward_selection | 2 | paired | -0.03094 | -0.00355 |
| 8 | learned_weights | 2 | paired | -0.01291 | +0.01845 |
| 8 | stacking | 2 | paired | -0.01284 | +0.01774 |
| 8 | threshold | 2 | paired | -0.01291 | +0.01845 |
| 8 | top_k | 2 | paired | -0.03094 | -0.00355 |
| 9 | backward_elimination | 4 | paired | -0.01015 | +0.01419 |
| 9 | best_party | 4 | paired | -0.01373 | -0.00923 |
| 9 | cost_aware | 4 | paired | -0.01373 | -0.00923 |
| 9 | diversity_selection | 4 | paired | -0.01373 | -0.00923 |
| 9 | dynamic_selection | 4 | paired | -0.05970 | +0.00355 |
| 9 | equal_weights | 4 | paired | -0.01015 | +0.01419 |
| 9 | exhaustive_selection | 4 | paired | -0.01373 | -0.00923 |
| 9 | forward_selection | 4 | paired | -0.01373 | -0.00923 |
| 9 | learned_weights | 4 | paired | -0.00123 | +0.01207 |
| 9 | stacking | 4 | paired | -0.00384 | +0.01490 |
| 9 | threshold | 4 | paired | -0.01078 | +0.01278 |
| 9 | top_k | 4 | paired | -0.01373 | -0.00923 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01591 | -0.00379 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01591 | -0.00379 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01159 | +0.01514 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02562 | -0.00875 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01088 | +0.01490 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01478 | +0.01254 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00503 | +0.01538 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00870 | +0.01136 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01591 | -0.00379 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06024 | +0.00520 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01591 | -0.00379 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00990 | +0.00355 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01591 | -0.00379 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2260 | – | backward_elimination 0.2521, best_party 0.0857, cost_aware 0.0665, diversity_selection 0.0643, dynamic_selection 0.0994, equal_weights 0.1659, exhaustive_selection 0.0603, forward_selection 0.0535, learned_weights 0.1397, stacking 0.1620, threshold 0.0674, top_k 0.0672 | 5693440 | – |
| 2 | – | – | 0.1427 | 0.1107 | – | – | – |
| 3 | – | – | 0.0293 | 0.0613 | – | 180224 | – |
| 4 | – | – | 0.1989 | 0.1051 | – | – | – |
| 5 | – | – | 0.0247 | 0.0583 | – | 28672 | – |
| 6 | – | – | 0.1660 | 0.0675 | – | – | – |
| 7 | – | – | 0.0208 | 0.0653 | – | 114688 | – |
| 8 | – | – | 0.1877 | – | backward_elimination 0.1264, best_party 0.0276, cost_aware 0.0333, diversity_selection 0.0878, dynamic_selection 0.0805, equal_weights 0.0868, exhaustive_selection 0.0291, forward_selection 0.0300, learned_weights 0.1184, stacking 0.1136, threshold 0.1124, top_k 0.0456 | 6324224 | – |
| 9 | – | – | 0.2570 | – | backward_elimination 0.1160, best_party 0.0233, cost_aware 0.0325, diversity_selection 0.0329, dynamic_selection 0.0926, equal_weights 0.1036, exhaustive_selection 0.0243, forward_selection 0.0300, learned_weights 0.1829, stacking 0.1325, threshold 0.0705, top_k 0.0216 | 6434816 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
