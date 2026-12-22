# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67011 | 0.76508 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70636 | 0.78779 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70636 | 0.78779 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70636 | 0.78779 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69942 | 0.78779 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68147 | 0.79986 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70073 | 0.79915 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70636 | 0.78779 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70636 | 0.78779 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70499 | 0.79986 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.71877 | 0.80696 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70073 | 0.79915 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70636 | 0.78779 |
| 4 | telco-customer-churn | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70636 | 0.78779 |
| 5 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 6 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69466 | 0.78992 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69333 | 0.77999 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69333 | 0.77999 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69466 | 0.78992 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66614 | 0.78850 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69466 | 0.78992 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69466 | 0.78992 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69466 | 0.78992 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70017 | 0.79276 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70148 | 0.79063 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69466 | 0.78992 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69466 | 0.78992 |
| 8 | telco-customer-churn | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66597 | 0.76366 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68540 | 0.77573 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68540 | 0.77573 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68540 | 0.77573 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68701 | 0.79276 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.59186 | 0.77005 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63326 | 0.77502 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68540 | 0.77573 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68540 | 0.77573 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68453 | 0.79347 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69296 | 0.79418 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68701 | 0.79276 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.68540 | 0.77573 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.03973 | -0.02697 |
| 3 | backward_elimination | 6 | paired | -0.01238 | -0.01278 |
| 3 | best_party | 6 | paired | -0.01238 | -0.01278 |
| 3 | cost_aware | 6 | paired | -0.01238 | -0.01278 |
| 3 | diversity_selection | 6 | paired | -0.01932 | -0.01278 |
| 3 | dynamic_selection | 6 | paired | -0.03727 | -0.00071 |
| 3 | equal_weights | 6 | paired | -0.01800 | -0.00142 |
| 3 | exhaustive_selection | 6 | paired | -0.01238 | -0.01278 |
| 3 | forward_selection | 6 | paired | -0.01238 | -0.01278 |
| 3 | learned_weights | 6 | paired | -0.01374 | -0.00071 |
| 3 | stacking | 6 | paired | +0.00003 | +0.00639 |
| 3 | threshold | 6 | paired | -0.01800 | -0.00142 |
| 3 | top_k | 6 | paired | -0.01238 | -0.01278 |
| 4 | – | 6 | paired | -0.01238 | -0.01278 |
| 7 | backward_elimination | 1 | paired | -0.01518 | -0.00213 |
| 7 | best_party | 1 | paired | -0.01651 | -0.01207 |
| 7 | cost_aware | 1 | paired | -0.01651 | -0.01207 |
| 7 | diversity_selection | 1 | paired | -0.01518 | -0.00213 |
| 7 | dynamic_selection | 1 | paired | -0.04369 | -0.00355 |
| 7 | equal_weights | 1 | paired | -0.01518 | -0.00213 |
| 7 | exhaustive_selection | 1 | paired | -0.01518 | -0.00213 |
| 7 | forward_selection | 1 | paired | -0.01518 | -0.00213 |
| 7 | learned_weights | 1 | paired | -0.00967 | +0.00071 |
| 7 | stacking | 1 | paired | -0.00836 | -0.00142 |
| 7 | threshold | 1 | paired | -0.01518 | -0.00213 |
| 7 | top_k | 1 | paired | -0.01518 | -0.00213 |
| 8 | – | 5 | paired | -0.04408 | -0.03052 |
| 9 | backward_elimination | 5 | paired | -0.02464 | -0.01845 |
| 9 | best_party | 5 | paired | -0.02464 | -0.01845 |
| 9 | cost_aware | 5 | paired | -0.02464 | -0.01845 |
| 9 | diversity_selection | 5 | paired | -0.02303 | -0.00142 |
| 9 | dynamic_selection | 5 | paired | -0.11818 | -0.02413 |
| 9 | equal_weights | 5 | paired | -0.07678 | -0.01916 |
| 9 | exhaustive_selection | 5 | paired | -0.02464 | -0.01845 |
| 9 | forward_selection | 5 | paired | -0.02464 | -0.01845 |
| 9 | learned_weights | 5 | paired | -0.02551 | -0.00071 |
| 9 | stacking | 5 | paired | -0.01708 | +0.00000 |
| 9 | threshold | 5 | paired | -0.02303 | -0.00142 |
| 9 | top_k | 5 | paired | -0.02464 | -0.01845 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01740 | -0.01112 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01631 | -0.00024 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01740 | -0.01112 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06638 | -0.00946 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01784 | -0.01443 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01917 | -0.00544 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00847 | +0.00166 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01784 | -0.01443 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03665 | -0.00757 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03206 | -0.02342 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01740 | -0.01112 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01874 | -0.00166 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01740 | -0.01112 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2295 | 0.0217 | – | – | – |
| 2 | – | – | 0.0108 | 0.0142 | – | – | – |
| 3 | – | – | 0.5650 | – | backward_elimination 0.0168, best_party 0.0162, cost_aware 0.0161, diversity_selection 0.0312, dynamic_selection 0.0423, equal_weights 0.0423, exhaustive_selection 0.0160, forward_selection 0.0157, learned_weights 0.0434, stacking 0.0430, threshold 0.0418, top_k 0.0159 | – | – |
| 4 | – | – | 0.0189 | 0.0177 | – | – | – |
| 5 | – | – | 0.2515 | 0.0242 | – | – | – |
| 6 | – | – | 0.2380 | 0.0216 | – | – | – |
| 7 | – | – | 0.5669 | – | backward_elimination 0.0433, best_party 0.0157, cost_aware 0.0156, diversity_selection 0.0499, dynamic_selection 0.0514, equal_weights 0.0479, exhaustive_selection 0.0484, forward_selection 0.0486, learned_weights 0.0469, stacking 0.0446, threshold 0.0462, top_k 0.0447 | – | – |
| 8 | – | – | 0.0121 | 0.0155 | – | – | – |
| 9 | – | – | 0.6171 | – | backward_elimination 0.0150, best_party 0.0154, cost_aware 0.0162, diversity_selection 0.0288, dynamic_selection 0.0440, equal_weights 0.0454, exhaustive_selection 0.0158, forward_selection 0.0165, learned_weights 0.0432, stacking 0.0459, threshold 0.0307, top_k 0.0155 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
