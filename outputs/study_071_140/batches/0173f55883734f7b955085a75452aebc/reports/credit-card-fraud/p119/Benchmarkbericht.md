# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83317 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83317 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83317 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83317 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49967 | 0.99867 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49967 | 0.99867 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83317 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83317 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83317 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83897 | 0.99935 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83317 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83317 | 0.99933 |
| 2 | credit-card-fraud | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83317 | 0.99933 |
| 3 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78282 | 0.99919 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78282 | 0.99919 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78282 | 0.99919 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78282 | 0.99919 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78282 | 0.99919 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78282 | 0.99919 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78282 | 0.99919 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80891 | 0.99926 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78282 | 0.99919 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78282 | 0.99919 |
| 6 | credit-card-fraud | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 7 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 8 | credit-card-fraud | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78282 | 0.99919 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.04170 | -0.00014 |
| 1 | best_party | 3 | paired | -0.04170 | -0.00014 |
| 1 | cost_aware | 3 | paired | -0.04170 | -0.00014 |
| 1 | diversity_selection | 3 | paired | -0.04170 | -0.00014 |
| 1 | dynamic_selection | 3 | paired | -0.37520 | -0.00081 |
| 1 | equal_weights | 3 | paired | -0.37520 | -0.00081 |
| 1 | exhaustive_selection | 3 | paired | -0.04170 | -0.00014 |
| 1 | forward_selection | 3 | paired | -0.04170 | -0.00014 |
| 1 | learned_weights | 3 | paired | -0.04170 | -0.00014 |
| 1 | stacking | 3 | paired | -0.03590 | -0.00012 |
| 1 | threshold | 3 | paired | -0.04170 | -0.00014 |
| 1 | top_k | 3 | paired | -0.04170 | -0.00014 |
| 2 | – | 3 | paired | -0.04170 | -0.00014 |
| 4 | backward_elimination | 9 | paired | -0.02720 | -0.00009 |
| 4 | best_party | 9 | paired | -0.02720 | -0.00009 |
| 4 | cost_aware | 9 | paired | -0.02720 | -0.00009 |
| 4 | diversity_selection | 9 | paired | -0.02720 | -0.00009 |
| 4 | dynamic_selection | 9 | paired | -0.37520 | -0.00079 |
| 4 | equal_weights | 9 | paired | -0.37520 | -0.00079 |
| 4 | exhaustive_selection | 9 | paired | -0.02720 | -0.00009 |
| 4 | forward_selection | 9 | paired | -0.02720 | -0.00009 |
| 4 | learned_weights | 9 | paired | -0.02720 | -0.00009 |
| 4 | stacking | 9 | paired | -0.03292 | -0.00011 |
| 4 | threshold | 9 | paired | -0.02720 | -0.00009 |
| 4 | top_k | 9 | paired | -0.02720 | -0.00009 |
| 5 | backward_elimination | 7 | paired | -0.09205 | -0.00028 |
| 5 | best_party | 7 | paired | -0.09205 | -0.00028 |
| 5 | cost_aware | 7 | paired | -0.09205 | -0.00028 |
| 5 | diversity_selection | 7 | paired | -0.09205 | -0.00028 |
| 5 | dynamic_selection | 7 | paired | -0.37520 | -0.00079 |
| 5 | equal_weights | 7 | paired | -0.37520 | -0.00079 |
| 5 | exhaustive_selection | 7 | paired | -0.09205 | -0.00028 |
| 5 | forward_selection | 7 | paired | -0.09205 | -0.00028 |
| 5 | learned_weights | 7 | paired | -0.09205 | -0.00028 |
| 5 | stacking | 7 | paired | -0.06596 | -0.00021 |
| 5 | threshold | 7 | paired | -0.09205 | -0.00028 |
| 5 | top_k | 7 | paired | -0.09205 | -0.00028 |
| 6 | – | 9 | paired | -0.02720 | -0.00009 |
| 8 | – | 7 | paired | -0.09205 | -0.00028 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04493 | -0.00015 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.37520 | -0.00080 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.37520 | -0.00080 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.3839 | – | backward_elimination 0.0373, best_party 0.0344, cost_aware 0.0343, diversity_selection 0.0319, dynamic_selection 0.1625, equal_weights 0.1598, exhaustive_selection 0.0315, forward_selection 0.0322, learned_weights 0.1491, stacking 0.1442, threshold 0.0308, top_k 0.0299 | – | – |
| 2 | – | – | 0.0128 | 0.0773 | – | – | – |
| 3 | – | – | 1.2384 | 0.0914 | – | – | – |
| 4 | – | – | 3.6229 | – | backward_elimination 0.0349, best_party 0.0329, cost_aware 0.0324, diversity_selection 0.0350, dynamic_selection 0.1886, equal_weights 0.1586, exhaustive_selection 0.0399, forward_selection 0.0397, learned_weights 0.1587, stacking 0.1597, threshold 0.0370, top_k 0.0371 | – | – |
| 5 | – | – | 3.5163 | – | backward_elimination 0.0328, best_party 0.0308, cost_aware 0.0343, diversity_selection 0.0428, dynamic_selection 0.1701, equal_weights 0.1584, exhaustive_selection 0.0322, forward_selection 0.0330, learned_weights 0.1502, stacking 0.1658, threshold 0.0335, top_k 0.0334 | – | – |
| 6 | – | – | 0.0128 | 0.0810 | – | – | – |
| 7 | – | – | 1.2059 | 0.0923 | – | – | – |
| 8 | – | – | 0.0127 | 0.0751 | – | – | – |
| 9 | – | – | 1.4617 | 0.1094 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
