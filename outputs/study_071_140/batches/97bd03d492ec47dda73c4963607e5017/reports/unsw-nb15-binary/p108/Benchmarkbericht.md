# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.80310 | 0.81588 |
| 3 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86341 | 0.87416 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.80310 | 0.81588 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86341 | 0.87416 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86749 | 0.87853 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87412 | 0.88505 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86749 | 0.87853 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86341 | 0.87416 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86341 | 0.87416 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85821 | 0.86895 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85332 | 0.86363 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86341 | 0.87416 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86341 | 0.87416 |
| 5 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 6 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78691 | 0.79719 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83573 | 0.84566 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83579 | 0.85208 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83573 | 0.84566 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83573 | 0.84566 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86428 | 0.87492 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85099 | 0.86181 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83573 | 0.84566 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83573 | 0.84566 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82640 | 0.84066 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84678 | 0.85710 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85099 | 0.86181 |
| 7 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85099 | 0.86181 |
| 8 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83579 | 0.85208 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84633 | 0.85751 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84536 | 0.86142 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84536 | 0.86142 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84633 | 0.85751 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83632 | 0.84689 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83334 | 0.84448 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84633 | 0.85751 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84633 | 0.85751 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84030 | 0.85617 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84711 | 0.85891 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84332 | 0.85544 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83334 | 0.84448 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.06291 | -0.05931 |
| 4 | backward_elimination | 3 | paired | -0.00260 | -0.00103 |
| 4 | best_party | 3 | paired | -0.06291 | -0.05931 |
| 4 | cost_aware | 3 | paired | -0.00260 | -0.00103 |
| 4 | diversity_selection | 3 | paired | +0.00148 | +0.00334 |
| 4 | dynamic_selection | 3 | paired | +0.00811 | +0.00986 |
| 4 | equal_weights | 3 | paired | +0.00148 | +0.00334 |
| 4 | exhaustive_selection | 3 | paired | -0.00260 | -0.00103 |
| 4 | forward_selection | 3 | paired | -0.00260 | -0.00103 |
| 4 | learned_weights | 3 | paired | -0.00780 | -0.00624 |
| 4 | stacking | 3 | paired | -0.01269 | -0.01156 |
| 4 | threshold | 3 | paired | -0.00260 | -0.00103 |
| 4 | top_k | 3 | paired | -0.00260 | -0.00103 |
| 6 | – | 5 | paired | -0.07893 | -0.07795 |
| 7 | backward_elimination | 1 | paired | -0.03045 | -0.02974 |
| 7 | best_party | 1 | paired | -0.03038 | -0.02331 |
| 7 | cost_aware | 1 | paired | -0.03045 | -0.02974 |
| 7 | diversity_selection | 1 | paired | -0.03045 | -0.02974 |
| 7 | dynamic_selection | 1 | paired | -0.00190 | -0.00047 |
| 7 | equal_weights | 1 | paired | -0.01519 | -0.01358 |
| 7 | exhaustive_selection | 1 | paired | -0.03045 | -0.02974 |
| 7 | forward_selection | 1 | paired | -0.03045 | -0.02974 |
| 7 | learned_weights | 1 | paired | -0.03978 | -0.03473 |
| 7 | stacking | 1 | paired | -0.01939 | -0.01829 |
| 7 | threshold | 1 | paired | -0.01519 | -0.01358 |
| 7 | top_k | 1 | paired | -0.01519 | -0.01358 |
| 8 | – | 1 | paired | -0.03038 | -0.02331 |
| 9 | backward_elimination | 5 | paired | -0.01952 | -0.01763 |
| 9 | best_party | 5 | paired | -0.02048 | -0.01372 |
| 9 | cost_aware | 5 | paired | -0.02048 | -0.01372 |
| 9 | diversity_selection | 5 | paired | -0.01952 | -0.01763 |
| 9 | dynamic_selection | 5 | paired | -0.02952 | -0.02825 |
| 9 | equal_weights | 5 | paired | -0.03250 | -0.03066 |
| 9 | exhaustive_selection | 5 | paired | -0.01952 | -0.01763 |
| 9 | forward_selection | 5 | paired | -0.01952 | -0.01763 |
| 9 | learned_weights | 5 | paired | -0.02554 | -0.01897 |
| 9 | stacking | 5 | paired | -0.01873 | -0.01623 |
| 9 | threshold | 5 | paired | -0.02252 | -0.01970 |
| 9 | top_k | 5 | paired | -0.03250 | -0.03066 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01752 | -0.01613 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00777 | -0.00629 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01540 | -0.01363 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02438 | -0.01998 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01752 | -0.01613 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01752 | -0.01613 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01784 | -0.01483 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01694 | -0.01536 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03793 | -0.03211 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01676 | -0.01509 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01616 | -0.01467 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01344 | -0.01144 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05741 | -0.05352 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.8924 | 0.4661 | – | – | – |
| 2 | – | – | 0.0082 | 0.2017 | – | – | – |
| 3 | – | – | 8.4550 | 0.7476 | – | – | – |
| 4 | – | – | 2.5324 | – | backward_elimination 0.4652, best_party 0.1894, cost_aware 0.5179, diversity_selection 0.6035, dynamic_selection 0.6207, equal_weights 0.8102, exhaustive_selection 0.5513, forward_selection 0.5001, learned_weights 0.7030, stacking 0.6844, threshold 0.5067, top_k 0.5367 | – | – |
| 5 | – | – | 14.9511 | 0.6910 | – | – | – |
| 6 | – | – | 0.0100 | 0.3360 | – | – | – |
| 7 | – | – | 3.4597 | – | backward_elimination 0.5541, best_party 0.1815, cost_aware 0.3996, diversity_selection 0.3765, dynamic_selection 0.5350, equal_weights 0.5007, exhaustive_selection 0.3931, forward_selection 0.4676, learned_weights 0.6598, stacking 0.6443, threshold 0.5920, top_k 0.6170 | – | – |
| 8 | – | – | 0.0092 | 0.1964 | – | – | – |
| 9 | – | – | 2.6169 | – | backward_elimination 0.2960, best_party 0.1536, cost_aware 0.1718, diversity_selection 0.3057, dynamic_selection 0.6363, equal_weights 0.5272, exhaustive_selection 0.2781, forward_selection 0.3023, learned_weights 0.6911, stacking 0.6089, threshold 0.4872, top_k 0.6280 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
