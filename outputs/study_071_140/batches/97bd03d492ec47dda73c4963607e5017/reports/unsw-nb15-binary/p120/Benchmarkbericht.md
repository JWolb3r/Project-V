# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86111 | 0.87377 |
| 2 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 3 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85150 | 0.86253 |
| 3 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81989 | 0.83010 |
| 3 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85150 | 0.86253 |
| 3 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85150 | 0.86253 |
| 3 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81323 | 0.82393 |
| 3 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.76142 | 0.76923 |
| 3 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85150 | 0.86253 |
| 3 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85150 | 0.86253 |
| 3 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.82136 | 0.83200 |
| 3 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85516 | 0.86574 |
| 3 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81894 | 0.82922 |
| 3 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81894 | 0.82922 |
| 4 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 5 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 6 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81989 | 0.83010 |
| 7 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86456 | 0.87773 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86111 | 0.87377 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86111 | 0.87377 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86111 | 0.87377 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84668 | 0.85747 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.82524 | 0.83603 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77914 | 0.78780 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86111 | 0.87377 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86111 | 0.87377 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85974 | 0.87219 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86151 | 0.87314 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86111 | 0.87377 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86111 | 0.87377 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86456 | 0.87773 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86456 | 0.87773 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86456 | 0.87773 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84057 | 0.85205 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83335 | 0.84470 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.80938 | 0.81939 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86456 | 0.87773 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86456 | 0.87773 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86449 | 0.87766 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86192 | 0.87471 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86456 | 0.87773 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86456 | 0.87773 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.00473 | -0.00137 |
| 3 | backward_elimination | 2 | paired | -0.01468 | -0.01286 |
| 3 | best_party | 2 | paired | -0.04629 | -0.04529 |
| 3 | cost_aware | 2 | paired | -0.01468 | -0.01286 |
| 3 | diversity_selection | 2 | paired | -0.01468 | -0.01286 |
| 3 | dynamic_selection | 2 | paired | -0.05295 | -0.05146 |
| 3 | equal_weights | 2 | paired | -0.10476 | -0.10616 |
| 3 | exhaustive_selection | 2 | paired | -0.01468 | -0.01286 |
| 3 | forward_selection | 2 | paired | -0.01468 | -0.01286 |
| 3 | learned_weights | 2 | paired | -0.04482 | -0.04339 |
| 3 | stacking | 2 | paired | -0.01102 | -0.00966 |
| 3 | threshold | 2 | paired | -0.04724 | -0.04617 |
| 3 | top_k | 2 | paired | -0.04724 | -0.04617 |
| 6 | – | 2 | paired | -0.04629 | -0.04529 |
| 7 | – | 4 | paired | -0.00145 | +0.00254 |
| 8 | backward_elimination | 5 | paired | -0.00473 | -0.00137 |
| 8 | best_party | 5 | paired | -0.00473 | -0.00137 |
| 8 | cost_aware | 5 | paired | -0.00473 | -0.00137 |
| 8 | diversity_selection | 5 | paired | -0.01916 | -0.01767 |
| 8 | dynamic_selection | 5 | paired | -0.04060 | -0.03911 |
| 8 | equal_weights | 5 | paired | -0.08670 | -0.08734 |
| 8 | exhaustive_selection | 5 | paired | -0.00473 | -0.00137 |
| 8 | forward_selection | 5 | paired | -0.00473 | -0.00137 |
| 8 | learned_weights | 5 | paired | -0.00610 | -0.00295 |
| 8 | stacking | 5 | paired | -0.00433 | -0.00200 |
| 8 | threshold | 5 | paired | -0.00473 | -0.00137 |
| 8 | top_k | 5 | paired | -0.00473 | -0.00137 |
| 9 | backward_elimination | 4 | paired | -0.00145 | +0.00254 |
| 9 | best_party | 4 | paired | -0.00145 | +0.00254 |
| 9 | cost_aware | 4 | paired | -0.00145 | +0.00254 |
| 9 | diversity_selection | 4 | paired | -0.02544 | -0.02314 |
| 9 | dynamic_selection | 4 | paired | -0.03266 | -0.03049 |
| 9 | equal_weights | 4 | paired | -0.05662 | -0.05581 |
| 9 | exhaustive_selection | 4 | paired | -0.00145 | +0.00254 |
| 9 | forward_selection | 4 | paired | -0.00145 | +0.00254 |
| 9 | learned_weights | 4 | paired | -0.00152 | +0.00246 |
| 9 | stacking | 4 | paired | -0.00409 | -0.00048 |
| 9 | threshold | 4 | paired | -0.00145 | +0.00254 |
| 9 | top_k | 4 | paired | -0.00145 | +0.00254 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00695 | -0.00390 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00648 | -0.00405 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01781 | -0.01500 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00695 | -0.00390 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04207 | -0.04036 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01781 | -0.01500 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01748 | -0.01463 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01749 | -0.01471 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00695 | -0.00390 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01749 | -0.01471 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00695 | -0.00390 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.08269 | -0.08310 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01976 | -0.01789 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0155 | 0.3826 | – | – | – |
| 2 | – | – | 7.8067 | 0.4103 | – | – | – |
| 3 | – | – | 4.4088 | – | backward_elimination 0.4028, best_party 0.2438, cost_aware 0.3940, diversity_selection 0.3473, dynamic_selection 0.7119, equal_weights 0.6826, exhaustive_selection 0.3521, forward_selection 0.3589, learned_weights 0.6347, stacking 0.6260, threshold 0.3555, top_k 0.3558 | – | – |
| 4 | – | – | 5.2404 | 0.4946 | – | – | – |
| 5 | – | – | 14.0697 | 0.4587 | – | – | – |
| 6 | – | – | 0.0076 | 0.3156 | – | – | – |
| 7 | – | – | 0.0099 | 0.4050 | – | – | – |
| 8 | – | – | 6.5245 | – | backward_elimination 0.2976, best_party 0.2876, cost_aware 0.2567, diversity_selection 0.3686, dynamic_selection 0.6730, equal_weights 0.6455, exhaustive_selection 0.2487, forward_selection 0.2615, learned_weights 0.6170, stacking 0.6314, threshold 0.2453, top_k 0.2527 | – | – |
| 9 | – | – | 3.0419 | – | backward_elimination 0.2745, best_party 0.2773, cost_aware 0.2491, diversity_selection 0.3552, dynamic_selection 0.6519, equal_weights 0.6934, exhaustive_selection 0.2402, forward_selection 0.2550, learned_weights 0.6819, stacking 0.6719, threshold 0.2373, top_k 0.2465 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
