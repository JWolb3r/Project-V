# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73219 | 0.80767 |
| 1 | telco-customer-churn | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73219 | 0.80767 |
| 1 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73219 | 0.80767 |
| 1 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73219 | 0.80767 |
| 1 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.67626 | 0.79631 |
| 1 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73075 | 0.81263 |
| 1 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73219 | 0.80767 |
| 1 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73219 | 0.80767 |
| 1 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72745 | 0.80696 |
| 1 | telco-customer-churn | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73618 | 0.81334 |
| 1 | telco-customer-churn | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73075 | 0.81263 |
| 1 | telco-customer-churn | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73219 | 0.80767 |
| 2 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72670 | 0.80270 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72727 | 0.80270 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72727 | 0.80270 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72670 | 0.80270 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70292 | 0.79631 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72670 | 0.80270 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72670 | 0.80270 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72670 | 0.80270 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72670 | 0.80270 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72510 | 0.80341 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72670 | 0.80270 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72670 | 0.80270 |
| 4 | telco-customer-churn | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71311 | 0.79418 |
| 5 | telco-customer-churn | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69604 | 0.79063 |
| 6 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 7 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 8 | telco-customer-churn | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70961 | 0.78992 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71535 | 0.79773 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71016 | 0.79560 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71016 | 0.79560 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71535 | 0.79773 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70500 | 0.79915 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71535 | 0.79773 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71535 | 0.79773 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71535 | 0.79773 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71934 | 0.80057 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71673 | 0.79915 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71535 | 0.79773 |
| 9 | telco-customer-churn | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71535 | 0.79773 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.00953 | -0.00568 |
| 1 | best_party | 6 | paired | -0.00953 | -0.00568 |
| 1 | cost_aware | 6 | paired | -0.00953 | -0.00568 |
| 1 | diversity_selection | 6 | paired | -0.00953 | -0.00568 |
| 1 | dynamic_selection | 6 | paired | -0.06545 | -0.01703 |
| 1 | equal_weights | 6 | paired | -0.01096 | -0.00071 |
| 1 | exhaustive_selection | 6 | paired | -0.00953 | -0.00568 |
| 1 | forward_selection | 6 | paired | -0.00953 | -0.00568 |
| 1 | learned_weights | 6 | paired | -0.01426 | -0.00639 |
| 1 | stacking | 6 | paired | -0.00553 | +0.00000 |
| 1 | threshold | 6 | paired | -0.01096 | -0.00071 |
| 1 | top_k | 6 | paired | -0.00953 | -0.00568 |
| 3 | backward_elimination | 7 | paired | -0.01248 | -0.00497 |
| 3 | best_party | 7 | paired | -0.01192 | -0.00497 |
| 3 | cost_aware | 7 | paired | -0.01192 | -0.00497 |
| 3 | diversity_selection | 7 | paired | -0.01248 | -0.00497 |
| 3 | dynamic_selection | 7 | paired | -0.03626 | -0.01136 |
| 3 | equal_weights | 7 | paired | -0.01248 | -0.00497 |
| 3 | exhaustive_selection | 7 | paired | -0.01248 | -0.00497 |
| 3 | forward_selection | 7 | paired | -0.01248 | -0.00497 |
| 3 | learned_weights | 7 | paired | -0.01248 | -0.00497 |
| 3 | stacking | 7 | paired | -0.01408 | -0.00426 |
| 3 | threshold | 7 | paired | -0.01248 | -0.00497 |
| 3 | top_k | 7 | paired | -0.01248 | -0.00497 |
| 4 | – | 7 | paired | -0.02607 | -0.01348 |
| 5 | – | 6 | paired | -0.04567 | -0.02271 |
| 8 | – | 2 | paired | -0.01259 | -0.00994 |
| 9 | backward_elimination | 2 | paired | -0.00684 | -0.00213 |
| 9 | best_party | 2 | paired | -0.01203 | -0.00426 |
| 9 | cost_aware | 2 | paired | -0.01203 | -0.00426 |
| 9 | diversity_selection | 2 | paired | -0.00684 | -0.00213 |
| 9 | dynamic_selection | 2 | paired | -0.01720 | -0.00071 |
| 9 | equal_weights | 2 | paired | -0.00684 | -0.00213 |
| 9 | exhaustive_selection | 2 | paired | -0.00684 | -0.00213 |
| 9 | forward_selection | 2 | paired | -0.00684 | -0.00213 |
| 9 | learned_weights | 2 | paired | -0.00285 | +0.00071 |
| 9 | stacking | 2 | paired | -0.00546 | -0.00071 |
| 9 | threshold | 2 | paired | -0.00684 | -0.00213 |
| 9 | top_k | 2 | paired | -0.00684 | -0.00213 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00986 | -0.00355 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01009 | -0.00260 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02811 | -0.01538 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00962 | -0.00426 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01009 | -0.00260 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00836 | -0.00166 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00962 | -0.00426 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03964 | -0.00970 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00962 | -0.00426 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01116 | -0.00497 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00962 | -0.00426 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00962 | -0.00426 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01116 | -0.00497 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0491 | – | backward_elimination 0.0082, best_party 0.0065, cost_aware 0.0061, diversity_selection 0.0058, dynamic_selection 0.0124, equal_weights 0.0122, exhaustive_selection 0.0062, forward_selection 0.0056, learned_weights 0.0122, stacking 0.0127, threshold 0.0122, top_k 0.0058 | – | – |
| 2 | – | – | 0.0593 | 0.0112 | – | – | – |
| 3 | – | – | 0.0506 | – | backward_elimination 0.0123, best_party 0.0059, cost_aware 0.0060, diversity_selection 0.0115, dynamic_selection 0.0119, equal_weights 0.0117, exhaustive_selection 0.0119, forward_selection 0.0119, learned_weights 0.0114, stacking 0.0112, threshold 0.0117, top_k 0.0121 | – | – |
| 4 | – | – | 0.0027 | 0.0083 | – | – | – |
| 5 | – | – | 0.0029 | 0.0090 | – | – | – |
| 6 | – | – | 0.0676 | 0.0137 | – | – | – |
| 7 | – | – | 0.0799 | 0.0123 | – | – | – |
| 8 | – | – | 0.0028 | 0.0083 | – | – | – |
| 9 | – | – | 0.0461 | – | backward_elimination 0.0120, best_party 0.0063, cost_aware 0.0058, diversity_selection 0.0111, dynamic_selection 0.0114, equal_weights 0.0112, exhaustive_selection 0.0117, forward_selection 0.0117, learned_weights 0.0120, stacking 0.0123, threshold 0.0119, top_k 0.0116 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
