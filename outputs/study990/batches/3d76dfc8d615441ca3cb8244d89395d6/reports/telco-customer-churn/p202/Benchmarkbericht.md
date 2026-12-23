# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.53843 | 0.70759 |
| 3 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 4 | telco-customer-churn | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66990 | 0.75586 |
| 4 | telco-customer-churn | knn | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66990 | 0.75586 |
| 4 | telco-customer-churn | knn | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66990 | 0.75586 |
| 4 | telco-customer-churn | knn | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66990 | 0.75586 |
| 4 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.55679 | 0.76082 |
| 4 | telco-customer-churn | knn | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60787 | 0.77360 |
| 4 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66990 | 0.75586 |
| 4 | telco-customer-churn | knn | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66990 | 0.75586 |
| 4 | telco-customer-churn | knn | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66283 | 0.77289 |
| 4 | telco-customer-churn | knn | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.67581 | 0.77928 |
| 4 | telco-customer-churn | knn | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66990 | 0.75586 |
| 4 | telco-customer-churn | knn | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66990 | 0.75586 |
| 5 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 6 | telco-customer-churn | knn | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.67482 | 0.79205 |
| 6 | telco-customer-churn | knn | 456 | party_local / best_party (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71395 | 0.78495 |
| 6 | telco-customer-churn | knn | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71395 | 0.78495 |
| 6 | telco-customer-churn | knn | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71395 | 0.78495 |
| 6 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49600 | 0.75089 |
| 6 | telco-customer-churn | knn | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.54716 | 0.75869 |
| 6 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71395 | 0.78495 |
| 6 | telco-customer-churn | knn | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71395 | 0.78495 |
| 6 | telco-customer-churn | knn | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66973 | 0.79134 |
| 6 | telco-customer-churn | knn | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69513 | 0.79489 |
| 6 | telco-customer-churn | knn | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71395 | 0.78495 |
| 6 | telco-customer-churn | knn | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71395 | 0.78495 |
| 7 | telco-customer-churn | knn | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.63098 | 0.73031 |
| 8 | telco-customer-churn | knn | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.63052 | 0.76721 |
| 8 | telco-customer-churn | knn | 42 | party_local / best_party (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66040 | 0.75586 |
| 8 | telco-customer-churn | knn | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66040 | 0.75586 |
| 8 | telco-customer-churn | knn | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66040 | 0.75586 |
| 8 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51559 | 0.75089 |
| 8 | telco-customer-churn | knn | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58151 | 0.76579 |
| 8 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66040 | 0.75586 |
| 8 | telco-customer-churn | knn | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66040 | 0.75586 |
| 8 | telco-customer-churn | knn | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66174 | 0.78282 |
| 8 | telco-customer-churn | knn | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66850 | 0.78353 |
| 8 | telco-customer-churn | knn | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65692 | 0.77857 |
| 8 | telco-customer-churn | knn | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66040 | 0.75586 |
| 9 | telco-customer-churn | knn | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46103 | 0.70759 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.17002 | -0.07097 |
| 4 | backward_elimination | 3 | paired | -0.03206 | -0.01987 |
| 4 | best_party | 3 | paired | -0.03206 | -0.01987 |
| 4 | cost_aware | 3 | paired | -0.03206 | -0.01987 |
| 4 | diversity_selection | 3 | paired | -0.03206 | -0.01987 |
| 4 | dynamic_selection | 3 | paired | -0.14517 | -0.01490 |
| 4 | equal_weights | 3 | paired | -0.09409 | -0.00213 |
| 4 | exhaustive_selection | 3 | paired | -0.03206 | -0.01987 |
| 4 | forward_selection | 3 | paired | -0.03206 | -0.01987 |
| 4 | learned_weights | 3 | paired | -0.03912 | -0.00284 |
| 4 | stacking | 3 | paired | -0.02615 | +0.00355 |
| 4 | threshold | 3 | paired | -0.03206 | -0.01987 |
| 4 | top_k | 3 | paired | -0.03206 | -0.01987 |
| 6 | backward_elimination | 5 | paired | -0.03362 | +0.01348 |
| 6 | best_party | 5 | paired | +0.00550 | +0.00639 |
| 6 | cost_aware | 5 | paired | +0.00550 | +0.00639 |
| 6 | diversity_selection | 5 | paired | +0.00550 | +0.00639 |
| 6 | dynamic_selection | 5 | paired | -0.21244 | -0.02768 |
| 6 | equal_weights | 5 | paired | -0.16128 | -0.01987 |
| 6 | exhaustive_selection | 5 | paired | +0.00550 | +0.00639 |
| 6 | forward_selection | 5 | paired | +0.00550 | +0.00639 |
| 6 | learned_weights | 5 | paired | -0.03872 | +0.01278 |
| 6 | stacking | 5 | paired | -0.01332 | +0.01632 |
| 6 | threshold | 5 | paired | +0.00550 | +0.00639 |
| 6 | top_k | 5 | paired | +0.00550 | +0.00639 |
| 7 | – | 1 | paired | -0.06481 | -0.03407 |
| 8 | backward_elimination | 1 | paired | -0.06527 | +0.00284 |
| 8 | best_party | 1 | paired | -0.03539 | -0.00852 |
| 8 | cost_aware | 1 | paired | -0.03539 | -0.00852 |
| 8 | diversity_selection | 1 | paired | -0.03539 | -0.00852 |
| 8 | dynamic_selection | 1 | paired | -0.18020 | -0.01348 |
| 8 | equal_weights | 1 | paired | -0.11428 | +0.00142 |
| 8 | exhaustive_selection | 1 | paired | -0.03539 | -0.00852 |
| 8 | forward_selection | 1 | paired | -0.03539 | -0.00852 |
| 8 | learned_weights | 1 | paired | -0.03405 | +0.01845 |
| 8 | stacking | 1 | paired | -0.02729 | +0.01916 |
| 8 | threshold | 1 | paired | -0.03887 | +0.01419 |
| 8 | top_k | 1 | paired | -0.03539 | -0.00852 |
| 9 | – | 3 | paired | -0.24092 | -0.06813 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02065 | -0.00733 |
| knn | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02225 | +0.01301 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02065 | -0.00733 |
| knn | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02181 | +0.00024 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04365 | -0.00118 |
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02065 | -0.00733 |
| knn | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15858 | -0.05772 |
| knn | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02065 | -0.00733 |
| knn | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03730 | +0.00946 |
| knn | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02065 | -0.00733 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17927 | -0.01869 |
| knn | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12322 | -0.00686 |
| knn | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02065 | -0.00733 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0705 | 0.0597 | – | – | – |
| 2 | – | – | 0.0257 | 0.0463 | – | 184320 | – |
| 3 | – | – | 0.0749 | 0.0560 | – | – | – |
| 4 | – | – | 0.2392 | – | backward_elimination 0.0372, best_party 0.0482, cost_aware 0.0171, diversity_selection 0.0177, dynamic_selection 0.1060, equal_weights 0.1332, exhaustive_selection 0.0320, forward_selection 0.0358, learned_weights 0.2976, stacking 0.2697, threshold 0.0580, top_k 0.0350 | 6320128 | – |
| 5 | – | – | 0.1433 | 0.1490 | – | – | – |
| 6 | – | – | 0.2160 | – | backward_elimination 0.0837, best_party 0.0149, cost_aware 0.0153, diversity_selection 0.0169, dynamic_selection 0.2603, equal_weights 0.3052, exhaustive_selection 0.0358, forward_selection 0.0314, learned_weights 0.1135, stacking 0.1171, threshold 0.0127, top_k 0.0161 | 6430720 | – |
| 7 | – | – | 0.0182 | 0.0296 | – | 192512 | – |
| 8 | – | – | 0.2107 | – | backward_elimination 0.0597, best_party 0.0203, cost_aware 0.0205, diversity_selection 0.0200, dynamic_selection 0.0984, equal_weights 0.0988, exhaustive_selection 0.0212, forward_selection 0.0211, learned_weights 0.1068, stacking 0.1055, threshold 0.0662, top_k 0.0230 | 6705152 | – |
| 9 | – | – | 0.0199 | 0.0280 | – | 139264 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
