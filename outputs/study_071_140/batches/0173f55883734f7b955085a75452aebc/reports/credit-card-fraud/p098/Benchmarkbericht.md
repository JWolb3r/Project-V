# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85468 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85468 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85468 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85468 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77164 | 0.99917 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79888 | 0.99925 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85468 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85468 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85468 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84195 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85468 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85468 | 0.99937 |
| 2 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85468 | 0.99937 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84904 | 0.99933 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84904 | 0.99933 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84904 | 0.99933 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84904 | 0.99933 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.78552 | 0.99921 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.78952 | 0.99921 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84904 | 0.99933 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84904 | 0.99933 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.85468 | 0.99937 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83317 | 0.99933 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.78952 | 0.99921 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84904 | 0.99933 |
| 5 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86120 | 0.99942 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86120 | 0.99942 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86120 | 0.99942 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86120 | 0.99942 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81175 | 0.99928 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81801 | 0.99930 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86120 | 0.99942 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86120 | 0.99942 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86120 | 0.99942 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84767 | 0.99939 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86120 | 0.99942 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86120 | 0.99942 |
| 7 | credit-card-fraud | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84904 | 0.99933 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.02019 | -0.00011 |
| 1 | best_party | 5 | paired | -0.02019 | -0.00011 |
| 1 | cost_aware | 5 | paired | -0.02019 | -0.00011 |
| 1 | diversity_selection | 5 | paired | -0.02019 | -0.00011 |
| 1 | dynamic_selection | 5 | paired | -0.10323 | -0.00030 |
| 1 | equal_weights | 5 | paired | -0.07599 | -0.00023 |
| 1 | exhaustive_selection | 5 | paired | -0.02019 | -0.00011 |
| 1 | forward_selection | 5 | paired | -0.02019 | -0.00011 |
| 1 | learned_weights | 5 | paired | -0.02019 | -0.00011 |
| 1 | stacking | 5 | paired | -0.03292 | -0.00011 |
| 1 | threshold | 5 | paired | -0.02019 | -0.00011 |
| 1 | top_k | 5 | paired | -0.02019 | -0.00011 |
| 3 | – | 5 | paired | -0.02019 | -0.00011 |
| 4 | backward_elimination | 2 | paired | -0.02583 | -0.00014 |
| 4 | best_party | 2 | paired | -0.02583 | -0.00014 |
| 4 | cost_aware | 2 | paired | -0.02583 | -0.00014 |
| 4 | diversity_selection | 2 | paired | -0.02583 | -0.00014 |
| 4 | dynamic_selection | 2 | paired | -0.08935 | -0.00026 |
| 4 | equal_weights | 2 | paired | -0.08535 | -0.00026 |
| 4 | exhaustive_selection | 2 | paired | -0.02583 | -0.00014 |
| 4 | forward_selection | 2 | paired | -0.02583 | -0.00014 |
| 4 | learned_weights | 2 | paired | -0.02019 | -0.00011 |
| 4 | stacking | 2 | paired | -0.04170 | -0.00014 |
| 4 | threshold | 2 | paired | -0.08535 | -0.00026 |
| 4 | top_k | 2 | paired | -0.02583 | -0.00014 |
| 6 | backward_elimination | 9 | paired | -0.01367 | -0.00005 |
| 6 | best_party | 9 | paired | -0.01367 | -0.00005 |
| 6 | cost_aware | 9 | paired | -0.01367 | -0.00005 |
| 6 | diversity_selection | 9 | paired | -0.01367 | -0.00005 |
| 6 | dynamic_selection | 9 | paired | -0.06312 | -0.00019 |
| 6 | equal_weights | 9 | paired | -0.05686 | -0.00018 |
| 6 | exhaustive_selection | 9 | paired | -0.01367 | -0.00005 |
| 6 | forward_selection | 9 | paired | -0.01367 | -0.00005 |
| 6 | learned_weights | 9 | paired | -0.01367 | -0.00005 |
| 6 | stacking | 9 | paired | -0.02720 | -0.00009 |
| 6 | threshold | 9 | paired | -0.01367 | -0.00005 |
| 6 | top_k | 9 | paired | -0.01367 | -0.00005 |
| 7 | – | 9 | paired | -0.01367 | -0.00005 |
| 8 | – | 2 | paired | -0.02583 | -0.00014 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01990 | -0.00010 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01990 | -0.00010 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01990 | -0.00010 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03394 | -0.00011 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01990 | -0.00010 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.08523 | -0.00025 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01990 | -0.00010 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.07273 | -0.00022 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01990 | -0.00010 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01801 | -0.00009 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03973 | -0.00014 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01990 | -0.00010 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01990 | -0.00010 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.5378 | – | backward_elimination 0.0393, best_party 0.0350, cost_aware 0.0379, diversity_selection 0.0363, dynamic_selection 0.0735, equal_weights 0.0742, exhaustive_selection 0.0387, forward_selection 0.0378, learned_weights 0.0715, stacking 0.0707, threshold 0.0361, top_k 0.0470 | – | – |
| 2 | – | – | 1.3253 | 0.1069 | – | – | – |
| 3 | – | – | 0.0142 | 0.0911 | – | – | – |
| 4 | – | – | 1.6264 | – | backward_elimination 0.0367, best_party 0.0358, cost_aware 0.0356, diversity_selection 0.0345, dynamic_selection 0.0735, equal_weights 0.0714, exhaustive_selection 0.0381, forward_selection 0.0352, learned_weights 0.0693, stacking 0.0696, threshold 0.0702, top_k 0.0353 | – | – |
| 5 | – | – | 1.3763 | 0.1458 | – | – | – |
| 6 | – | – | 1.6043 | – | backward_elimination 0.0385, best_party 0.0354, cost_aware 0.0354, diversity_selection 0.0348, dynamic_selection 0.0717, equal_weights 0.0684, exhaustive_selection 0.0358, forward_selection 0.0351, learned_weights 0.0692, stacking 0.0755, threshold 0.0365, top_k 0.0380 | – | – |
| 7 | – | – | 0.0121 | 0.0859 | – | – | – |
| 8 | – | – | 0.0137 | 0.0884 | – | – | – |
| 9 | – | – | 1.4189 | 0.1117 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
