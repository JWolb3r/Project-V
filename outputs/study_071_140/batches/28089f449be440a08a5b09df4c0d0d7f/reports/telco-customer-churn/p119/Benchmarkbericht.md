# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71865 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71865 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71865 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71865 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70430 | 0.79773 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59749 | 0.77360 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64177 | 0.78566 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71865 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71865 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72093 | 0.80341 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72604 | 0.80554 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70430 | 0.79773 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71865 | 0.79986 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73041 | 0.80199 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73041 | 0.80199 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73041 | 0.80199 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73041 | 0.80199 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.57046 | 0.76082 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61456 | 0.77147 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73041 | 0.80199 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73041 | 0.80199 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72150 | 0.79915 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72103 | 0.79986 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73041 | 0.80199 |
| 4 | telco-customer-churn | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73041 | 0.80199 |
| 5 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 6 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72346 | 0.80057 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72346 | 0.80057 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72346 | 0.80057 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72346 | 0.80057 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58491 | 0.77005 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60168 | 0.77076 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72346 | 0.80057 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72346 | 0.80057 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71690 | 0.80057 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71142 | 0.79560 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67534 | 0.78637 |
| 7 | telco-customer-churn | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72346 | 0.80057 |
| 8 | telco-customer-churn | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72346 | 0.80057 |
| 9 | telco-customer-churn | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73041 | 0.80199 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.02307 | -0.01348 |
| 3 | backward_elimination | 5 | paired | -0.02307 | -0.01348 |
| 3 | best_party | 5 | paired | -0.02307 | -0.01348 |
| 3 | cost_aware | 5 | paired | -0.02307 | -0.01348 |
| 3 | diversity_selection | 5 | paired | -0.03741 | -0.01561 |
| 3 | dynamic_selection | 5 | paired | -0.14423 | -0.03974 |
| 3 | equal_weights | 5 | paired | -0.09995 | -0.02768 |
| 3 | exhaustive_selection | 5 | paired | -0.02307 | -0.01348 |
| 3 | forward_selection | 5 | paired | -0.02307 | -0.01348 |
| 3 | learned_weights | 5 | paired | -0.02079 | -0.00994 |
| 3 | stacking | 5 | paired | -0.01568 | -0.00781 |
| 3 | threshold | 5 | paired | -0.03741 | -0.01561 |
| 3 | top_k | 5 | paired | -0.02307 | -0.01348 |
| 4 | backward_elimination | 6 | paired | -0.00877 | -0.00568 |
| 4 | best_party | 6 | paired | -0.00877 | -0.00568 |
| 4 | cost_aware | 6 | paired | -0.00877 | -0.00568 |
| 4 | diversity_selection | 6 | paired | -0.00877 | -0.00568 |
| 4 | dynamic_selection | 6 | paired | -0.16872 | -0.04684 |
| 4 | equal_weights | 6 | paired | -0.12462 | -0.03620 |
| 4 | exhaustive_selection | 6 | paired | -0.00877 | -0.00568 |
| 4 | forward_selection | 6 | paired | -0.00877 | -0.00568 |
| 4 | learned_weights | 6 | paired | -0.01768 | -0.00852 |
| 4 | stacking | 6 | paired | -0.01816 | -0.00781 |
| 4 | threshold | 6 | paired | -0.00877 | -0.00568 |
| 4 | top_k | 6 | paired | -0.00877 | -0.00568 |
| 7 | backward_elimination | 2 | paired | +0.00127 | +0.00071 |
| 7 | best_party | 2 | paired | +0.00127 | +0.00071 |
| 7 | cost_aware | 2 | paired | +0.00127 | +0.00071 |
| 7 | diversity_selection | 2 | paired | +0.00127 | +0.00071 |
| 7 | dynamic_selection | 2 | paired | -0.13728 | -0.02981 |
| 7 | equal_weights | 2 | paired | -0.12051 | -0.02910 |
| 7 | exhaustive_selection | 2 | paired | +0.00127 | +0.00071 |
| 7 | forward_selection | 2 | paired | +0.00127 | +0.00071 |
| 7 | learned_weights | 2 | paired | -0.00530 | +0.00071 |
| 7 | stacking | 2 | paired | -0.01077 | -0.00426 |
| 7 | threshold | 2 | paired | -0.04685 | -0.01348 |
| 7 | top_k | 2 | paired | +0.00127 | +0.00071 |
| 8 | – | 2 | paired | +0.00127 | +0.00071 |
| 9 | – | 6 | paired | -0.00877 | -0.00568 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01019 | -0.00615 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01459 | -0.00591 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01019 | -0.00615 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01019 | -0.00615 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01019 | -0.00615 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01497 | -0.00686 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01019 | -0.00615 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.15008 | -0.03880 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01019 | -0.00615 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01019 | -0.00615 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01487 | -0.00662 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.11503 | -0.03099 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03101 | -0.01159 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0026 | 0.0076 | – | – | – |
| 2 | – | – | 0.0569 | 0.0109 | – | – | – |
| 3 | – | – | 0.1091 | – | backward_elimination 0.0071, best_party 0.0056, cost_aware 0.0055, diversity_selection 0.0110, dynamic_selection 0.0257, equal_weights 0.0257, exhaustive_selection 0.0058, forward_selection 0.0056, learned_weights 0.0254, stacking 0.0247, threshold 0.0104, top_k 0.0053 | – | – |
| 4 | – | – | 0.1067 | – | backward_elimination 0.0053, best_party 0.0050, cost_aware 0.0057, diversity_selection 0.0051, dynamic_selection 0.0251, equal_weights 0.0240, exhaustive_selection 0.0052, forward_selection 0.0049, learned_weights 0.0235, stacking 0.0241, threshold 0.0055, top_k 0.0050 | – | – |
| 5 | – | – | 0.0571 | 0.0112 | – | – | – |
| 6 | – | – | 0.0562 | 0.0118 | – | – | – |
| 7 | – | – | 0.1030 | – | backward_elimination 0.0055, best_party 0.0051, cost_aware 0.0054, diversity_selection 0.0051, dynamic_selection 0.0262, equal_weights 0.0252, exhaustive_selection 0.0058, forward_selection 0.0053, learned_weights 0.0262, stacking 0.0296, threshold 0.0258, top_k 0.0057 | – | – |
| 8 | – | – | 0.0024 | 0.0068 | – | – | – |
| 9 | – | – | 0.0023 | 0.0065 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
