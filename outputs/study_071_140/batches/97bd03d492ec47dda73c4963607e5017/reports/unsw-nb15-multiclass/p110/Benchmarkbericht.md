# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32108 | 0.70973 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32108 | 0.70973 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32108 | 0.70973 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32108 | 0.70973 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.30277 | 0.68979 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26041 | 0.62623 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.27355 | 0.63797 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32108 | 0.70973 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32108 | 0.70973 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32108 | 0.70973 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33844 | 0.72998 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32108 | 0.70973 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32108 | 0.70973 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31643 | 0.71181 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31643 | 0.71181 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31643 | 0.71181 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31643 | 0.71181 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31643 | 0.71181 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26001 | 0.63876 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26861 | 0.64405 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31643 | 0.71181 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31643 | 0.71181 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31647 | 0.71207 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35046 | 0.72381 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31643 | 0.71181 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31643 | 0.71181 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 6 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31745 | 0.69455 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31745 | 0.69455 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31745 | 0.69455 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31745 | 0.69455 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.29984 | 0.68248 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.27056 | 0.64034 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26623 | 0.62865 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31745 | 0.69455 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31745 | 0.69455 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31745 | 0.69457 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33537 | 0.72458 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31745 | 0.69455 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31745 | 0.69455 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.01933 | +0.00201 |
| 2 | backward_elimination | 6 | paired | -0.01933 | +0.00201 |
| 2 | best_party | 6 | paired | -0.01933 | +0.00201 |
| 2 | cost_aware | 6 | paired | -0.01933 | +0.00201 |
| 2 | diversity_selection | 6 | paired | -0.03764 | -0.01793 |
| 2 | dynamic_selection | 6 | paired | -0.08001 | -0.08149 |
| 2 | equal_weights | 6 | paired | -0.06686 | -0.06975 |
| 2 | exhaustive_selection | 6 | paired | -0.01933 | +0.00201 |
| 2 | forward_selection | 6 | paired | -0.01933 | +0.00201 |
| 2 | learned_weights | 6 | paired | -0.01933 | +0.00201 |
| 2 | stacking | 6 | paired | -0.00197 | +0.02226 |
| 2 | threshold | 6 | paired | -0.01933 | +0.00201 |
| 2 | top_k | 6 | paired | -0.01933 | +0.00201 |
| 3 | – | 5 | paired | -0.02286 | +0.00244 |
| 4 | backward_elimination | 5 | paired | -0.02286 | +0.00244 |
| 4 | best_party | 5 | paired | -0.02286 | +0.00244 |
| 4 | cost_aware | 5 | paired | -0.02286 | +0.00244 |
| 4 | diversity_selection | 5 | paired | -0.02286 | +0.00244 |
| 4 | dynamic_selection | 5 | paired | -0.07928 | -0.07061 |
| 4 | equal_weights | 5 | paired | -0.07068 | -0.06531 |
| 4 | exhaustive_selection | 5 | paired | -0.02286 | +0.00244 |
| 4 | forward_selection | 5 | paired | -0.02286 | +0.00244 |
| 4 | learned_weights | 5 | paired | -0.02282 | +0.00270 |
| 4 | stacking | 5 | paired | +0.01117 | +0.01444 |
| 4 | threshold | 5 | paired | -0.02286 | +0.00244 |
| 4 | top_k | 5 | paired | -0.02286 | +0.00244 |
| 7 | – | 8 | paired | -0.02277 | -0.01342 |
| 9 | backward_elimination | 8 | paired | -0.02277 | -0.01342 |
| 9 | best_party | 8 | paired | -0.02277 | -0.01342 |
| 9 | cost_aware | 8 | paired | -0.02277 | -0.01342 |
| 9 | diversity_selection | 8 | paired | -0.04037 | -0.02549 |
| 9 | dynamic_selection | 8 | paired | -0.06966 | -0.06763 |
| 9 | equal_weights | 8 | paired | -0.07398 | -0.07932 |
| 9 | exhaustive_selection | 8 | paired | -0.02277 | -0.01342 |
| 9 | forward_selection | 8 | paired | -0.02277 | -0.01342 |
| 9 | learned_weights | 8 | paired | -0.02277 | -0.01340 |
| 9 | stacking | 8 | paired | -0.00485 | +0.01661 |
| 9 | threshold | 8 | paired | -0.02277 | -0.01342 |
| 9 | top_k | 8 | paired | -0.02277 | -0.01342 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02165 | -0.00299 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02164 | -0.00290 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02165 | -0.00299 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02165 | -0.00299 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02165 | -0.00299 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00145 | +0.01777 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02165 | -0.00299 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03362 | -0.01366 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02165 | -0.00299 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02165 | -0.00299 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02165 | -0.00299 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.07631 | -0.07325 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.07051 | -0.07146 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0167 | 0.6132 | – | – | – |
| 2 | – | – | 34.8776 | – | backward_elimination 0.5131, best_party 0.4755, cost_aware 0.4277, diversity_selection 0.6648, dynamic_selection 0.8881, equal_weights 0.8783, exhaustive_selection 0.4212, forward_selection 0.4135, learned_weights 0.8322, stacking 0.8384, threshold 0.4152, top_k 0.4159 | – | – |
| 3 | – | – | 0.0158 | 0.5023 | – | – | – |
| 4 | – | – | 46.3613 | – | backward_elimination 0.4352, best_party 0.4140, cost_aware 0.4334, diversity_selection 0.4310, dynamic_selection 0.8837, equal_weights 0.8411, exhaustive_selection 0.4316, forward_selection 0.4292, learned_weights 0.9513, stacking 1.0540, threshold 0.5522, top_k 0.5568 | – | – |
| 5 | – | – | 171.9013 | 0.6422 | – | – | – |
| 6 | – | – | 138.4121 | 0.5958 | – | – | – |
| 7 | – | – | 0.0130 | 0.5131 | – | – | – |
| 8 | – | – | 97.1389 | 0.5767 | – | – | – |
| 9 | – | – | 31.2439 | – | backward_elimination 0.4961, best_party 0.4876, cost_aware 0.4295, diversity_selection 0.6174, dynamic_selection 0.8692, equal_weights 0.8599, exhaustive_selection 0.4207, forward_selection 0.4082, learned_weights 0.8020, stacking 0.8758, threshold 0.4188, top_k 0.4285 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
