# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.18790 | 0.52430 |
| 2 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 3 | forest-cover-type | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.19450 | 0.53499 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24225 | 0.61038 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27465 | 0.64454 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27465 | 0.64454 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.28260 | 0.64118 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27710 | 0.64194 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24225 | 0.61038 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.28260 | 0.64118 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.28260 | 0.64118 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27465 | 0.64454 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49593 | 0.70173 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27465 | 0.64454 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.28260 | 0.64118 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.29559 | 0.65990 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.28646 | 0.65531 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.28646 | 0.65531 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.29559 | 0.65990 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27883 | 0.64408 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24511 | 0.61477 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.29559 | 0.65990 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.29559 | 0.65990 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.28646 | 0.65531 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50713 | 0.71101 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.28646 | 0.65531 |
| 5 | forest-cover-type | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.29559 | 0.65990 |
| 6 | forest-cover-type | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.20746 | 0.54042 |
| 7 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 8 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27308 | 0.65138 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27308 | 0.65138 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27308 | 0.65138 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27011 | 0.61951 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.26767 | 0.63162 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24331 | 0.61634 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27308 | 0.65138 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27308 | 0.65138 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27315 | 0.65142 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49922 | 0.70231 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.26235 | 0.62330 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27308 | 0.65138 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.30685 | -0.19061 |
| 3 | – | 7 | paired | -0.30652 | -0.17716 |
| 4 | backward_elimination | 2 | paired | -0.25487 | -0.10384 |
| 4 | best_party | 2 | paired | -0.22247 | -0.06967 |
| 4 | cost_aware | 2 | paired | -0.22247 | -0.06967 |
| 4 | diversity_selection | 2 | paired | -0.21452 | -0.07304 |
| 4 | dynamic_selection | 2 | paired | -0.22002 | -0.07228 |
| 4 | equal_weights | 2 | paired | -0.25487 | -0.10384 |
| 4 | exhaustive_selection | 2 | paired | -0.21452 | -0.07304 |
| 4 | forward_selection | 2 | paired | -0.21452 | -0.07304 |
| 4 | learned_weights | 2 | paired | -0.22247 | -0.06967 |
| 4 | stacking | 2 | paired | -0.00119 | -0.01249 |
| 4 | threshold | 2 | paired | -0.22247 | -0.06967 |
| 4 | top_k | 2 | paired | -0.21452 | -0.07304 |
| 5 | backward_elimination | 7 | paired | -0.20543 | -0.05226 |
| 5 | best_party | 7 | paired | -0.21456 | -0.05685 |
| 5 | cost_aware | 7 | paired | -0.21456 | -0.05685 |
| 5 | diversity_selection | 7 | paired | -0.20543 | -0.05226 |
| 5 | dynamic_selection | 7 | paired | -0.22219 | -0.06808 |
| 5 | equal_weights | 7 | paired | -0.25591 | -0.09739 |
| 5 | exhaustive_selection | 7 | paired | -0.20543 | -0.05226 |
| 5 | forward_selection | 7 | paired | -0.20543 | -0.05226 |
| 5 | learned_weights | 7 | paired | -0.21456 | -0.05685 |
| 5 | stacking | 7 | paired | +0.00611 | -0.00115 |
| 5 | threshold | 7 | paired | -0.21456 | -0.05685 |
| 5 | top_k | 7 | paired | -0.20543 | -0.05226 |
| 6 | – | 2 | paired | -0.28966 | -0.17379 |
| 9 | backward_elimination | 8 | paired | -0.22166 | -0.06354 |
| 9 | best_party | 8 | paired | -0.22166 | -0.06354 |
| 9 | cost_aware | 8 | paired | -0.22166 | -0.06354 |
| 9 | diversity_selection | 8 | paired | -0.22463 | -0.09540 |
| 9 | dynamic_selection | 8 | paired | -0.22707 | -0.08329 |
| 9 | equal_weights | 8 | paired | -0.25143 | -0.09857 |
| 9 | exhaustive_selection | 8 | paired | -0.22166 | -0.06354 |
| 9 | forward_selection | 8 | paired | -0.22166 | -0.06354 |
| 9 | learned_weights | 8 | paired | -0.22159 | -0.06349 |
| 9 | stacking | 8 | paired | +0.00448 | -0.01261 |
| 9 | threshold | 8 | paired | -0.23239 | -0.09162 |
| 9 | top_k | 8 | paired | -0.22166 | -0.06354 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.25407 | -0.09993 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.22309 | -0.07455 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.22732 | -0.07321 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00313 | -0.00875 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21387 | -0.06294 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21956 | -0.06335 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21956 | -0.06335 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21954 | -0.06334 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21486 | -0.07357 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.30101 | -0.18052 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21387 | -0.06294 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21387 | -0.06294 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.22314 | -0.07271 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0463 | 0.1980 | – | – | – |
| 2 | – | – | 121.8945 | 0.2657 | – | – | – |
| 3 | – | – | 0.0506 | 0.1900 | – | – | – |
| 4 | – | – | 27.5229 | – | backward_elimination 0.4580, best_party 0.0997, cost_aware 0.0855, diversity_selection 0.1751, dynamic_selection 0.4059, equal_weights 0.4194, exhaustive_selection 0.1608, forward_selection 0.1824, learned_weights 0.4383, stacking 0.4392, threshold 0.0962, top_k 0.1840 | – | – |
| 5 | – | – | 28.6721 | – | backward_elimination 0.1901, best_party 0.0860, cost_aware 0.0855, diversity_selection 0.2181, dynamic_selection 0.6040, equal_weights 0.5533, exhaustive_selection 0.2379, forward_selection 0.2252, learned_weights 0.5899, stacking 0.5519, threshold 0.1087, top_k 0.2025 | – | – |
| 6 | – | – | 0.0291 | 0.1751 | – | – | – |
| 7 | – | – | 129.9655 | 0.2659 | – | – | – |
| 8 | – | – | 129.9442 | 0.2061 | – | – | – |
| 9 | – | – | 27.4138 | – | backward_elimination 0.1118, best_party 0.1004, cost_aware 0.1062, diversity_selection 0.2201, dynamic_selection 0.5272, equal_weights 0.4925, exhaustive_selection 0.1041, forward_selection 0.1167, learned_weights 0.5217, stacking 0.5030, threshold 0.2908, top_k 0.0995 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
