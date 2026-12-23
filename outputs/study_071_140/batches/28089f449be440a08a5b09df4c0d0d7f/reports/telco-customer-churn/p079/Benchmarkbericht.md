# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71129 | 0.78921 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71129 | 0.78921 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71129 | 0.78921 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71129 | 0.78921 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67185 | 0.78353 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69067 | 0.78353 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71129 | 0.78921 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71129 | 0.78921 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69997 | 0.78566 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69676 | 0.78850 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69067 | 0.78353 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71129 | 0.78921 |
| 3 | telco-customer-churn | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69143 | 0.76934 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71197 | 0.78992 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71197 | 0.78992 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71197 | 0.78992 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71197 | 0.78992 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65179 | 0.78211 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69069 | 0.79418 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71197 | 0.78992 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71197 | 0.78992 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70962 | 0.79702 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69522 | 0.79347 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71197 | 0.78992 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71197 | 0.78992 |
| 5 | telco-customer-churn | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71129 | 0.78921 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71604 | 0.79844 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69143 | 0.76934 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69143 | 0.76934 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71604 | 0.79844 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65364 | 0.77999 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67969 | 0.78424 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71604 | 0.79844 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71604 | 0.79844 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70897 | 0.79702 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70633 | 0.79702 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71604 | 0.79844 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71604 | 0.79844 |
| 7 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 8 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 9 | telco-customer-churn | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71197 | 0.78992 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00145 | -0.00284 |
| 2 | best_party | 1 | paired | +0.00145 | -0.00284 |
| 2 | cost_aware | 1 | paired | +0.00145 | -0.00284 |
| 2 | diversity_selection | 1 | paired | +0.00145 | -0.00284 |
| 2 | dynamic_selection | 1 | paired | -0.03799 | -0.00852 |
| 2 | equal_weights | 1 | paired | -0.01916 | -0.00852 |
| 2 | exhaustive_selection | 1 | paired | +0.00145 | -0.00284 |
| 2 | forward_selection | 1 | paired | +0.00145 | -0.00284 |
| 2 | learned_weights | 1 | paired | -0.00986 | -0.00639 |
| 2 | stacking | 1 | paired | -0.01308 | -0.00355 |
| 2 | threshold | 1 | paired | -0.01916 | -0.00852 |
| 2 | top_k | 1 | paired | +0.00145 | -0.00284 |
| 3 | – | 7 | paired | -0.01861 | -0.02484 |
| 4 | backward_elimination | 8 | paired | -0.00677 | -0.01065 |
| 4 | best_party | 8 | paired | -0.00677 | -0.01065 |
| 4 | cost_aware | 8 | paired | -0.00677 | -0.01065 |
| 4 | diversity_selection | 8 | paired | -0.00677 | -0.01065 |
| 4 | dynamic_selection | 8 | paired | -0.06695 | -0.01845 |
| 4 | equal_weights | 8 | paired | -0.02804 | -0.00639 |
| 4 | exhaustive_selection | 8 | paired | -0.00677 | -0.01065 |
| 4 | forward_selection | 8 | paired | -0.00677 | -0.01065 |
| 4 | learned_weights | 8 | paired | -0.00912 | -0.00355 |
| 4 | stacking | 8 | paired | -0.02352 | -0.00710 |
| 4 | threshold | 8 | paired | -0.00677 | -0.01065 |
| 4 | top_k | 8 | paired | -0.00677 | -0.01065 |
| 5 | – | 1 | paired | +0.00145 | -0.00284 |
| 6 | backward_elimination | 7 | paired | +0.00600 | +0.00426 |
| 6 | best_party | 7 | paired | -0.01861 | -0.02484 |
| 6 | cost_aware | 7 | paired | -0.01861 | -0.02484 |
| 6 | diversity_selection | 7 | paired | +0.00600 | +0.00426 |
| 6 | dynamic_selection | 7 | paired | -0.05640 | -0.01419 |
| 6 | equal_weights | 7 | paired | -0.03035 | -0.00994 |
| 6 | exhaustive_selection | 7 | paired | +0.00600 | +0.00426 |
| 6 | forward_selection | 7 | paired | +0.00600 | +0.00426 |
| 6 | learned_weights | 7 | paired | -0.00107 | +0.00284 |
| 6 | stacking | 7 | paired | -0.00371 | +0.00284 |
| 6 | threshold | 7 | paired | +0.00600 | +0.00426 |
| 6 | top_k | 7 | paired | +0.00600 | +0.00426 |
| 9 | – | 8 | paired | -0.00677 | -0.01065 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00023 | -0.00308 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00664 | -0.00497 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00798 | -0.01278 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00023 | -0.00308 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00798 | -0.01278 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00668 | -0.00237 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00023 | -0.00308 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00798 | -0.01278 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02585 | -0.00828 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00023 | -0.00308 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01344 | -0.00260 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05378 | -0.01372 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00023 | -0.00308 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2398 | 0.0215 | – | – | – |
| 2 | – | – | 0.6251 | – | backward_elimination 0.0195, best_party 0.0181, cost_aware 0.0182, diversity_selection 0.0177, dynamic_selection 0.0524, equal_weights 0.0526, exhaustive_selection 0.0176, forward_selection 0.0177, learned_weights 0.0525, stacking 0.0523, threshold 0.0523, top_k 0.0178 | – | – |
| 3 | – | – | 0.0216 | 0.0200 | – | – | – |
| 4 | – | – | 0.6869 | – | backward_elimination 0.0183, best_party 0.0180, cost_aware 0.0182, diversity_selection 0.0180, dynamic_selection 0.0560, equal_weights 0.0539, exhaustive_selection 0.0180, forward_selection 0.0181, learned_weights 0.0542, stacking 0.0577, threshold 0.0183, top_k 0.0179 | – | – |
| 5 | – | – | 0.0214 | 0.0205 | – | – | – |
| 6 | – | – | 0.6300 | – | backward_elimination 0.0352, best_party 0.0174, cost_aware 0.0174, diversity_selection 0.0351, dynamic_selection 0.0522, equal_weights 0.0522, exhaustive_selection 0.0351, forward_selection 0.0353, learned_weights 0.0526, stacking 0.0519, threshold 0.0349, top_k 0.0350 | – | – |
| 7 | – | – | 0.2410 | 0.0230 | – | – | – |
| 8 | – | – | 0.2345 | 0.0217 | – | – | – |
| 9 | – | – | 0.0215 | 0.0206 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
