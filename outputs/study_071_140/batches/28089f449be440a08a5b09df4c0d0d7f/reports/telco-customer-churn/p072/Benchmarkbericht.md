# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68852 | 0.77076 |
| 3 | telco-customer-churn | random_forest | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69383 | 0.77715 |
| 4 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 5 | telco-customer-churn | random_forest | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65856 | 0.73669 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70057 | 0.78495 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70453 | 0.78211 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70057 | 0.78495 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70057 | 0.78495 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67395 | 0.79205 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71389 | 0.80270 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70057 | 0.78495 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70057 | 0.78495 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71384 | 0.80199 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71501 | 0.80057 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71389 | 0.80270 |
| 6 | telco-customer-churn | random_forest | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70057 | 0.78495 |
| 7 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69383 | 0.77715 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69383 | 0.77715 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69383 | 0.77715 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70211 | 0.78992 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65793 | 0.78566 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68314 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69383 | 0.77715 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69383 | 0.77715 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68641 | 0.78424 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69267 | 0.78637 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68314 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69383 | 0.77715 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70947 | 0.79489 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67484 | 0.75373 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70947 | 0.79489 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70947 | 0.79489 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66390 | 0.78708 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69946 | 0.78921 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70947 | 0.79489 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70947 | 0.79489 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70609 | 0.79205 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69674 | 0.79063 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69946 | 0.78921 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70947 | 0.79489 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.02132 | -0.02129 |
| 3 | – | 4 | paired | -0.01621 | -0.01703 |
| 5 | – | 7 | paired | -0.06017 | -0.06388 |
| 6 | backward_elimination | 7 | paired | -0.01817 | -0.01561 |
| 6 | best_party | 7 | paired | -0.01420 | -0.01845 |
| 6 | cost_aware | 7 | paired | -0.01817 | -0.01561 |
| 6 | diversity_selection | 7 | paired | -0.01817 | -0.01561 |
| 6 | dynamic_selection | 7 | paired | -0.04479 | -0.00852 |
| 6 | equal_weights | 7 | paired | -0.00485 | +0.00213 |
| 6 | exhaustive_selection | 7 | paired | -0.01817 | -0.01561 |
| 6 | forward_selection | 7 | paired | -0.01817 | -0.01561 |
| 6 | learned_weights | 7 | paired | -0.00489 | +0.00142 |
| 6 | stacking | 7 | paired | -0.00372 | +0.00000 |
| 6 | threshold | 7 | paired | -0.00485 | +0.00213 |
| 6 | top_k | 7 | paired | -0.01817 | -0.01561 |
| 8 | backward_elimination | 4 | paired | -0.01621 | -0.01703 |
| 8 | best_party | 4 | paired | -0.01621 | -0.01703 |
| 8 | cost_aware | 4 | paired | -0.01621 | -0.01703 |
| 8 | diversity_selection | 4 | paired | -0.00793 | -0.00426 |
| 8 | dynamic_selection | 4 | paired | -0.05211 | -0.00852 |
| 8 | equal_weights | 4 | paired | -0.02690 | -0.00710 |
| 8 | exhaustive_selection | 4 | paired | -0.01621 | -0.01703 |
| 8 | forward_selection | 4 | paired | -0.01621 | -0.01703 |
| 8 | learned_weights | 4 | paired | -0.02363 | -0.00994 |
| 8 | stacking | 4 | paired | -0.01737 | -0.00781 |
| 8 | threshold | 4 | paired | -0.02690 | -0.00710 |
| 8 | top_k | 4 | paired | -0.01621 | -0.01703 |
| 9 | backward_elimination | 1 | paired | -0.00037 | +0.00284 |
| 9 | best_party | 1 | paired | -0.03500 | -0.03833 |
| 9 | cost_aware | 1 | paired | -0.00037 | +0.00284 |
| 9 | diversity_selection | 1 | paired | -0.00037 | +0.00284 |
| 9 | dynamic_selection | 1 | paired | -0.04594 | -0.00497 |
| 9 | equal_weights | 1 | paired | -0.01038 | -0.00284 |
| 9 | exhaustive_selection | 1 | paired | -0.00037 | +0.00284 |
| 9 | forward_selection | 1 | paired | -0.00037 | +0.00284 |
| 9 | learned_weights | 1 | paired | -0.00375 | +0.00000 |
| 9 | stacking | 1 | paired | -0.01310 | -0.00142 |
| 9 | threshold | 1 | paired | -0.01038 | -0.00284 |
| 9 | top_k | 1 | paired | -0.00037 | +0.00284 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01140 | -0.00308 |
| random_forest | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01076 | -0.00284 |
| random_forest | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01158 | -0.00994 |
| random_forest | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01404 | -0.00260 |
| random_forest | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01158 | -0.00994 |
| random_forest | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02180 | -0.02460 |
| random_forest | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01158 | -0.00994 |
| random_forest | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01158 | -0.00994 |
| random_forest | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03257 | -0.03407 |
| random_forest | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00882 | -0.00568 |
| random_forest | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01404 | -0.00260 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04761 | -0.00733 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01158 | -0.00994 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2405 | 0.0222 | – | – | – |
| 2 | – | – | 0.0206 | 0.0189 | – | – | – |
| 3 | – | – | 0.0206 | 0.0184 | – | – | – |
| 4 | – | – | 0.2432 | 0.0242 | – | – | – |
| 5 | – | – | 0.0220 | 0.0198 | – | – | – |
| 6 | – | – | 0.5737 | – | backward_elimination 0.0359, best_party 0.0172, cost_aware 0.0326, diversity_selection 0.0343, dynamic_selection 0.0510, equal_weights 0.0465, exhaustive_selection 0.0319, forward_selection 0.0331, learned_weights 0.0445, stacking 0.0450, threshold 0.0615, top_k 0.0339 | – | – |
| 7 | – | – | 0.2472 | 0.0222 | – | – | – |
| 8 | – | – | 0.5840 | – | backward_elimination 0.0165, best_party 0.0179, cost_aware 0.0190, diversity_selection 0.0343, dynamic_selection 0.0461, equal_weights 0.0491, exhaustive_selection 0.0173, forward_selection 0.0172, learned_weights 0.0462, stacking 0.0442, threshold 0.0438, top_k 0.0162 | – | – |
| 9 | – | – | 0.6762 | – | backward_elimination 0.0334, best_party 0.0174, cost_aware 0.0342, diversity_selection 0.0339, dynamic_selection 0.0506, equal_weights 0.0541, exhaustive_selection 0.0347, forward_selection 0.0327, learned_weights 0.0481, stacking 0.0473, threshold 0.0477, top_k 0.0337 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
