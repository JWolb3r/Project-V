# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68338 | 0.76721 |
| 3 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 4 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 5 | telco-customer-churn | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68793 | 0.77147 |
| 6 | telco-customer-churn | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70277 | 0.78211 |
| 6 | telco-customer-churn | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70277 | 0.78211 |
| 6 | telco-customer-churn | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70277 | 0.78211 |
| 6 | telco-customer-churn | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70277 | 0.78211 |
| 6 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.65114 | 0.78141 |
| 6 | telco-customer-churn | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68940 | 0.79205 |
| 6 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70277 | 0.78211 |
| 6 | telco-customer-churn | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70277 | 0.78211 |
| 6 | telco-customer-churn | knn | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71234 | 0.79276 |
| 6 | telco-customer-churn | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69529 | 0.79205 |
| 6 | telco-customer-churn | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68940 | 0.79205 |
| 6 | telco-customer-churn | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70277 | 0.78211 |
| 7 | telco-customer-churn | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66251 | 0.75586 |
| 8 | telco-customer-churn | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68338 | 0.76721 |
| 8 | telco-customer-churn | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68338 | 0.76721 |
| 8 | telco-customer-churn | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68338 | 0.76721 |
| 8 | telco-customer-churn | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69328 | 0.78921 |
| 8 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68043 | 0.79347 |
| 8 | telco-customer-churn | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69328 | 0.78921 |
| 8 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68338 | 0.76721 |
| 8 | telco-customer-churn | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68338 | 0.76721 |
| 8 | telco-customer-churn | knn | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69067 | 0.77715 |
| 8 | telco-customer-churn | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69396 | 0.78992 |
| 8 | telco-customer-churn | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69328 | 0.78921 |
| 8 | telco-customer-churn | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68338 | 0.76721 |
| 9 | telco-customer-churn | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68793 | 0.77147 |
| 9 | telco-customer-churn | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68793 | 0.77147 |
| 9 | telco-customer-churn | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68793 | 0.77147 |
| 9 | telco-customer-churn | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68793 | 0.77147 |
| 9 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66047 | 0.78637 |
| 9 | telco-customer-churn | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68534 | 0.78779 |
| 9 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68793 | 0.77147 |
| 9 | telco-customer-churn | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68793 | 0.77147 |
| 9 | telco-customer-churn | knn | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69138 | 0.78070 |
| 9 | telco-customer-churn | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68534 | 0.78779 |
| 9 | telco-customer-churn | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68534 | 0.78779 |
| 9 | telco-customer-churn | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.68793 | 0.77147 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.02506 | -0.01136 |
| 5 | – | 1 | paired | -0.00786 | +0.00710 |
| 6 | backward_elimination | 3 | paired | +0.00081 | +0.00639 |
| 6 | best_party | 3 | paired | +0.00081 | +0.00639 |
| 6 | cost_aware | 3 | paired | +0.00081 | +0.00639 |
| 6 | diversity_selection | 3 | paired | +0.00081 | +0.00639 |
| 6 | dynamic_selection | 3 | paired | -0.05082 | +0.00568 |
| 6 | equal_weights | 3 | paired | -0.01255 | +0.01632 |
| 6 | exhaustive_selection | 3 | paired | +0.00081 | +0.00639 |
| 6 | forward_selection | 3 | paired | +0.00081 | +0.00639 |
| 6 | learned_weights | 3 | paired | +0.01038 | +0.01703 |
| 6 | stacking | 3 | paired | -0.00667 | +0.01632 |
| 6 | threshold | 3 | paired | -0.01255 | +0.01632 |
| 6 | top_k | 3 | paired | +0.00081 | +0.00639 |
| 7 | – | 3 | paired | -0.03944 | -0.01987 |
| 8 | backward_elimination | 4 | paired | -0.02506 | -0.01136 |
| 8 | best_party | 4 | paired | -0.02506 | -0.01136 |
| 8 | cost_aware | 4 | paired | -0.02506 | -0.01136 |
| 8 | diversity_selection | 4 | paired | -0.01517 | +0.01065 |
| 8 | dynamic_selection | 4 | paired | -0.02801 | +0.01490 |
| 8 | equal_weights | 4 | paired | -0.01517 | +0.01065 |
| 8 | exhaustive_selection | 4 | paired | -0.02506 | -0.01136 |
| 8 | forward_selection | 4 | paired | -0.02506 | -0.01136 |
| 8 | learned_weights | 4 | paired | -0.01778 | -0.00142 |
| 8 | stacking | 4 | paired | -0.01449 | +0.01136 |
| 8 | threshold | 4 | paired | -0.01517 | +0.01065 |
| 8 | top_k | 4 | paired | -0.02506 | -0.01136 |
| 9 | backward_elimination | 1 | paired | -0.00786 | +0.00710 |
| 9 | best_party | 1 | paired | -0.00786 | +0.00710 |
| 9 | cost_aware | 1 | paired | -0.00786 | +0.00710 |
| 9 | diversity_selection | 1 | paired | -0.00786 | +0.00710 |
| 9 | dynamic_selection | 1 | paired | -0.03532 | +0.02200 |
| 9 | equal_weights | 1 | paired | -0.01045 | +0.02342 |
| 9 | exhaustive_selection | 1 | paired | -0.00786 | +0.00710 |
| 9 | forward_selection | 1 | paired | -0.00786 | +0.00710 |
| 9 | learned_weights | 1 | paired | -0.00442 | +0.01632 |
| 9 | stacking | 1 | paired | -0.01045 | +0.02342 |
| 9 | threshold | 1 | paired | -0.01045 | +0.02342 |
| 9 | top_k | 1 | paired | -0.00786 | +0.00710 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01272 | +0.01680 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01070 | +0.00071 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01070 | +0.00071 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01070 | +0.00071 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01070 | +0.00071 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00394 | +0.01065 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01054 | +0.01703 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02412 | -0.00804 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03805 | +0.01419 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00740 | +0.00804 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01070 | +0.00071 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01070 | +0.00071 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01272 | +0.01680 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1235 | 0.0772 | – | – | – |
| 2 | – | – | 0.0187 | 0.0670 | – | 24576 | – |
| 3 | – | – | 0.0936 | 0.0791 | – | – | – |
| 4 | – | – | 0.1166 | 0.0797 | – | – | – |
| 5 | – | – | 0.0207 | 0.0546 | – | 28672 | – |
| 6 | – | – | 0.0901 | – | backward_elimination 0.1095, best_party 0.0488, cost_aware 0.0494, diversity_selection 0.0582, dynamic_selection 0.1130, equal_weights 0.1101, exhaustive_selection 0.0534, forward_selection 0.0551, learned_weights 0.0769, stacking 0.0764, threshold 0.0799, top_k 0.0547 | 6467584 | – |
| 7 | – | – | 0.0312 | 0.0555 | – | 126976 | – |
| 8 | – | – | 0.1253 | – | backward_elimination 0.0548, best_party 0.0543, cost_aware 0.0561, diversity_selection 0.1080, dynamic_selection 0.0959, equal_weights 0.0789, exhaustive_selection 0.0571, forward_selection 0.0588, learned_weights 0.1120, stacking 0.1101, threshold 0.0815, top_k 0.0657 | 6180864 | – |
| 9 | – | – | 0.0832 | – | backward_elimination 0.0580, best_party 0.0562, cost_aware 0.0678, diversity_selection 0.0578, dynamic_selection 0.0855, equal_weights 0.1085, exhaustive_selection 0.0600, forward_selection 0.0563, learned_weights 0.0857, stacking 0.0775, threshold 0.0809, top_k 0.0392 | 6754304 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
