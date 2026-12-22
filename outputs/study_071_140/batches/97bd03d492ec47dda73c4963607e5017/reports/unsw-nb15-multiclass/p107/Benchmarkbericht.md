# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29678 | 0.68305 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.28882 | 0.67283 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.28882 | 0.67283 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29678 | 0.68305 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23349 | 0.62644 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30010 | 0.68297 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29678 | 0.68305 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29678 | 0.68305 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29662 | 0.68239 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34786 | 0.71477 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29678 | 0.68305 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29678 | 0.68305 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.28050 | 0.65900 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27491 | 0.63995 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27491 | 0.63995 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.28050 | 0.65900 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.22814 | 0.62303 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24815 | 0.64518 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.28050 | 0.65900 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.28050 | 0.65900 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27741 | 0.65997 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33656 | 0.71915 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27491 | 0.63995 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.28050 | 0.65900 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.28882 | 0.67283 |
| 6 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27491 | 0.63995 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30622 | 0.67512 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.28883 | 0.64445 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30622 | 0.67512 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30622 | 0.67512 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27674 | 0.64621 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29280 | 0.66163 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30622 | 0.67512 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30622 | 0.67512 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30230 | 0.66691 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34104 | 0.71754 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30622 | 0.67512 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30622 | 0.67512 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.28883 | 0.64445 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.04251 | -0.02631 |
| 1 | best_party | 3 | paired | -0.05047 | -0.03654 |
| 1 | cost_aware | 3 | paired | -0.05047 | -0.03654 |
| 1 | diversity_selection | 3 | paired | -0.04251 | -0.02631 |
| 1 | dynamic_selection | 3 | paired | -0.10580 | -0.08292 |
| 1 | equal_weights | 3 | paired | -0.03919 | -0.02640 |
| 1 | exhaustive_selection | 3 | paired | -0.04251 | -0.02631 |
| 1 | forward_selection | 3 | paired | -0.04251 | -0.02631 |
| 1 | learned_weights | 3 | paired | -0.04267 | -0.02698 |
| 1 | stacking | 3 | paired | +0.00857 | +0.00541 |
| 1 | threshold | 3 | paired | -0.04251 | -0.02631 |
| 1 | top_k | 3 | paired | -0.04251 | -0.02631 |
| 2 | backward_elimination | 4 | paired | -0.05991 | -0.04872 |
| 2 | best_party | 4 | paired | -0.06550 | -0.06777 |
| 2 | cost_aware | 4 | paired | -0.06550 | -0.06777 |
| 2 | diversity_selection | 4 | paired | -0.05991 | -0.04872 |
| 2 | dynamic_selection | 4 | paired | -0.11227 | -0.08469 |
| 2 | equal_weights | 4 | paired | -0.09226 | -0.06254 |
| 2 | exhaustive_selection | 4 | paired | -0.05991 | -0.04872 |
| 2 | forward_selection | 4 | paired | -0.05991 | -0.04872 |
| 2 | learned_weights | 4 | paired | -0.06300 | -0.04775 |
| 2 | stacking | 4 | paired | -0.00385 | +0.01143 |
| 2 | threshold | 4 | paired | -0.06550 | -0.06777 |
| 2 | top_k | 4 | paired | -0.05991 | -0.04872 |
| 5 | – | 3 | paired | -0.05047 | -0.03654 |
| 6 | – | 4 | paired | -0.06550 | -0.06777 |
| 8 | backward_elimination | 7 | paired | -0.03400 | -0.03284 |
| 8 | best_party | 7 | paired | -0.05139 | -0.06352 |
| 8 | cost_aware | 7 | paired | -0.03400 | -0.03284 |
| 8 | diversity_selection | 7 | paired | -0.03400 | -0.03284 |
| 8 | dynamic_selection | 7 | paired | -0.06348 | -0.06176 |
| 8 | equal_weights | 7 | paired | -0.04742 | -0.04634 |
| 8 | exhaustive_selection | 7 | paired | -0.03400 | -0.03284 |
| 8 | forward_selection | 7 | paired | -0.03400 | -0.03284 |
| 8 | learned_weights | 7 | paired | -0.03792 | -0.04106 |
| 8 | stacking | 7 | paired | +0.00082 | +0.00958 |
| 8 | threshold | 7 | paired | -0.03400 | -0.03284 |
| 8 | top_k | 7 | paired | -0.03400 | -0.03284 |
| 9 | – | 7 | paired | -0.05139 | -0.06352 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04999 | -0.04572 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04547 | -0.03596 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04547 | -0.03596 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.09385 | -0.07646 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04547 | -0.03596 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05579 | -0.05594 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05962 | -0.04509 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05579 | -0.05594 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04786 | -0.03860 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00185 | +0.00881 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04734 | -0.04231 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04547 | -0.03596 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04547 | -0.03596 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 54.7521 | – | backward_elimination 0.8385, best_party 0.3831, cost_aware 0.3952, diversity_selection 0.7251, dynamic_selection 1.1150, equal_weights 1.1925, exhaustive_selection 0.7098, forward_selection 0.7411, learned_weights 1.1786, stacking 1.2819, threshold 0.7398, top_k 0.7486 | – | – |
| 2 | – | – | 51.6790 | – | backward_elimination 0.7715, best_party 0.3702, cost_aware 0.3713, diversity_selection 0.7312, dynamic_selection 1.0955, equal_weights 1.1574, exhaustive_selection 0.7909, forward_selection 0.7509, learned_weights 1.0712, stacking 1.0959, threshold 0.3948, top_k 0.8397 | – | – |
| 3 | – | – | 153.1526 | 0.5182 | – | – | – |
| 4 | – | – | 151.1010 | 0.5819 | – | – | – |
| 5 | – | – | 0.0138 | 0.4622 | – | – | – |
| 6 | – | – | 0.0132 | 0.4772 | – | – | – |
| 7 | – | – | 115.7430 | 0.5981 | – | – | – |
| 8 | – | – | 44.3530 | – | backward_elimination 0.8326, best_party 0.3528, cost_aware 0.7416, diversity_selection 0.7346, dynamic_selection 1.1402, equal_weights 1.0958, exhaustive_selection 0.8187, forward_selection 0.8567, learned_weights 1.2925, stacking 1.1506, threshold 0.7356, top_k 0.7589 | – | – |
| 9 | – | – | 0.0131 | 0.4371 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
