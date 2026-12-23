# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 2 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67557 | 0.99896 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69330 | 0.99900 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83612 | 0.99935 |
| 5 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 7 | credit-card-fraud | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51283 | 0.99870 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83612 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.03292 | -0.00011 |
| 3 | – | 5 | paired | -0.03875 | -0.00012 |
| 4 | backward_elimination | 5 | paired | -0.03875 | -0.00012 |
| 4 | best_party | 5 | paired | -0.03875 | -0.00012 |
| 4 | cost_aware | 5 | paired | -0.03875 | -0.00012 |
| 4 | diversity_selection | 5 | paired | -0.03875 | -0.00012 |
| 4 | dynamic_selection | 5 | paired | -0.19930 | -0.00051 |
| 4 | equal_weights | 5 | paired | -0.18157 | -0.00047 |
| 4 | exhaustive_selection | 5 | paired | -0.03875 | -0.00012 |
| 4 | forward_selection | 5 | paired | -0.03875 | -0.00012 |
| 4 | learned_weights | 5 | paired | -0.03875 | -0.00012 |
| 4 | stacking | 5 | paired | -0.03875 | -0.00012 |
| 4 | threshold | 5 | paired | -0.03875 | -0.00012 |
| 4 | top_k | 5 | paired | -0.03875 | -0.00012 |
| 6 | backward_elimination | 2 | paired | -0.02720 | -0.00009 |
| 6 | best_party | 2 | paired | -0.02720 | -0.00009 |
| 6 | cost_aware | 2 | paired | -0.02720 | -0.00009 |
| 6 | diversity_selection | 2 | paired | -0.02720 | -0.00009 |
| 6 | dynamic_selection | 2 | paired | -0.37520 | -0.00079 |
| 6 | equal_weights | 2 | paired | -0.37520 | -0.00079 |
| 6 | exhaustive_selection | 2 | paired | -0.02720 | -0.00009 |
| 6 | forward_selection | 2 | paired | -0.02720 | -0.00009 |
| 6 | learned_weights | 2 | paired | -0.02720 | -0.00009 |
| 6 | stacking | 2 | paired | -0.03292 | -0.00011 |
| 6 | threshold | 2 | paired | -0.02720 | -0.00009 |
| 6 | top_k | 2 | paired | -0.02720 | -0.00009 |
| 7 | – | 2 | paired | -0.02720 | -0.00009 |
| 8 | backward_elimination | 9 | paired | -0.03292 | -0.00011 |
| 8 | best_party | 9 | paired | -0.03292 | -0.00011 |
| 8 | cost_aware | 9 | paired | -0.03292 | -0.00011 |
| 8 | diversity_selection | 9 | paired | -0.03292 | -0.00011 |
| 8 | dynamic_selection | 9 | paired | -0.37520 | -0.00079 |
| 8 | equal_weights | 9 | paired | -0.36204 | -0.00077 |
| 8 | exhaustive_selection | 9 | paired | -0.03292 | -0.00011 |
| 8 | forward_selection | 9 | paired | -0.03292 | -0.00011 |
| 8 | learned_weights | 9 | paired | -0.03292 | -0.00011 |
| 8 | stacking | 9 | paired | -0.03875 | -0.00012 |
| 8 | threshold | 9 | paired | -0.03292 | -0.00011 |
| 8 | top_k | 9 | paired | -0.03292 | -0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.30627 | -0.00068 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03681 | -0.00012 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.31657 | -0.00070 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03295 | -0.00011 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0138 | 0.0872 | – | – | – |
| 2 | – | – | 1.3535 | 0.1080 | – | – | – |
| 3 | – | – | 0.0133 | 0.0900 | – | – | – |
| 4 | – | – | 1.6542 | – | backward_elimination 0.0414, best_party 0.0385, cost_aware 0.0367, diversity_selection 0.0361, dynamic_selection 0.0755, equal_weights 0.0853, exhaustive_selection 0.0369, forward_selection 0.0348, learned_weights 0.0670, stacking 0.0683, threshold 0.0344, top_k 0.0350 | – | – |
| 5 | – | – | 1.4701 | 0.1029 | – | – | – |
| 6 | – | – | 1.6881 | – | backward_elimination 0.0386, best_party 0.0367, cost_aware 0.0366, diversity_selection 0.0362, dynamic_selection 0.0748, equal_weights 0.0700, exhaustive_selection 0.0367, forward_selection 0.0364, learned_weights 0.0716, stacking 0.0688, threshold 0.0353, top_k 0.0351 | – | – |
| 7 | – | – | 0.0161 | 0.0868 | – | – | – |
| 8 | – | – | 1.7113 | – | backward_elimination 0.0366, best_party 0.0350, cost_aware 0.0359, diversity_selection 0.0368, dynamic_selection 0.0782, equal_weights 0.0734, exhaustive_selection 0.0366, forward_selection 0.0369, learned_weights 0.0721, stacking 0.0756, threshold 0.0354, top_k 0.0338 | – | – |
| 9 | – | – | 1.4140 | 0.0970 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
