# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.71113 | 0.79276 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71575 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71575 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71575 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72393 | 0.80767 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.67550 | 0.79276 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72393 | 0.80767 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71575 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71575 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71874 | 0.80057 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71529 | 0.80412 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72393 | 0.80767 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71575 | 0.79205 |
| 3 | telco-customer-churn | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69520 | 0.77928 |
| 4 | telco-customer-churn | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69732 | 0.78353 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71915 | 0.79915 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69520 | 0.77928 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69520 | 0.77928 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71915 | 0.79915 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.67943 | 0.79418 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71915 | 0.79915 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71915 | 0.79915 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71915 | 0.79915 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70316 | 0.78637 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70017 | 0.79347 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71915 | 0.79915 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71915 | 0.79915 |
| 6 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.70686 | 0.79418 |
| 7 | telco-customer-churn | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66526 | 0.75586 |
| 8 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71813 | 0.80057 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69732 | 0.78353 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69732 | 0.78353 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69732 | 0.78353 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70549 | 0.79276 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.65706 | 0.78070 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70549 | 0.79276 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69732 | 0.78353 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69732 | 0.78353 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69942 | 0.78779 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68758 | 0.78779 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70549 | 0.79276 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69732 | 0.78353 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.00238 | -0.00852 |
| 2 | best_party | 8 | paired | -0.00238 | -0.00852 |
| 2 | cost_aware | 8 | paired | -0.00238 | -0.00852 |
| 2 | diversity_selection | 8 | paired | +0.00580 | +0.00710 |
| 2 | dynamic_selection | 8 | paired | -0.04263 | -0.00781 |
| 2 | equal_weights | 8 | paired | +0.00580 | +0.00710 |
| 2 | exhaustive_selection | 8 | paired | -0.00238 | -0.00852 |
| 2 | forward_selection | 8 | paired | -0.00238 | -0.00852 |
| 2 | learned_weights | 8 | paired | +0.00061 | +0.00000 |
| 2 | stacking | 8 | paired | -0.00283 | +0.00355 |
| 2 | threshold | 8 | paired | +0.00580 | +0.00710 |
| 2 | top_k | 8 | paired | -0.00238 | -0.00852 |
| 3 | – | 1 | paired | -0.01593 | -0.01348 |
| 4 | – | 6 | paired | -0.00955 | -0.01065 |
| 5 | backward_elimination | 1 | paired | +0.00802 | +0.00639 |
| 5 | best_party | 1 | paired | -0.01593 | -0.01348 |
| 5 | cost_aware | 1 | paired | -0.01593 | -0.01348 |
| 5 | diversity_selection | 1 | paired | +0.00802 | +0.00639 |
| 5 | dynamic_selection | 1 | paired | -0.03170 | +0.00142 |
| 5 | equal_weights | 1 | paired | +0.00802 | +0.00639 |
| 5 | exhaustive_selection | 1 | paired | +0.00802 | +0.00639 |
| 5 | forward_selection | 1 | paired | +0.00802 | +0.00639 |
| 5 | learned_weights | 1 | paired | -0.00797 | -0.00639 |
| 5 | stacking | 1 | paired | -0.01097 | +0.00071 |
| 5 | threshold | 1 | paired | +0.00802 | +0.00639 |
| 5 | top_k | 1 | paired | +0.00802 | +0.00639 |
| 7 | – | 8 | paired | -0.05286 | -0.04471 |
| 9 | backward_elimination | 6 | paired | -0.00955 | -0.01065 |
| 9 | best_party | 6 | paired | -0.00955 | -0.01065 |
| 9 | cost_aware | 6 | paired | -0.00955 | -0.01065 |
| 9 | diversity_selection | 6 | paired | -0.00137 | -0.00142 |
| 9 | dynamic_selection | 6 | paired | -0.04980 | -0.01348 |
| 9 | equal_weights | 6 | paired | -0.00137 | -0.00142 |
| 9 | exhaustive_selection | 6 | paired | -0.00955 | -0.01065 |
| 9 | forward_selection | 6 | paired | -0.00955 | -0.01065 |
| 9 | learned_weights | 6 | paired | -0.00744 | -0.00639 |
| 9 | stacking | 6 | paired | -0.01928 | -0.00639 |
| 9 | threshold | 6 | paired | -0.00137 | -0.00142 |
| 9 | top_k | 6 | paired | -0.00955 | -0.01065 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00928 | -0.01088 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00928 | -0.01088 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04138 | -0.00662 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00415 | +0.00402 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01103 | -0.00071 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00130 | -0.00426 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00415 | +0.00402 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00415 | +0.00402 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00130 | -0.00426 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00130 | -0.00426 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00130 | -0.00426 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02611 | -0.02295 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00493 | -0.00426 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5730 | 0.0652 | – | – | – |
| 2 | – | – | 1.2021 | – | backward_elimination 0.0434, best_party 0.0489, cost_aware 0.0533, diversity_selection 0.1053, dynamic_selection 0.1076, equal_weights 0.1060, exhaustive_selection 0.0520, forward_selection 0.0407, learned_weights 0.1092, stacking 0.0901, threshold 0.0882, top_k 0.0324 | 4976640 | – |
| 3 | – | – | 0.0835 | 0.0380 | – | 114688 | – |
| 4 | – | – | 0.1025 | 0.0393 | – | 32768 | – |
| 5 | – | – | 1.2264 | – | backward_elimination 0.0937, best_party 0.0418, cost_aware 0.0461, diversity_selection 0.0740, dynamic_selection 0.0786, equal_weights 0.0735, exhaustive_selection 0.0884, forward_selection 0.0795, learned_weights 0.0797, stacking 0.0737, threshold 0.0760, top_k 0.0916 | 5173248 | – |
| 6 | – | – | 0.7409 | 0.1141 | – | – | – |
| 7 | – | – | 0.1139 | 0.0414 | – | 20480 | – |
| 8 | – | – | 0.6691 | 0.0552 | – | – | – |
| 9 | – | – | 1.3547 | – | backward_elimination 0.0484, best_party 0.0376, cost_aware 0.0419, diversity_selection 0.0888, dynamic_selection 0.0850, equal_weights 0.0868, exhaustive_selection 0.0447, forward_selection 0.0393, learned_weights 0.0911, stacking 0.0951, threshold 0.0836, top_k 0.0392 | 5312512 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
