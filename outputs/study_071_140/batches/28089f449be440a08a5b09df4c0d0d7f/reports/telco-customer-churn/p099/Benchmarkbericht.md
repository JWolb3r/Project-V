# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.74368 | 0.81476 |
| 2 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72138 | 0.79844 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71999 | 0.79702 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71999 | 0.79702 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72138 | 0.79844 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70694 | 0.79560 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72138 | 0.79844 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72138 | 0.79844 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72138 | 0.79844 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72138 | 0.79844 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71647 | 0.79702 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72138 | 0.79844 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72138 | 0.79844 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.74368 | 0.81476 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.74368 | 0.81476 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.74368 | 0.81476 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.74368 | 0.81476 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67636 | 0.79276 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70569 | 0.79986 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.74368 | 0.81476 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.74368 | 0.81476 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.74368 | 0.81476 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.73386 | 0.81334 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70569 | 0.79986 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.74368 | 0.81476 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69539 | 0.78850 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68333 | 0.77644 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68333 | 0.77644 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69539 | 0.78850 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66878 | 0.78566 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69539 | 0.78850 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69539 | 0.78850 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69539 | 0.78850 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70015 | 0.79063 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70609 | 0.79205 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69539 | 0.78850 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69539 | 0.78850 |
| 6 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 7 | telco-customer-churn | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71612 | 0.79915 |
| 8 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 9 | telco-customer-churn | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71999 | 0.79702 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | +0.00196 | +0.00142 |
| 3 | backward_elimination | 8 | paired | -0.01780 | -0.00923 |
| 3 | best_party | 8 | paired | -0.01919 | -0.01065 |
| 3 | cost_aware | 8 | paired | -0.01919 | -0.01065 |
| 3 | diversity_selection | 8 | paired | -0.01780 | -0.00923 |
| 3 | dynamic_selection | 8 | paired | -0.03224 | -0.01207 |
| 3 | equal_weights | 8 | paired | -0.01780 | -0.00923 |
| 3 | exhaustive_selection | 8 | paired | -0.01780 | -0.00923 |
| 3 | forward_selection | 8 | paired | -0.01780 | -0.00923 |
| 3 | learned_weights | 8 | paired | -0.01780 | -0.00923 |
| 3 | stacking | 8 | paired | -0.02271 | -0.01065 |
| 3 | threshold | 8 | paired | -0.01780 | -0.00923 |
| 3 | top_k | 8 | paired | -0.01780 | -0.00923 |
| 4 | backward_elimination | 6 | paired | +0.00196 | +0.00142 |
| 4 | best_party | 6 | paired | +0.00196 | +0.00142 |
| 4 | cost_aware | 6 | paired | +0.00196 | +0.00142 |
| 4 | diversity_selection | 6 | paired | +0.00196 | +0.00142 |
| 4 | dynamic_selection | 6 | paired | -0.06535 | -0.02058 |
| 4 | equal_weights | 6 | paired | -0.03602 | -0.01348 |
| 4 | exhaustive_selection | 6 | paired | +0.00196 | +0.00142 |
| 4 | forward_selection | 6 | paired | +0.00196 | +0.00142 |
| 4 | learned_weights | 6 | paired | +0.00196 | +0.00142 |
| 4 | stacking | 6 | paired | -0.00785 | +0.00000 |
| 4 | threshold | 6 | paired | -0.03602 | -0.01348 |
| 4 | top_k | 6 | paired | +0.00196 | +0.00142 |
| 5 | backward_elimination | 2 | paired | -0.02680 | -0.01136 |
| 5 | best_party | 2 | paired | -0.03886 | -0.02342 |
| 5 | cost_aware | 2 | paired | -0.03886 | -0.02342 |
| 5 | diversity_selection | 2 | paired | -0.02680 | -0.01136 |
| 5 | dynamic_selection | 2 | paired | -0.05341 | -0.01419 |
| 5 | equal_weights | 2 | paired | -0.02680 | -0.01136 |
| 5 | exhaustive_selection | 2 | paired | -0.02680 | -0.01136 |
| 5 | forward_selection | 2 | paired | -0.02680 | -0.01136 |
| 5 | learned_weights | 2 | paired | -0.02204 | -0.00923 |
| 5 | stacking | 2 | paired | -0.01610 | -0.00781 |
| 5 | threshold | 2 | paired | -0.02680 | -0.01136 |
| 5 | top_k | 2 | paired | -0.02680 | -0.01136 |
| 7 | – | 2 | paired | -0.00607 | -0.00071 |
| 9 | – | 8 | paired | -0.01919 | -0.01065 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01421 | -0.00639 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01869 | -0.01088 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01869 | -0.01088 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05033 | -0.01561 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01421 | -0.00639 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01421 | -0.00639 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01555 | -0.00615 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02687 | -0.01136 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02687 | -0.01136 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01421 | -0.00639 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01263 | -0.00568 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00776 | -0.00331 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01421 | -0.00639 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0031 | 0.0119 | – | – | – |
| 2 | – | – | 0.0597 | 0.0112 | – | – | – |
| 3 | – | – | 0.0536 | – | backward_elimination 0.0169, best_party 0.0081, cost_aware 0.0084, diversity_selection 0.0161, dynamic_selection 0.0158, equal_weights 0.0159, exhaustive_selection 0.0163, forward_selection 0.0157, learned_weights 0.0156, stacking 0.0157, threshold 0.0159, top_k 0.0162 | – | – |
| 4 | – | – | 0.0600 | – | backward_elimination 0.0082, best_party 0.0082, cost_aware 0.0081, diversity_selection 0.0081, dynamic_selection 0.0164, equal_weights 0.0163, exhaustive_selection 0.0085, forward_selection 0.0082, learned_weights 0.0176, stacking 0.0220, threshold 0.0207, top_k 0.0091 | – | – |
| 5 | – | – | 0.0585 | – | backward_elimination 0.0198, best_party 0.0100, cost_aware 0.0094, diversity_selection 0.0198, dynamic_selection 0.0186, equal_weights 0.0188, exhaustive_selection 0.0176, forward_selection 0.0186, learned_weights 0.0220, stacking 0.0206, threshold 0.0182, top_k 0.0182 | – | – |
| 6 | – | – | 0.0695 | 0.0139 | – | – | – |
| 7 | – | – | 0.0033 | 0.0127 | – | – | – |
| 8 | – | – | 0.0727 | 0.0136 | – | – | – |
| 9 | – | – | 0.0034 | 0.0155 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
