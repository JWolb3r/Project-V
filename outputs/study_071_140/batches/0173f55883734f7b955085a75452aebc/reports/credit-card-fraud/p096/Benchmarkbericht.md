# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81385 | 0.99921 |
| 2 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.79610 | 0.99923 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83033 | 0.99930 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83033 | 0.99930 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83033 | 0.99930 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83033 | 0.99930 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.79888 | 0.99925 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.79888 | 0.99925 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83033 | 0.99930 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83033 | 0.99930 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.79888 | 0.99925 |
| 4 | credit-card-fraud | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83033 | 0.99930 |
| 5 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 6 | credit-card-fraud | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83317 | 0.99933 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83612 | 0.99935 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83612 | 0.99935 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83612 | 0.99935 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83612 | 0.99935 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83612 | 0.99935 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83612 | 0.99935 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83612 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81385 | 0.99921 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81385 | 0.99921 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81385 | 0.99921 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81385 | 0.99921 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.79226 | 0.99923 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.80256 | 0.99925 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81385 | 0.99921 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81385 | 0.99921 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83026 | 0.99932 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82125 | 0.99930 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.80256 | 0.99925 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81385 | 0.99921 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.06102 | -0.00026 |
| 3 | – | 5 | paired | -0.07877 | -0.00025 |
| 4 | backward_elimination | 5 | paired | -0.04454 | -0.00018 |
| 4 | best_party | 5 | paired | -0.04454 | -0.00018 |
| 4 | cost_aware | 5 | paired | -0.04454 | -0.00018 |
| 4 | diversity_selection | 5 | paired | -0.04454 | -0.00018 |
| 4 | dynamic_selection | 5 | paired | -0.07599 | -0.00023 |
| 4 | equal_weights | 5 | paired | -0.07599 | -0.00023 |
| 4 | exhaustive_selection | 5 | paired | -0.04454 | -0.00018 |
| 4 | forward_selection | 5 | paired | -0.04454 | -0.00018 |
| 4 | learned_weights | 5 | paired | -0.03590 | -0.00012 |
| 4 | stacking | 5 | paired | -0.03292 | -0.00011 |
| 4 | threshold | 5 | paired | -0.07599 | -0.00023 |
| 4 | top_k | 5 | paired | -0.04454 | -0.00018 |
| 6 | – | 9 | paired | -0.04170 | -0.00014 |
| 7 | backward_elimination | 9 | paired | -0.03875 | -0.00012 |
| 7 | best_party | 9 | paired | -0.03875 | -0.00012 |
| 7 | cost_aware | 9 | paired | -0.03875 | -0.00012 |
| 7 | diversity_selection | 9 | paired | -0.03875 | -0.00012 |
| 7 | dynamic_selection | 9 | paired | -0.03292 | -0.00011 |
| 7 | equal_weights | 9 | paired | -0.03292 | -0.00011 |
| 7 | exhaustive_selection | 9 | paired | -0.03875 | -0.00012 |
| 7 | forward_selection | 9 | paired | -0.03875 | -0.00012 |
| 7 | learned_weights | 9 | paired | -0.03590 | -0.00012 |
| 7 | stacking | 9 | paired | -0.03292 | -0.00011 |
| 7 | threshold | 9 | paired | -0.03292 | -0.00011 |
| 7 | top_k | 9 | paired | -0.03875 | -0.00012 |
| 8 | backward_elimination | 2 | paired | -0.06102 | -0.00026 |
| 8 | best_party | 2 | paired | -0.06102 | -0.00026 |
| 8 | cost_aware | 2 | paired | -0.06102 | -0.00026 |
| 8 | diversity_selection | 2 | paired | -0.06102 | -0.00026 |
| 8 | dynamic_selection | 2 | paired | -0.08261 | -0.00025 |
| 8 | equal_weights | 2 | paired | -0.07230 | -0.00023 |
| 8 | exhaustive_selection | 2 | paired | -0.06102 | -0.00026 |
| 8 | forward_selection | 2 | paired | -0.06102 | -0.00026 |
| 8 | learned_weights | 2 | paired | -0.04460 | -0.00016 |
| 8 | stacking | 2 | paired | -0.05362 | -0.00018 |
| 8 | threshold | 2 | paired | -0.07230 | -0.00023 |
| 8 | top_k | 2 | paired | -0.06102 | -0.00026 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06041 | -0.00019 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04810 | -0.00019 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06041 | -0.00019 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06384 | -0.00019 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04810 | -0.00019 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04810 | -0.00019 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06049 | -0.00022 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04810 | -0.00019 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04810 | -0.00019 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03982 | -0.00013 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03880 | -0.00013 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04810 | -0.00019 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04810 | -0.00019 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0124 | 0.0875 | – | – | – |
| 2 | – | – | 1.2673 | 0.0875 | – | – | – |
| 3 | – | – | 0.0135 | 0.0848 | – | – | – |
| 4 | – | – | 1.4171 | – | backward_elimination 0.0365, best_party 0.0342, cost_aware 0.0336, diversity_selection 0.0343, dynamic_selection 0.0702, equal_weights 0.0663, exhaustive_selection 0.0327, forward_selection 0.0328, learned_weights 0.0647, stacking 0.0670, threshold 0.0680, top_k 0.0343 | – | – |
| 5 | – | – | 1.2876 | 0.0876 | – | – | – |
| 6 | – | – | 0.0115 | 0.0804 | – | – | – |
| 7 | – | – | 1.4011 | – | backward_elimination 0.0357, best_party 0.0357, cost_aware 0.0339, diversity_selection 0.0344, dynamic_selection 0.0717, equal_weights 0.0663, exhaustive_selection 0.0347, forward_selection 0.0365, learned_weights 0.0704, stacking 0.0663, threshold 0.0682, top_k 0.0348 | – | – |
| 8 | – | – | 1.4447 | – | backward_elimination 0.0427, best_party 0.0351, cost_aware 0.0362, diversity_selection 0.0354, dynamic_selection 0.0924, equal_weights 0.0777, exhaustive_selection 0.0394, forward_selection 0.0423, learned_weights 0.0746, stacking 0.0737, threshold 0.0772, top_k 0.0386 | – | – |
| 9 | – | – | 1.2995 | 0.0973 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
