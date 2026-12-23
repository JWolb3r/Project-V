# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84904 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84904 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84904 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84904 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.78552 | 0.99921 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.78952 | 0.99921 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84904 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84904 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85468 | 0.99937 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83317 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.78952 | 0.99921 |
| 1 | credit-card-fraud | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84904 | 0.99933 |
| 2 | credit-card-fraud | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85468 | 0.99937 |
| 4 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 5 | credit-card-fraud | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84904 | 0.99933 |
| 6 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85468 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85468 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85468 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85468 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77164 | 0.99917 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.79888 | 0.99925 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85468 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85468 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85468 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84195 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85468 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85468 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81175 | 0.99928 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81801 | 0.99930 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.02583 | -0.00014 |
| 1 | best_party | 4 | paired | -0.02583 | -0.00014 |
| 1 | cost_aware | 4 | paired | -0.02583 | -0.00014 |
| 1 | diversity_selection | 4 | paired | -0.02583 | -0.00014 |
| 1 | dynamic_selection | 4 | paired | -0.08935 | -0.00026 |
| 1 | equal_weights | 4 | paired | -0.08535 | -0.00026 |
| 1 | exhaustive_selection | 4 | paired | -0.02583 | -0.00014 |
| 1 | forward_selection | 4 | paired | -0.02583 | -0.00014 |
| 1 | learned_weights | 4 | paired | -0.02019 | -0.00011 |
| 1 | stacking | 4 | paired | -0.04170 | -0.00014 |
| 1 | threshold | 4 | paired | -0.08535 | -0.00026 |
| 1 | top_k | 4 | paired | -0.02583 | -0.00014 |
| 2 | – | 9 | paired | -0.01367 | -0.00005 |
| 3 | – | 6 | paired | -0.02019 | -0.00011 |
| 5 | – | 4 | paired | -0.02583 | -0.00014 |
| 7 | backward_elimination | 6 | paired | -0.02019 | -0.00011 |
| 7 | best_party | 6 | paired | -0.02019 | -0.00011 |
| 7 | cost_aware | 6 | paired | -0.02019 | -0.00011 |
| 7 | diversity_selection | 6 | paired | -0.02019 | -0.00011 |
| 7 | dynamic_selection | 6 | paired | -0.10323 | -0.00030 |
| 7 | equal_weights | 6 | paired | -0.07599 | -0.00023 |
| 7 | exhaustive_selection | 6 | paired | -0.02019 | -0.00011 |
| 7 | forward_selection | 6 | paired | -0.02019 | -0.00011 |
| 7 | learned_weights | 6 | paired | -0.02019 | -0.00011 |
| 7 | stacking | 6 | paired | -0.03292 | -0.00011 |
| 7 | threshold | 6 | paired | -0.02019 | -0.00011 |
| 7 | top_k | 6 | paired | -0.02019 | -0.00011 |
| 8 | backward_elimination | 9 | paired | -0.01367 | -0.00005 |
| 8 | best_party | 9 | paired | -0.01367 | -0.00005 |
| 8 | cost_aware | 9 | paired | -0.01367 | -0.00005 |
| 8 | diversity_selection | 9 | paired | -0.01367 | -0.00005 |
| 8 | dynamic_selection | 9 | paired | -0.06312 | -0.00019 |
| 8 | equal_weights | 9 | paired | -0.05686 | -0.00018 |
| 8 | exhaustive_selection | 9 | paired | -0.01367 | -0.00005 |
| 8 | forward_selection | 9 | paired | -0.01367 | -0.00005 |
| 8 | learned_weights | 9 | paired | -0.01367 | -0.00005 |
| 8 | stacking | 9 | paired | -0.02720 | -0.00009 |
| 8 | threshold | 9 | paired | -0.01367 | -0.00005 |
| 8 | top_k | 9 | paired | -0.01367 | -0.00005 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01801 | -0.00009 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01990 | -0.00010 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01990 | -0.00010 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03973 | -0.00014 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01990 | -0.00010 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.07273 | -0.00022 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01990 | -0.00010 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01990 | -0.00010 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01990 | -0.00010 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01990 | -0.00010 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01990 | -0.00010 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.08523 | -0.00025 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03394 | -0.00011 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.6643 | – | backward_elimination 0.0420, best_party 0.0384, cost_aware 0.0373, diversity_selection 0.0381, dynamic_selection 0.0777, equal_weights 0.0729, exhaustive_selection 0.0360, forward_selection 0.0332, learned_weights 0.0753, stacking 0.0694, threshold 0.0704, top_k 0.0375 | – | – |
| 2 | – | – | 0.0212 | 0.1091 | – | – | – |
| 3 | – | – | 0.0120 | 0.0834 | – | – | – |
| 4 | – | – | 1.2537 | 0.0906 | – | – | – |
| 5 | – | – | 0.0183 | 0.1002 | – | – | – |
| 6 | – | – | 1.2566 | 0.0941 | – | – | – |
| 7 | – | – | 1.7322 | – | backward_elimination 0.0383, best_party 0.0364, cost_aware 0.0520, diversity_selection 0.0374, dynamic_selection 0.0788, equal_weights 0.0713, exhaustive_selection 0.0351, forward_selection 0.0365, learned_weights 0.0697, stacking 0.0681, threshold 0.0366, top_k 0.0384 | – | – |
| 8 | – | – | 1.7196 | – | backward_elimination 0.0392, best_party 0.0355, cost_aware 0.0370, diversity_selection 0.0352, dynamic_selection 0.0766, equal_weights 0.0733, exhaustive_selection 0.0371, forward_selection 0.0363, learned_weights 0.0708, stacking 0.0703, threshold 0.0348, top_k 0.0354 | – | – |
| 9 | – | – | 1.2629 | 0.1003 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
