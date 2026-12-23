# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78282 | 0.99919 |
| 2 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99868 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99868 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 4 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 5 | credit-card-fraud | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83317 | 0.99933 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78282 | 0.99919 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78282 | 0.99919 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78282 | 0.99919 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78282 | 0.99919 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99868 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99868 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78282 | 0.99919 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78282 | 0.99919 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78282 | 0.99919 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.80891 | 0.99926 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78282 | 0.99919 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78282 | 0.99919 |
| 7 | credit-card-fraud | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83317 | 0.99933 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83317 | 0.99933 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83317 | 0.99933 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83317 | 0.99933 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99867 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99867 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83317 | 0.99933 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83317 | 0.99933 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83317 | 0.99933 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83897 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83317 | 0.99933 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83317 | 0.99933 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.09205 | -0.00028 |
| 3 | backward_elimination | 9 | paired | -0.02720 | -0.00009 |
| 3 | best_party | 9 | paired | -0.02720 | -0.00009 |
| 3 | cost_aware | 9 | paired | -0.02720 | -0.00009 |
| 3 | diversity_selection | 9 | paired | -0.02720 | -0.00009 |
| 3 | dynamic_selection | 9 | paired | -0.37520 | -0.00079 |
| 3 | equal_weights | 9 | paired | -0.37520 | -0.00079 |
| 3 | exhaustive_selection | 9 | paired | -0.02720 | -0.00009 |
| 3 | forward_selection | 9 | paired | -0.02720 | -0.00009 |
| 3 | learned_weights | 9 | paired | -0.02720 | -0.00009 |
| 3 | stacking | 9 | paired | -0.03292 | -0.00011 |
| 3 | threshold | 9 | paired | -0.02720 | -0.00009 |
| 3 | top_k | 9 | paired | -0.02720 | -0.00009 |
| 5 | – | 2 | paired | -0.04170 | -0.00014 |
| 6 | backward_elimination | 4 | paired | -0.09205 | -0.00028 |
| 6 | best_party | 4 | paired | -0.09205 | -0.00028 |
| 6 | cost_aware | 4 | paired | -0.09205 | -0.00028 |
| 6 | diversity_selection | 4 | paired | -0.09205 | -0.00028 |
| 6 | dynamic_selection | 4 | paired | -0.37520 | -0.00079 |
| 6 | equal_weights | 4 | paired | -0.37520 | -0.00079 |
| 6 | exhaustive_selection | 4 | paired | -0.09205 | -0.00028 |
| 6 | forward_selection | 4 | paired | -0.09205 | -0.00028 |
| 6 | learned_weights | 4 | paired | -0.09205 | -0.00028 |
| 6 | stacking | 4 | paired | -0.06596 | -0.00021 |
| 6 | threshold | 4 | paired | -0.09205 | -0.00028 |
| 6 | top_k | 4 | paired | -0.09205 | -0.00028 |
| 7 | – | 9 | paired | -0.02720 | -0.00009 |
| 8 | backward_elimination | 2 | paired | -0.04170 | -0.00014 |
| 8 | best_party | 2 | paired | -0.04170 | -0.00014 |
| 8 | cost_aware | 2 | paired | -0.04170 | -0.00014 |
| 8 | diversity_selection | 2 | paired | -0.04170 | -0.00014 |
| 8 | dynamic_selection | 2 | paired | -0.37520 | -0.00081 |
| 8 | equal_weights | 2 | paired | -0.37520 | -0.00081 |
| 8 | exhaustive_selection | 2 | paired | -0.04170 | -0.00014 |
| 8 | forward_selection | 2 | paired | -0.04170 | -0.00014 |
| 8 | learned_weights | 2 | paired | -0.04170 | -0.00014 |
| 8 | stacking | 2 | paired | -0.03590 | -0.00012 |
| 8 | threshold | 2 | paired | -0.04170 | -0.00014 |
| 8 | top_k | 2 | paired | -0.04170 | -0.00014 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.37520 | -0.00080 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04493 | -0.00015 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.37520 | -0.00080 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05365 | -0.00017 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0208 | 0.1117 | – | – | – |
| 2 | – | – | 1.2474 | 0.0923 | – | – | – |
| 3 | – | – | 3.5172 | – | backward_elimination 0.0356, best_party 0.0314, cost_aware 0.0368, diversity_selection 0.0328, dynamic_selection 0.1653, equal_weights 0.1514, exhaustive_selection 0.0367, forward_selection 0.0338, learned_weights 0.1548, stacking 0.1547, threshold 0.0364, top_k 0.0337 | – | – |
| 4 | – | – | 1.3206 | 0.1106 | – | – | – |
| 5 | – | – | 0.0103 | 0.0761 | – | – | – |
| 6 | – | – | 3.3158 | – | backward_elimination 0.0351, best_party 0.0376, cost_aware 0.0366, diversity_selection 0.0362, dynamic_selection 0.1781, equal_weights 0.1735, exhaustive_selection 0.0339, forward_selection 0.0324, learned_weights 0.1722, stacking 0.1582, threshold 0.0317, top_k 0.0332 | – | – |
| 7 | – | – | 0.0117 | 0.0760 | – | – | – |
| 8 | – | – | 3.3546 | – | backward_elimination 0.0344, best_party 0.0300, cost_aware 0.0349, diversity_selection 0.0339, dynamic_selection 0.1750, equal_weights 0.1512, exhaustive_selection 0.0322, forward_selection 0.0336, learned_weights 0.1602, stacking 0.1460, threshold 0.0340, top_k 0.0324 | – | – |
| 9 | – | – | 1.3833 | 0.0998 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
