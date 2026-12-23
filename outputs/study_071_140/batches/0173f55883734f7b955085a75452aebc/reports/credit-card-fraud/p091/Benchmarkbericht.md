# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 2 | credit-card-fraud | linear_svm | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 3 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 4 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 5 | credit-card-fraud | linear_svm | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51140 | 0.99854 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85027 | 0.99939 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83612 | 0.99935 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83612 | 0.99935 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84467 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58507 | 0.99881 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58507 | 0.99881 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.00310 | -0.00002 |
| 2 | – | 3 | paired | -0.02459 | -0.00009 |
| 5 | – | 9 | paired | -0.36347 | -0.00093 |
| 6 | backward_elimination | 3 | paired | -0.02459 | -0.00009 |
| 6 | best_party | 3 | paired | -0.02459 | -0.00009 |
| 6 | cost_aware | 3 | paired | -0.02459 | -0.00009 |
| 6 | diversity_selection | 3 | paired | -0.02720 | -0.00009 |
| 6 | dynamic_selection | 3 | paired | -0.03292 | -0.00011 |
| 6 | equal_weights | 3 | paired | -0.02720 | -0.00009 |
| 6 | exhaustive_selection | 3 | paired | -0.02459 | -0.00009 |
| 6 | forward_selection | 3 | paired | -0.02459 | -0.00009 |
| 6 | learned_weights | 3 | paired | -0.02157 | -0.00007 |
| 6 | stacking | 3 | paired | -0.02157 | -0.00007 |
| 6 | threshold | 3 | paired | -0.02720 | -0.00009 |
| 6 | top_k | 3 | paired | -0.02459 | -0.00009 |
| 7 | backward_elimination | 4 | paired | -0.00310 | -0.00002 |
| 7 | best_party | 4 | paired | -0.00310 | -0.00002 |
| 7 | cost_aware | 4 | paired | -0.00310 | -0.00002 |
| 7 | diversity_selection | 4 | paired | -0.00310 | -0.00002 |
| 7 | dynamic_selection | 4 | paired | -0.03875 | -0.00012 |
| 7 | equal_weights | 4 | paired | -0.03875 | -0.00012 |
| 7 | exhaustive_selection | 4 | paired | -0.00310 | -0.00002 |
| 7 | forward_selection | 4 | paired | -0.00310 | -0.00002 |
| 7 | learned_weights | 4 | paired | -0.00310 | -0.00002 |
| 7 | stacking | 4 | paired | -0.03020 | -0.00011 |
| 7 | threshold | 4 | paired | -0.00310 | -0.00002 |
| 7 | top_k | 4 | paired | -0.00310 | -0.00002 |
| 8 | backward_elimination | 9 | paired | -0.02720 | -0.00009 |
| 8 | best_party | 9 | paired | -0.02720 | -0.00009 |
| 8 | cost_aware | 9 | paired | -0.02720 | -0.00009 |
| 8 | diversity_selection | 9 | paired | -0.02720 | -0.00009 |
| 8 | dynamic_selection | 9 | paired | -0.28980 | -0.00067 |
| 8 | equal_weights | 9 | paired | -0.28980 | -0.00067 |
| 8 | exhaustive_selection | 9 | paired | -0.02720 | -0.00009 |
| 8 | forward_selection | 9 | paired | -0.02720 | -0.00009 |
| 8 | learned_weights | 9 | paired | -0.02720 | -0.00009 |
| 8 | stacking | 9 | paired | -0.03292 | -0.00011 |
| 8 | threshold | 9 | paired | -0.02720 | -0.00009 |
| 8 | top_k | 9 | paired | -0.02720 | -0.00009 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01830 | -0.00006 |
| linear_svm | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01830 | -0.00006 |
| linear_svm | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01830 | -0.00006 |
| linear_svm | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01917 | -0.00006 |
| linear_svm | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11858 | -0.00029 |
| linear_svm | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.13039 | -0.00035 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01830 | -0.00006 |
| linear_svm | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01830 | -0.00006 |
| linear_svm | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02823 | -0.00009 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.12049 | -0.00030 |
| linear_svm | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00006 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01917 | -0.00006 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01830 | -0.00006 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0121 | 0.0816 | – | – | – |
| 2 | – | – | 0.0108 | 0.0740 | – | – | – |
| 3 | – | – | 1.0585 | 0.0800 | – | – | – |
| 4 | – | – | 1.1151 | 0.0835 | – | – | – |
| 5 | – | – | 0.0108 | 0.0786 | – | – | – |
| 6 | – | – | 1.3379 | – | backward_elimination 0.0349, best_party 0.0338, cost_aware 0.0350, diversity_selection 0.0676, dynamic_selection 0.0750, equal_weights 0.0676, exhaustive_selection 0.0352, forward_selection 0.0339, learned_weights 0.0641, stacking 0.0666, threshold 0.0644, top_k 0.0326 | – | – |
| 7 | – | – | 1.4412 | – | backward_elimination 0.0338, best_party 0.0320, cost_aware 0.0330, diversity_selection 0.0324, dynamic_selection 0.0682, equal_weights 0.0641, exhaustive_selection 0.0339, forward_selection 0.0335, learned_weights 0.0648, stacking 0.0644, threshold 0.0329, top_k 0.0330 | – | – |
| 8 | – | – | 1.4804 | – | backward_elimination 0.0350, best_party 0.0319, cost_aware 0.0337, diversity_selection 0.0337, dynamic_selection 0.0672, equal_weights 0.0645, exhaustive_selection 0.0338, forward_selection 0.0340, learned_weights 0.0674, stacking 0.0684, threshold 0.0340, top_k 0.0371 | – | – |
| 9 | – | – | 1.1494 | 0.0855 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
