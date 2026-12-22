# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71404 | 0.79702 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73428 | 0.80483 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73428 | 0.80483 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73428 | 0.80483 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73428 | 0.80483 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68249 | 0.79134 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69812 | 0.79063 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73428 | 0.80483 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73428 | 0.80483 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73428 | 0.80483 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72172 | 0.80057 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69812 | 0.79063 |
| 3 | telco-customer-churn | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73428 | 0.80483 |
| 4 | telco-customer-churn | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73428 | 0.80483 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71404 | 0.79702 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71404 | 0.79702 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71404 | 0.79702 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70820 | 0.79489 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66180 | 0.78779 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68720 | 0.79134 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71404 | 0.79702 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71404 | 0.79702 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71481 | 0.79844 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71432 | 0.79986 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70820 | 0.79489 |
| 5 | telco-customer-churn | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71404 | 0.79702 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72172 | 0.80057 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72172 | 0.80057 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72172 | 0.80057 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72172 | 0.80057 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63039 | 0.77786 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66661 | 0.78708 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72172 | 0.80057 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72172 | 0.80057 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72172 | 0.80057 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72304 | 0.80554 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71109 | 0.79986 |
| 6 | telco-customer-churn | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72172 | 0.80057 |
| 7 | telco-customer-churn | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72172 | 0.80057 |
| 8 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 9 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.00815 | -0.00284 |
| 3 | backward_elimination | 9 | paired | -0.00490 | -0.00284 |
| 3 | best_party | 9 | paired | -0.00490 | -0.00284 |
| 3 | cost_aware | 9 | paired | -0.00490 | -0.00284 |
| 3 | diversity_selection | 9 | paired | -0.00490 | -0.00284 |
| 3 | dynamic_selection | 9 | paired | -0.05669 | -0.01632 |
| 3 | equal_weights | 9 | paired | -0.04106 | -0.01703 |
| 3 | exhaustive_selection | 9 | paired | -0.00490 | -0.00284 |
| 3 | forward_selection | 9 | paired | -0.00490 | -0.00284 |
| 3 | learned_weights | 9 | paired | -0.00490 | -0.00284 |
| 3 | stacking | 9 | paired | -0.01746 | -0.00710 |
| 3 | threshold | 9 | paired | -0.04106 | -0.01703 |
| 3 | top_k | 9 | paired | -0.00490 | -0.00284 |
| 4 | – | 9 | paired | -0.00490 | -0.00284 |
| 5 | backward_elimination | 1 | paired | -0.00815 | -0.00284 |
| 5 | best_party | 1 | paired | -0.00815 | -0.00284 |
| 5 | cost_aware | 1 | paired | -0.00815 | -0.00284 |
| 5 | diversity_selection | 1 | paired | -0.01400 | -0.00497 |
| 5 | dynamic_selection | 1 | paired | -0.06039 | -0.01207 |
| 5 | equal_weights | 1 | paired | -0.03499 | -0.00852 |
| 5 | exhaustive_selection | 1 | paired | -0.00815 | -0.00284 |
| 5 | forward_selection | 1 | paired | -0.00815 | -0.00284 |
| 5 | learned_weights | 1 | paired | -0.00738 | -0.00142 |
| 5 | stacking | 1 | paired | -0.00787 | +0.00000 |
| 5 | threshold | 1 | paired | -0.01400 | -0.00497 |
| 5 | top_k | 1 | paired | -0.00815 | -0.00284 |
| 6 | backward_elimination | 8 | paired | -0.01999 | -0.01278 |
| 6 | best_party | 8 | paired | -0.01999 | -0.01278 |
| 6 | cost_aware | 8 | paired | -0.01999 | -0.01278 |
| 6 | diversity_selection | 8 | paired | -0.01999 | -0.01278 |
| 6 | dynamic_selection | 8 | paired | -0.11133 | -0.03549 |
| 6 | equal_weights | 8 | paired | -0.07511 | -0.02626 |
| 6 | exhaustive_selection | 8 | paired | -0.01999 | -0.01278 |
| 6 | forward_selection | 8 | paired | -0.01999 | -0.01278 |
| 6 | learned_weights | 8 | paired | -0.01999 | -0.01278 |
| 6 | stacking | 8 | paired | -0.01868 | -0.00781 |
| 6 | threshold | 8 | paired | -0.03062 | -0.01348 |
| 6 | top_k | 8 | paired | -0.01999 | -0.01278 |
| 7 | – | 8 | paired | -0.01999 | -0.01278 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01101 | -0.00615 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01101 | -0.00615 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01101 | -0.00615 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01296 | -0.00686 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.07614 | -0.02129 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01101 | -0.00615 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01101 | -0.00615 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01101 | -0.00615 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05039 | -0.01727 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01467 | -0.00497 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01101 | -0.00615 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01076 | -0.00568 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02856 | -0.01183 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0580 | 0.0116 | – | – | – |
| 2 | – | – | 0.0025 | 0.0079 | – | – | – |
| 3 | – | – | 0.0698 | – | backward_elimination 0.0083, best_party 0.0065, cost_aware 0.0064, diversity_selection 0.0072, dynamic_selection 0.0200, equal_weights 0.0191, exhaustive_selection 0.0063, forward_selection 0.0068, learned_weights 0.0191, stacking 0.0192, threshold 0.0193, top_k 0.0066 | – | – |
| 4 | – | – | 0.0026 | 0.0083 | – | – | – |
| 5 | – | – | 0.0670 | – | backward_elimination 0.0066, best_party 0.0067, cost_aware 0.0063, diversity_selection 0.0122, dynamic_selection 0.0201, equal_weights 0.0201, exhaustive_selection 0.0068, forward_selection 0.0067, learned_weights 0.0200, stacking 0.0203, threshold 0.0134, top_k 0.0061 | – | – |
| 6 | – | – | 0.0746 | – | backward_elimination 0.0070, best_party 0.0071, cost_aware 0.0068, diversity_selection 0.0070, dynamic_selection 0.0220, equal_weights 0.0208, exhaustive_selection 0.0071, forward_selection 0.0075, learned_weights 0.0196, stacking 0.0205, threshold 0.0156, top_k 0.0075 | – | – |
| 7 | – | – | 0.0026 | 0.0085 | – | – | – |
| 8 | – | – | 0.0585 | 0.0119 | – | – | – |
| 9 | – | – | 0.0588 | 0.0119 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
