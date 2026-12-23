# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61772 | 0.89130 |
| 2 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 3 | bank-marketing | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61563 | 0.89207 |
| 3 | bank-marketing | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61563 | 0.89207 |
| 3 | bank-marketing | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61563 | 0.89207 |
| 3 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61563 | 0.89207 |
| 3 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.46987 | 0.88300 |
| 3 | bank-marketing | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.46991 | 0.88311 |
| 3 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61563 | 0.89207 |
| 3 | bank-marketing | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61563 | 0.89207 |
| 3 | bank-marketing | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60776 | 0.89163 |
| 3 | bank-marketing | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61955 | 0.89196 |
| 3 | bank-marketing | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61563 | 0.89207 |
| 3 | bank-marketing | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61563 | 0.89207 |
| 4 | bank-marketing | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61772 | 0.89130 |
| 4 | bank-marketing | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61772 | 0.89130 |
| 4 | bank-marketing | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61772 | 0.89130 |
| 4 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61772 | 0.89130 |
| 4 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.46991 | 0.88311 |
| 4 | bank-marketing | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.46991 | 0.88311 |
| 4 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61772 | 0.89130 |
| 4 | bank-marketing | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61772 | 0.89130 |
| 4 | bank-marketing | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61273 | 0.89097 |
| 4 | bank-marketing | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61313 | 0.89130 |
| 4 | bank-marketing | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61772 | 0.89130 |
| 4 | bank-marketing | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61772 | 0.89130 |
| 5 | bank-marketing | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61563 | 0.89207 |
| 6 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 7 | bank-marketing | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61560 | 0.89163 |
| 7 | bank-marketing | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61560 | 0.89163 |
| 7 | bank-marketing | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61560 | 0.89163 |
| 7 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61560 | 0.89163 |
| 7 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.46893 | 0.88300 |
| 7 | bank-marketing | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47088 | 0.88322 |
| 7 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61560 | 0.89163 |
| 7 | bank-marketing | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61560 | 0.89163 |
| 7 | bank-marketing | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61106 | 0.89130 |
| 7 | bank-marketing | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61131 | 0.89108 |
| 7 | bank-marketing | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61560 | 0.89163 |
| 7 | bank-marketing | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61560 | 0.89163 |
| 8 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |
| 9 | bank-marketing | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61560 | 0.89163 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | +0.00023 | -0.00022 |
| 3 | backward_elimination | 8 | paired | -0.00712 | +0.00111 |
| 3 | best_party | 8 | paired | -0.00712 | +0.00111 |
| 3 | cost_aware | 8 | paired | -0.00712 | +0.00111 |
| 3 | diversity_selection | 8 | paired | -0.00712 | +0.00111 |
| 3 | dynamic_selection | 8 | paired | -0.15288 | -0.00796 |
| 3 | equal_weights | 8 | paired | -0.15284 | -0.00785 |
| 3 | exhaustive_selection | 8 | paired | -0.00712 | +0.00111 |
| 3 | forward_selection | 8 | paired | -0.00712 | +0.00111 |
| 3 | learned_weights | 8 | paired | -0.01499 | +0.00066 |
| 3 | stacking | 8 | paired | -0.00320 | +0.00100 |
| 3 | threshold | 8 | paired | -0.00712 | +0.00111 |
| 3 | top_k | 8 | paired | -0.00712 | +0.00111 |
| 4 | backward_elimination | 2 | paired | +0.00023 | -0.00022 |
| 4 | best_party | 2 | paired | +0.00023 | -0.00022 |
| 4 | cost_aware | 2 | paired | +0.00023 | -0.00022 |
| 4 | diversity_selection | 2 | paired | +0.00023 | -0.00022 |
| 4 | dynamic_selection | 2 | paired | -0.14759 | -0.00840 |
| 4 | equal_weights | 2 | paired | -0.14759 | -0.00840 |
| 4 | exhaustive_selection | 2 | paired | +0.00023 | -0.00022 |
| 4 | forward_selection | 2 | paired | +0.00023 | -0.00022 |
| 4 | learned_weights | 2 | paired | -0.00476 | -0.00055 |
| 4 | stacking | 2 | paired | -0.00436 | -0.00022 |
| 4 | threshold | 2 | paired | +0.00023 | -0.00022 |
| 4 | top_k | 2 | paired | +0.00023 | -0.00022 |
| 5 | – | 8 | paired | -0.00712 | +0.00111 |
| 7 | backward_elimination | 6 | paired | +0.00222 | +0.00055 |
| 7 | best_party | 6 | paired | +0.00222 | +0.00055 |
| 7 | cost_aware | 6 | paired | +0.00222 | +0.00055 |
| 7 | diversity_selection | 6 | paired | +0.00222 | +0.00055 |
| 7 | dynamic_selection | 6 | paired | -0.14444 | -0.00807 |
| 7 | equal_weights | 6 | paired | -0.14250 | -0.00785 |
| 7 | exhaustive_selection | 6 | paired | +0.00222 | +0.00055 |
| 7 | forward_selection | 6 | paired | +0.00222 | +0.00055 |
| 7 | learned_weights | 6 | paired | -0.00232 | +0.00022 |
| 7 | stacking | 6 | paired | -0.00207 | +0.00000 |
| 7 | threshold | 6 | paired | +0.00222 | +0.00055 |
| 7 | top_k | 6 | paired | +0.00222 | +0.00055 |
| 9 | – | 6 | paired | +0.00222 | +0.00055 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00156 | +0.00048 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00321 | +0.00026 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00156 | +0.00048 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00156 | +0.00048 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00156 | +0.00048 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.14764 | -0.00804 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00156 | +0.00048 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00156 | +0.00048 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00156 | +0.00048 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00736 | +0.00011 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00156 | +0.00048 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00156 | +0.00048 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.14830 | -0.00815 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0032 | 0.0151 | – | – | – |
| 2 | – | – | 0.2289 | 0.0226 | – | – | – |
| 3 | – | – | 0.2961 | – | backward_elimination 0.0107, best_party 0.0088, cost_aware 0.0095, diversity_selection 0.0099, dynamic_selection 0.0269, equal_weights 0.0260, exhaustive_selection 0.0091, forward_selection 0.0098, learned_weights 0.0255, stacking 0.0252, threshold 0.0102, top_k 0.0095 | – | – |
| 4 | – | – | 0.3079 | – | backward_elimination 0.0106, best_party 0.0108, cost_aware 0.0100, diversity_selection 0.0102, dynamic_selection 0.0267, equal_weights 0.0257, exhaustive_selection 0.0100, forward_selection 0.0106, learned_weights 0.0256, stacking 0.0249, threshold 0.0104, top_k 0.0095 | – | – |
| 5 | – | – | 0.0031 | 0.0147 | – | – | – |
| 6 | – | – | 0.2210 | 0.0223 | – | – | – |
| 7 | – | – | 0.2948 | – | backward_elimination 0.0124, best_party 0.0113, cost_aware 0.0106, diversity_selection 0.0104, dynamic_selection 0.0254, equal_weights 0.0248, exhaustive_selection 0.0108, forward_selection 0.0122, learned_weights 0.0253, stacking 0.0243, threshold 0.0108, top_k 0.0115 | – | – |
| 8 | – | – | 0.2246 | 0.0217 | – | – | – |
| 9 | – | – | 0.0034 | 0.0179 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
