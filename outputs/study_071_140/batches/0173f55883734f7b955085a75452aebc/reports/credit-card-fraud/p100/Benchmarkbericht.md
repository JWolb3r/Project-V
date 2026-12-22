# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83612 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83612 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83612 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83612 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67557 | 0.99896 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69330 | 0.99900 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83612 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83612 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83612 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83612 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83612 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83612 | 0.99935 |
| 3 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99868 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.51283 | 0.99870 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99868 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99868 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83612 | 0.99935 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.03292 | -0.00011 |
| 2 | backward_elimination | 6 | paired | -0.03875 | -0.00012 |
| 2 | best_party | 6 | paired | -0.03875 | -0.00012 |
| 2 | cost_aware | 6 | paired | -0.03875 | -0.00012 |
| 2 | diversity_selection | 6 | paired | -0.03875 | -0.00012 |
| 2 | dynamic_selection | 6 | paired | -0.19930 | -0.00051 |
| 2 | equal_weights | 6 | paired | -0.18157 | -0.00047 |
| 2 | exhaustive_selection | 6 | paired | -0.03875 | -0.00012 |
| 2 | forward_selection | 6 | paired | -0.03875 | -0.00012 |
| 2 | learned_weights | 6 | paired | -0.03875 | -0.00012 |
| 2 | stacking | 6 | paired | -0.03875 | -0.00012 |
| 2 | threshold | 6 | paired | -0.03875 | -0.00012 |
| 2 | top_k | 6 | paired | -0.03875 | -0.00012 |
| 4 | backward_elimination | 9 | paired | -0.03292 | -0.00011 |
| 4 | best_party | 9 | paired | -0.03292 | -0.00011 |
| 4 | cost_aware | 9 | paired | -0.03292 | -0.00011 |
| 4 | diversity_selection | 9 | paired | -0.03292 | -0.00011 |
| 4 | dynamic_selection | 9 | paired | -0.37520 | -0.00079 |
| 4 | equal_weights | 9 | paired | -0.36204 | -0.00077 |
| 4 | exhaustive_selection | 9 | paired | -0.03292 | -0.00011 |
| 4 | forward_selection | 9 | paired | -0.03292 | -0.00011 |
| 4 | learned_weights | 9 | paired | -0.03292 | -0.00011 |
| 4 | stacking | 9 | paired | -0.03875 | -0.00012 |
| 4 | threshold | 9 | paired | -0.03292 | -0.00011 |
| 4 | top_k | 9 | paired | -0.03292 | -0.00011 |
| 5 | – | 3 | paired | -0.02720 | -0.00009 |
| 7 | backward_elimination | 3 | paired | -0.02720 | -0.00009 |
| 7 | best_party | 3 | paired | -0.02720 | -0.00009 |
| 7 | cost_aware | 3 | paired | -0.02720 | -0.00009 |
| 7 | diversity_selection | 3 | paired | -0.02720 | -0.00009 |
| 7 | dynamic_selection | 3 | paired | -0.37520 | -0.00079 |
| 7 | equal_weights | 3 | paired | -0.37520 | -0.00079 |
| 7 | exhaustive_selection | 3 | paired | -0.02720 | -0.00009 |
| 7 | forward_selection | 3 | paired | -0.02720 | -0.00009 |
| 7 | learned_weights | 3 | paired | -0.02720 | -0.00009 |
| 7 | stacking | 3 | paired | -0.03292 | -0.00011 |
| 7 | threshold | 3 | paired | -0.02720 | -0.00009 |
| 7 | top_k | 3 | paired | -0.02720 | -0.00009 |
| 8 | – | 6 | paired | -0.03875 | -0.00012 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.31657 | -0.00070 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03681 | -0.00012 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.30627 | -0.00068 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0124 | 0.0828 | – | – | – |
| 2 | – | – | 1.5095 | – | backward_elimination 0.0389, best_party 0.0366, cost_aware 0.0363, diversity_selection 0.0510, dynamic_selection 0.0757, equal_weights 0.0707, exhaustive_selection 0.0368, forward_selection 0.0345, learned_weights 0.0686, stacking 0.0687, threshold 0.0346, top_k 0.0357 | – | – |
| 3 | – | – | 1.3800 | 0.0989 | – | – | – |
| 4 | – | – | 1.5582 | – | backward_elimination 0.0386, best_party 0.0349, cost_aware 0.0354, diversity_selection 0.0356, dynamic_selection 0.0727, equal_weights 0.0689, exhaustive_selection 0.0374, forward_selection 0.0371, learned_weights 0.0710, stacking 0.0697, threshold 0.0358, top_k 0.0352 | – | – |
| 5 | – | – | 0.0164 | 0.1033 | – | – | – |
| 6 | – | – | 1.2773 | 0.0895 | – | – | – |
| 7 | – | – | 1.5583 | – | backward_elimination 0.0367, best_party 0.0353, cost_aware 0.0358, diversity_selection 0.0361, dynamic_selection 0.0774, equal_weights 0.0745, exhaustive_selection 0.0366, forward_selection 0.0389, learned_weights 0.0731, stacking 0.0732, threshold 0.0345, top_k 0.0354 | – | – |
| 8 | – | – | 0.0142 | 0.0967 | – | – | – |
| 9 | – | – | 1.2788 | 0.0957 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
