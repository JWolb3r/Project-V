# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58507 | 0.99881 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58507 | 0.99881 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | linear_svm | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 2 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | linear_svm | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84467 | 0.99937 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 7 | credit-card-fraud | linear_svm | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.85027 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51140 | 0.99854 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.02720 | -0.00009 |
| 1 | best_party | 9 | paired | -0.02720 | -0.00009 |
| 1 | cost_aware | 9 | paired | -0.02720 | -0.00009 |
| 1 | diversity_selection | 9 | paired | -0.02720 | -0.00009 |
| 1 | dynamic_selection | 9 | paired | -0.28980 | -0.00067 |
| 1 | equal_weights | 9 | paired | -0.28980 | -0.00067 |
| 1 | exhaustive_selection | 9 | paired | -0.02720 | -0.00009 |
| 1 | forward_selection | 9 | paired | -0.02720 | -0.00009 |
| 1 | learned_weights | 9 | paired | -0.02720 | -0.00009 |
| 1 | stacking | 9 | paired | -0.03292 | -0.00011 |
| 1 | threshold | 9 | paired | -0.02720 | -0.00009 |
| 1 | top_k | 9 | paired | -0.02720 | -0.00009 |
| 3 | – | 6 | paired | -0.00310 | -0.00002 |
| 4 | backward_elimination | 6 | paired | -0.00310 | -0.00002 |
| 4 | best_party | 6 | paired | -0.00310 | -0.00002 |
| 4 | cost_aware | 6 | paired | -0.00310 | -0.00002 |
| 4 | diversity_selection | 6 | paired | -0.00310 | -0.00002 |
| 4 | dynamic_selection | 6 | paired | -0.03875 | -0.00012 |
| 4 | equal_weights | 6 | paired | -0.03875 | -0.00012 |
| 4 | exhaustive_selection | 6 | paired | -0.00310 | -0.00002 |
| 4 | forward_selection | 6 | paired | -0.00310 | -0.00002 |
| 4 | learned_weights | 6 | paired | -0.00310 | -0.00002 |
| 4 | stacking | 6 | paired | -0.03020 | -0.00011 |
| 4 | threshold | 6 | paired | -0.00310 | -0.00002 |
| 4 | top_k | 6 | paired | -0.00310 | -0.00002 |
| 5 | backward_elimination | 2 | paired | -0.02459 | -0.00009 |
| 5 | best_party | 2 | paired | -0.02459 | -0.00009 |
| 5 | cost_aware | 2 | paired | -0.02459 | -0.00009 |
| 5 | diversity_selection | 2 | paired | -0.02720 | -0.00009 |
| 5 | dynamic_selection | 2 | paired | -0.03292 | -0.00011 |
| 5 | equal_weights | 2 | paired | -0.02720 | -0.00009 |
| 5 | exhaustive_selection | 2 | paired | -0.02459 | -0.00009 |
| 5 | forward_selection | 2 | paired | -0.02459 | -0.00009 |
| 5 | learned_weights | 2 | paired | -0.02157 | -0.00007 |
| 5 | stacking | 2 | paired | -0.02157 | -0.00007 |
| 5 | threshold | 2 | paired | -0.02720 | -0.00009 |
| 5 | top_k | 2 | paired | -0.02459 | -0.00009 |
| 7 | – | 2 | paired | -0.02459 | -0.00009 |
| 8 | – | 9 | paired | -0.36347 | -0.00093 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02823 | -0.00009 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12049 | -0.00030 |
| linear_svm | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13039 | -0.00035 |
| linear_svm | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01830 | -0.00006 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01830 | -0.00006 |
| linear_svm | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01917 | -0.00006 |
| linear_svm | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11858 | -0.00029 |
| linear_svm | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01729 | -0.00006 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01830 | -0.00006 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01917 | -0.00006 |
| linear_svm | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01830 | -0.00006 |
| linear_svm | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01830 | -0.00006 |
| linear_svm | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01830 | -0.00006 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.4857 | – | backward_elimination 0.0372, best_party 0.0337, cost_aware 0.0343, diversity_selection 0.0326, dynamic_selection 0.0705, equal_weights 0.0650, exhaustive_selection 0.0325, forward_selection 0.0367, learned_weights 0.0631, stacking 0.0643, threshold 0.0323, top_k 0.0376 | – | – |
| 2 | – | – | 1.1031 | 0.0812 | – | – | – |
| 3 | – | – | 0.0133 | 0.0832 | – | – | – |
| 4 | – | – | 1.4368 | – | backward_elimination 0.0343, best_party 0.0334, cost_aware 0.0321, diversity_selection 0.0322, dynamic_selection 0.0707, equal_weights 0.0628, exhaustive_selection 0.0336, forward_selection 0.0326, learned_weights 0.0687, stacking 0.0650, threshold 0.0335, top_k 0.0342 | – | – |
| 5 | – | – | 1.3587 | – | backward_elimination 0.0353, best_party 0.0350, cost_aware 0.0340, diversity_selection 0.0703, dynamic_selection 0.0805, equal_weights 0.0774, exhaustive_selection 0.0351, forward_selection 0.0337, learned_weights 0.0701, stacking 0.0754, threshold 0.0751, top_k 0.0379 | – | – |
| 6 | – | – | 1.1939 | 0.0878 | – | – | – |
| 7 | – | – | 0.0126 | 0.0794 | – | – | – |
| 8 | – | – | 0.0124 | 0.0745 | – | – | – |
| 9 | – | – | 1.1594 | 0.0826 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
