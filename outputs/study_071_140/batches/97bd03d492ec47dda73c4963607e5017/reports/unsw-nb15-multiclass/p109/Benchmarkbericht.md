# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32945 | 0.70521 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32945 | 0.70521 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32945 | 0.70521 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32945 | 0.70521 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.25716 | 0.65368 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.26507 | 0.65091 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32945 | 0.70521 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32945 | 0.70521 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32939 | 0.70517 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.35146 | 0.71611 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32945 | 0.70521 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32945 | 0.70521 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31722 | 0.67157 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31722 | 0.67157 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31722 | 0.67157 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31722 | 0.67157 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19909 | 0.57937 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.24615 | 0.63382 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31722 | 0.67157 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31722 | 0.67157 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31717 | 0.67169 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34319 | 0.71095 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31722 | 0.67157 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31722 | 0.67157 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33784 | 0.70687 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33784 | 0.70687 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33784 | 0.70687 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33784 | 0.70687 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33784 | 0.70687 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.24599 | 0.64115 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.24350 | 0.63152 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33784 | 0.70687 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33784 | 0.70687 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33779 | 0.70678 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34938 | 0.72283 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33784 | 0.70687 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33784 | 0.70687 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31722 | 0.67157 |
| 9 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32945 | 0.70521 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.00984 | -0.00416 |
| 1 | best_party | 3 | paired | -0.00984 | -0.00416 |
| 1 | cost_aware | 3 | paired | -0.00984 | -0.00416 |
| 1 | diversity_selection | 3 | paired | -0.00984 | -0.00416 |
| 1 | dynamic_selection | 3 | paired | -0.08213 | -0.05569 |
| 1 | equal_weights | 3 | paired | -0.07422 | -0.05845 |
| 1 | exhaustive_selection | 3 | paired | -0.00984 | -0.00416 |
| 1 | forward_selection | 3 | paired | -0.00984 | -0.00416 |
| 1 | learned_weights | 3 | paired | -0.00990 | -0.00419 |
| 1 | stacking | 3 | paired | +0.01217 | +0.00674 |
| 1 | threshold | 3 | paired | -0.00984 | -0.00416 |
| 1 | top_k | 3 | paired | -0.00984 | -0.00416 |
| 2 | backward_elimination | 5 | paired | -0.02319 | -0.03615 |
| 2 | best_party | 5 | paired | -0.02319 | -0.03615 |
| 2 | cost_aware | 5 | paired | -0.02319 | -0.03615 |
| 2 | diversity_selection | 5 | paired | -0.02319 | -0.03615 |
| 2 | dynamic_selection | 5 | paired | -0.14132 | -0.12835 |
| 2 | equal_weights | 5 | paired | -0.09426 | -0.07390 |
| 2 | exhaustive_selection | 5 | paired | -0.02319 | -0.03615 |
| 2 | forward_selection | 5 | paired | -0.02319 | -0.03615 |
| 2 | learned_weights | 5 | paired | -0.02324 | -0.03603 |
| 2 | stacking | 5 | paired | +0.00278 | +0.00323 |
| 2 | threshold | 5 | paired | -0.02319 | -0.03615 |
| 2 | top_k | 5 | paired | -0.02319 | -0.03615 |
| 4 | – | 7 | paired | -0.00238 | -0.00110 |
| 6 | backward_elimination | 7 | paired | -0.00238 | -0.00110 |
| 6 | best_party | 7 | paired | -0.00238 | -0.00110 |
| 6 | cost_aware | 7 | paired | -0.00238 | -0.00110 |
| 6 | diversity_selection | 7 | paired | -0.00238 | -0.00110 |
| 6 | dynamic_selection | 7 | paired | -0.09423 | -0.06682 |
| 6 | equal_weights | 7 | paired | -0.09672 | -0.07645 |
| 6 | exhaustive_selection | 7 | paired | -0.00238 | -0.00110 |
| 6 | forward_selection | 7 | paired | -0.00238 | -0.00110 |
| 6 | learned_weights | 7 | paired | -0.00243 | -0.00119 |
| 6 | stacking | 7 | paired | +0.00916 | +0.01486 |
| 6 | threshold | 7 | paired | -0.00238 | -0.00110 |
| 6 | top_k | 7 | paired | -0.00238 | -0.00110 |
| 8 | – | 5 | paired | -0.02319 | -0.03615 |
| 9 | – | 3 | paired | -0.00984 | -0.00416 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01186 | -0.01381 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01180 | -0.01380 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01180 | -0.01380 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01180 | -0.01380 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01180 | -0.01380 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01180 | -0.01380 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00804 | +0.00828 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01180 | -0.01380 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01180 | -0.01380 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01180 | -0.01380 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01180 | -0.01380 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08840 | -0.06960 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.10589 | -0.08362 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 63.2338 | – | backward_elimination 0.4902, best_party 0.3913, cost_aware 0.3814, diversity_selection 0.3859, dynamic_selection 1.1194, equal_weights 1.0869, exhaustive_selection 0.4024, forward_selection 0.3859, learned_weights 1.0972, stacking 1.1313, threshold 0.3925, top_k 0.3900 | – | – |
| 2 | – | – | 36.9675 | – | backward_elimination 0.4218, best_party 0.4012, cost_aware 0.4011, diversity_selection 0.4026, dynamic_selection 1.2234, equal_weights 1.1597, exhaustive_selection 0.4154, forward_selection 0.4260, learned_weights 1.1495, stacking 1.2170, threshold 0.4118, top_k 0.4052 | – | – |
| 3 | – | – | 158.7338 | 0.7134 | – | – | – |
| 4 | – | – | 0.0112 | 0.5204 | – | – | – |
| 5 | – | – | 134.9076 | 0.5825 | – | – | – |
| 6 | – | – | 78.8451 | – | backward_elimination 0.4021, best_party 0.3925, cost_aware 0.3948, diversity_selection 0.3940, dynamic_selection 1.2676, equal_weights 1.1999, exhaustive_selection 0.4100, forward_selection 0.4257, learned_weights 1.2435, stacking 1.2514, threshold 0.4105, top_k 0.4303 | – | – |
| 7 | – | – | 125.5938 | 0.5552 | – | – | – |
| 8 | – | – | 0.0143 | 0.5076 | – | – | – |
| 9 | – | – | 0.0155 | 0.4696 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
