# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83317 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83897 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 5 | credit-card-fraud | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.52565 | 0.99872 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.52565 | 0.99872 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.81801 | 0.99930 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83612 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.03590 | -0.00012 |
| 1 | best_party | 2 | paired | -0.03590 | -0.00012 |
| 1 | cost_aware | 2 | paired | -0.03590 | -0.00012 |
| 1 | diversity_selection | 2 | paired | -0.03590 | -0.00012 |
| 1 | dynamic_selection | 2 | paired | -0.37520 | -0.00079 |
| 1 | equal_weights | 2 | paired | -0.37520 | -0.00079 |
| 1 | exhaustive_selection | 2 | paired | -0.03590 | -0.00012 |
| 1 | forward_selection | 2 | paired | -0.03590 | -0.00012 |
| 1 | learned_weights | 2 | paired | -0.03590 | -0.00012 |
| 1 | stacking | 2 | paired | -0.04170 | -0.00014 |
| 1 | threshold | 2 | paired | -0.03590 | -0.00012 |
| 1 | top_k | 2 | paired | -0.03590 | -0.00012 |
| 3 | – | 9 | paired | -0.03292 | -0.00011 |
| 5 | – | 2 | paired | -0.03590 | -0.00012 |
| 6 | backward_elimination | 4 | paired | -0.03292 | -0.00011 |
| 6 | best_party | 4 | paired | -0.03292 | -0.00011 |
| 6 | cost_aware | 4 | paired | -0.03292 | -0.00011 |
| 6 | diversity_selection | 4 | paired | -0.03292 | -0.00011 |
| 6 | dynamic_selection | 4 | paired | -0.34921 | -0.00075 |
| 6 | equal_weights | 4 | paired | -0.34921 | -0.00075 |
| 6 | exhaustive_selection | 4 | paired | -0.03292 | -0.00011 |
| 6 | forward_selection | 4 | paired | -0.03292 | -0.00011 |
| 6 | learned_weights | 4 | paired | -0.03292 | -0.00011 |
| 6 | stacking | 4 | paired | -0.05686 | -0.00018 |
| 6 | threshold | 4 | paired | -0.03292 | -0.00011 |
| 6 | top_k | 4 | paired | -0.03292 | -0.00011 |
| 7 | – | 4 | paired | -0.03292 | -0.00011 |
| 8 | backward_elimination | 9 | paired | -0.03292 | -0.00011 |
| 8 | best_party | 9 | paired | -0.03292 | -0.00011 |
| 8 | cost_aware | 9 | paired | -0.03292 | -0.00011 |
| 8 | diversity_selection | 9 | paired | -0.03292 | -0.00011 |
| 8 | dynamic_selection | 9 | paired | -0.37520 | -0.00079 |
| 8 | equal_weights | 9 | paired | -0.37520 | -0.00079 |
| 8 | exhaustive_selection | 9 | paired | -0.03292 | -0.00011 |
| 8 | forward_selection | 9 | paired | -0.03292 | -0.00011 |
| 8 | learned_weights | 9 | paired | -0.03292 | -0.00011 |
| 8 | stacking | 9 | paired | -0.03875 | -0.00012 |
| 8 | threshold | 9 | paired | -0.03292 | -0.00011 |
| 8 | top_k | 9 | paired | -0.03292 | -0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.36654 | -0.00078 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.36654 | -0.00078 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03391 | -0.00011 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.04577 | -0.00015 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.3076 | – | backward_elimination 0.0381, best_party 0.0347, cost_aware 0.0337, diversity_selection 0.0323, dynamic_selection 0.1017, equal_weights 0.0988, exhaustive_selection 0.0319, forward_selection 0.0327, learned_weights 0.0910, stacking 0.0875, threshold 0.0301, top_k 0.0307 | – | – |
| 2 | – | – | 1.2659 | 0.0973 | – | – | – |
| 3 | – | – | 0.0137 | 0.0909 | – | – | – |
| 4 | – | – | 1.2274 | 0.0911 | – | – | – |
| 5 | – | – | 0.0119 | 0.0744 | – | – | – |
| 6 | – | – | 2.1151 | – | backward_elimination 0.0343, best_party 0.0340, cost_aware 0.0332, diversity_selection 0.0322, dynamic_selection 0.1044, equal_weights 0.0968, exhaustive_selection 0.0327, forward_selection 0.0327, learned_weights 0.0964, stacking 0.0965, threshold 0.0334, top_k 0.0318 | – | – |
| 7 | – | – | 0.0120 | 0.0828 | – | – | – |
| 8 | – | – | 2.1400 | – | backward_elimination 0.0335, best_party 0.0314, cost_aware 0.0319, diversity_selection 0.0322, dynamic_selection 0.1007, equal_weights 0.0933, exhaustive_selection 0.0339, forward_selection 0.0332, learned_weights 0.0953, stacking 0.0940, threshold 0.0317, top_k 0.0323 | – | – |
| 9 | – | – | 1.2473 | 0.0893 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
