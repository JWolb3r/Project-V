# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72364 | 0.79560 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72364 | 0.79560 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72364 | 0.79560 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72447 | 0.79986 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70291 | 0.79560 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72183 | 0.80128 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72364 | 0.79560 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72364 | 0.79560 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72867 | 0.80412 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72510 | 0.80341 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72183 | 0.80128 |
| 1 | telco-customer-churn | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72364 | 0.79560 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72651 | 0.80483 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70718 | 0.78992 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70718 | 0.78992 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72651 | 0.80483 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71412 | 0.80767 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72981 | 0.81050 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72651 | 0.80483 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72651 | 0.80483 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72083 | 0.80270 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72304 | 0.80554 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72981 | 0.81050 |
| 2 | telco-customer-churn | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72651 | 0.80483 |
| 3 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 4 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 5 | telco-customer-churn | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71411 | 0.79773 |
| 6 | telco-customer-churn | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67945 | 0.76153 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71040 | 0.79915 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71411 | 0.79773 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71411 | 0.79773 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71495 | 0.79986 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70001 | 0.79915 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71495 | 0.79986 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71040 | 0.79915 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71040 | 0.79915 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71235 | 0.79915 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71362 | 0.79915 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71495 | 0.79986 |
| 7 | telco-customer-churn | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71040 | 0.79915 |
| 8 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |
| 9 | telco-customer-churn | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70036 | 0.78211 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.00123 | +0.00071 |
| 1 | best_party | 3 | paired | +0.00123 | +0.00071 |
| 1 | cost_aware | 3 | paired | +0.00123 | +0.00071 |
| 1 | diversity_selection | 3 | paired | +0.00207 | +0.00497 |
| 1 | dynamic_selection | 3 | paired | -0.01949 | +0.00071 |
| 1 | equal_weights | 3 | paired | -0.00057 | +0.00639 |
| 1 | exhaustive_selection | 3 | paired | +0.00123 | +0.00071 |
| 1 | forward_selection | 3 | paired | +0.00123 | +0.00071 |
| 1 | learned_weights | 3 | paired | +0.00626 | +0.00923 |
| 1 | stacking | 3 | paired | +0.00270 | +0.00852 |
| 1 | threshold | 3 | paired | -0.00057 | +0.00639 |
| 1 | top_k | 3 | paired | +0.00123 | +0.00071 |
| 2 | backward_elimination | 4 | paired | -0.01957 | -0.00923 |
| 2 | best_party | 4 | paired | -0.03891 | -0.02413 |
| 2 | cost_aware | 4 | paired | -0.03891 | -0.02413 |
| 2 | diversity_selection | 4 | paired | -0.01957 | -0.00923 |
| 2 | dynamic_selection | 4 | paired | -0.03196 | -0.00639 |
| 2 | equal_weights | 4 | paired | -0.01627 | -0.00355 |
| 2 | exhaustive_selection | 4 | paired | -0.01957 | -0.00923 |
| 2 | forward_selection | 4 | paired | -0.01957 | -0.00923 |
| 2 | learned_weights | 4 | paired | -0.02525 | -0.01136 |
| 2 | stacking | 4 | paired | -0.02304 | -0.00852 |
| 2 | threshold | 4 | paired | -0.01627 | -0.00355 |
| 2 | top_k | 4 | paired | -0.01957 | -0.00923 |
| 5 | – | 8 | paired | +0.01157 | +0.01136 |
| 6 | – | 3 | paired | -0.04295 | -0.03336 |
| 7 | backward_elimination | 8 | paired | +0.00786 | +0.01278 |
| 7 | best_party | 8 | paired | +0.01157 | +0.01136 |
| 7 | cost_aware | 8 | paired | +0.01157 | +0.01136 |
| 7 | diversity_selection | 8 | paired | +0.01241 | +0.01348 |
| 7 | dynamic_selection | 8 | paired | -0.00254 | +0.01278 |
| 7 | equal_weights | 8 | paired | +0.01241 | +0.01348 |
| 7 | exhaustive_selection | 8 | paired | +0.00786 | +0.01278 |
| 7 | forward_selection | 8 | paired | +0.00786 | +0.01278 |
| 7 | learned_weights | 8 | paired | +0.00980 | +0.01278 |
| 7 | stacking | 8 | paired | +0.01108 | +0.01278 |
| 7 | threshold | 8 | paired | +0.01241 | +0.01348 |
| 7 | top_k | 8 | paired | +0.00786 | +0.01278 |
| 9 | – | 4 | paired | -0.04573 | -0.03194 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00870 | -0.00402 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00309 | +0.00426 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00148 | +0.00544 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00170 | +0.00308 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00148 | +0.00544 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00870 | -0.00402 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01800 | +0.00237 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00350 | +0.00142 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02570 | -0.01798 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00306 | +0.00355 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00350 | +0.00142 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00350 | +0.00142 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00350 | +0.00142 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1039 | – | backward_elimination 0.0089, best_party 0.0081, cost_aware 0.0086, diversity_selection 0.0172, dynamic_selection 0.0246, equal_weights 0.0244, exhaustive_selection 0.0078, forward_selection 0.0083, learned_weights 0.0255, stacking 0.0245, threshold 0.0243, top_k 0.0085 | – | – |
| 2 | – | – | 0.1055 | – | backward_elimination 0.0154, best_party 0.0075, cost_aware 0.0075, diversity_selection 0.0153, dynamic_selection 0.0244, equal_weights 0.0232, exhaustive_selection 0.0158, forward_selection 0.0151, learned_weights 0.0233, stacking 0.0237, threshold 0.0229, top_k 0.0146 | – | – |
| 3 | – | – | 0.0879 | 0.0133 | – | – | – |
| 4 | – | – | 0.0900 | 0.0122 | – | – | – |
| 5 | – | – | 0.0043 | 0.0107 | – | – | – |
| 6 | – | – | 0.0041 | 0.0112 | – | – | – |
| 7 | – | – | 0.0997 | – | backward_elimination 0.0159, best_party 0.0078, cost_aware 0.0085, diversity_selection 0.0256, dynamic_selection 0.0231, equal_weights 0.0406, exhaustive_selection 0.0159, forward_selection 0.0155, learned_weights 0.0228, stacking 0.0239, threshold 0.0222, top_k 0.0157 | – | – |
| 8 | – | – | 0.0960 | 0.0124 | – | – | – |
| 9 | – | – | 0.0038 | 0.0103 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
