# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33086 | 0.69080 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32935 | 0.70350 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32427 | 0.68264 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32427 | 0.68264 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32935 | 0.70350 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.30088 | 0.67850 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32935 | 0.70350 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32935 | 0.70350 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32935 | 0.70350 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32626 | 0.70295 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34655 | 0.71819 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32935 | 0.70350 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32935 | 0.70350 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31921 | 0.67091 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31921 | 0.67091 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31921 | 0.67091 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31921 | 0.67091 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.27919 | 0.66115 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32185 | 0.69043 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31921 | 0.67091 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31921 | 0.67091 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31933 | 0.69129 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35001 | 0.71417 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31921 | 0.67091 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31921 | 0.67091 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.29919 | 0.67954 |
| 7 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31921 | 0.67091 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33086 | 0.69080 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33086 | 0.69080 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33086 | 0.69080 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32204 | 0.69146 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.29327 | 0.65868 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32204 | 0.69146 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33086 | 0.69080 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33086 | 0.69080 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32084 | 0.69095 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33989 | 0.72042 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32204 | 0.69146 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33086 | 0.69080 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.00955 | -0.01692 |
| 2 | backward_elimination | 8 | paired | -0.01087 | -0.00447 |
| 2 | best_party | 8 | paired | -0.01595 | -0.02533 |
| 2 | cost_aware | 8 | paired | -0.01595 | -0.02533 |
| 2 | diversity_selection | 8 | paired | -0.01087 | -0.00447 |
| 2 | dynamic_selection | 8 | paired | -0.03934 | -0.02947 |
| 2 | equal_weights | 8 | paired | -0.01087 | -0.00447 |
| 2 | exhaustive_selection | 8 | paired | -0.01087 | -0.00447 |
| 2 | forward_selection | 8 | paired | -0.01087 | -0.00447 |
| 2 | learned_weights | 8 | paired | -0.01396 | -0.00502 |
| 2 | stacking | 8 | paired | +0.00633 | +0.01022 |
| 2 | threshold | 8 | paired | -0.01087 | -0.00447 |
| 2 | top_k | 8 | paired | -0.01087 | -0.00447 |
| 3 | backward_elimination | 4 | paired | -0.02008 | -0.03846 |
| 3 | best_party | 4 | paired | -0.02008 | -0.03846 |
| 3 | cost_aware | 4 | paired | -0.02008 | -0.03846 |
| 3 | diversity_selection | 4 | paired | -0.02008 | -0.03846 |
| 3 | dynamic_selection | 4 | paired | -0.06010 | -0.04822 |
| 3 | equal_weights | 4 | paired | -0.01744 | -0.01894 |
| 3 | exhaustive_selection | 4 | paired | -0.02008 | -0.03846 |
| 3 | forward_selection | 4 | paired | -0.02008 | -0.03846 |
| 3 | learned_weights | 4 | paired | -0.01996 | -0.01807 |
| 3 | stacking | 4 | paired | +0.01072 | +0.00481 |
| 3 | threshold | 4 | paired | -0.02008 | -0.03846 |
| 3 | top_k | 4 | paired | -0.02008 | -0.03846 |
| 6 | – | 8 | paired | -0.04103 | -0.02842 |
| 7 | – | 4 | paired | -0.02008 | -0.03846 |
| 9 | backward_elimination | 5 | paired | -0.00955 | -0.01692 |
| 9 | best_party | 5 | paired | -0.00955 | -0.01692 |
| 9 | cost_aware | 5 | paired | -0.00955 | -0.01692 |
| 9 | diversity_selection | 5 | paired | -0.01837 | -0.01626 |
| 9 | dynamic_selection | 5 | paired | -0.04714 | -0.04904 |
| 9 | equal_weights | 5 | paired | -0.01837 | -0.01626 |
| 9 | exhaustive_selection | 5 | paired | -0.00955 | -0.01692 |
| 9 | forward_selection | 5 | paired | -0.00955 | -0.01692 |
| 9 | learned_weights | 5 | paired | -0.01957 | -0.01677 |
| 9 | stacking | 5 | paired | -0.00052 | +0.01270 |
| 9 | threshold | 5 | paired | -0.01837 | -0.01626 |
| 9 | top_k | 5 | paired | -0.00955 | -0.01692 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01350 | -0.01995 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01783 | -0.01329 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01350 | -0.01995 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01556 | -0.01322 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01519 | -0.02690 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01519 | -0.02690 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01644 | -0.01973 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01350 | -0.01995 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02355 | -0.02793 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01350 | -0.01995 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04886 | -0.04224 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00551 | +0.00924 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01644 | -0.01973 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0154 | 0.5013 | – | – | – |
| 2 | – | – | 95.0994 | – | backward_elimination 1.0589, best_party 0.4705, cost_aware 0.4325, diversity_selection 0.8841, dynamic_selection 0.8815, equal_weights 0.9150, exhaustive_selection 0.8671, forward_selection 0.8313, learned_weights 0.8670, stacking 0.8514, threshold 0.8585, top_k 0.8635 | – | – |
| 3 | – | – | 35.1854 | – | backward_elimination 0.4455, best_party 0.4118, cost_aware 0.4329, diversity_selection 0.4160, dynamic_selection 0.8628, equal_weights 0.7913, exhaustive_selection 0.4516, forward_selection 0.4345, learned_weights 0.8787, stacking 0.7879, threshold 0.4203, top_k 0.4190 | – | – |
| 4 | – | – | 177.0022 | 0.5336 | – | – | – |
| 5 | – | – | 171.7401 | 0.7406 | – | – | – |
| 6 | – | – | 0.0143 | 0.4897 | – | – | – |
| 7 | – | – | 0.0148 | 0.5063 | – | – | – |
| 8 | – | – | 116.8328 | 0.7697 | – | – | – |
| 9 | – | – | 88.3618 | – | backward_elimination 0.4704, best_party 0.4479, cost_aware 0.4149, diversity_selection 0.7915, dynamic_selection 0.8460, equal_weights 0.7779, exhaustive_selection 0.4068, forward_selection 0.4230, learned_weights 0.7777, stacking 0.8037, threshold 0.8480, top_k 0.4152 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
