# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27469 | 0.68461 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.28004 | 0.68861 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27577 | 0.68775 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29157 | 0.66048 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27469 | 0.68461 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29157 | 0.66048 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29157 | 0.66048 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.15892 | 0.54501 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.15524 | 0.53957 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29157 | 0.66048 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29157 | 0.66048 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27479 | 0.68521 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34453 | 0.71553 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27469 | 0.68461 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29157 | 0.66048 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27577 | 0.68775 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27577 | 0.68775 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27577 | 0.68775 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.26264 | 0.64932 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.15604 | 0.54026 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.15622 | 0.53946 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27577 | 0.68775 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27577 | 0.68775 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27577 | 0.68775 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32623 | 0.71939 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27577 | 0.68775 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27577 | 0.68775 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.28004 | 0.68861 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.28004 | 0.68861 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.28004 | 0.68861 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.25991 | 0.64879 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.16866 | 0.55335 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.15745 | 0.54092 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.28004 | 0.68861 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.28004 | 0.68861 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.28004 | 0.68861 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32156 | 0.71440 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.28004 | 0.68861 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.28004 | 0.68861 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.06460 | -0.02475 |
| 2 | – | 5 | paired | -0.06037 | -0.01911 |
| 4 | – | 8 | paired | -0.06445 | -0.02022 |
| 6 | backward_elimination | 3 | paired | -0.04772 | -0.04889 |
| 6 | best_party | 3 | paired | -0.06460 | -0.02475 |
| 6 | cost_aware | 3 | paired | -0.04772 | -0.04889 |
| 6 | diversity_selection | 3 | paired | -0.04772 | -0.04889 |
| 6 | dynamic_selection | 3 | paired | -0.18037 | -0.16436 |
| 6 | equal_weights | 3 | paired | -0.18405 | -0.16980 |
| 6 | exhaustive_selection | 3 | paired | -0.04772 | -0.04889 |
| 6 | forward_selection | 3 | paired | -0.04772 | -0.04889 |
| 6 | learned_weights | 3 | paired | -0.06450 | -0.02416 |
| 6 | stacking | 3 | paired | +0.00524 | +0.00616 |
| 6 | threshold | 3 | paired | -0.06460 | -0.02475 |
| 6 | top_k | 3 | paired | -0.04772 | -0.04889 |
| 7 | backward_elimination | 8 | paired | -0.06445 | -0.02022 |
| 7 | best_party | 8 | paired | -0.06445 | -0.02022 |
| 7 | cost_aware | 8 | paired | -0.06445 | -0.02022 |
| 7 | diversity_selection | 8 | paired | -0.07758 | -0.05865 |
| 7 | dynamic_selection | 8 | paired | -0.18418 | -0.16771 |
| 7 | equal_weights | 8 | paired | -0.18400 | -0.16851 |
| 7 | exhaustive_selection | 8 | paired | -0.06445 | -0.02022 |
| 7 | forward_selection | 8 | paired | -0.06445 | -0.02022 |
| 7 | learned_weights | 8 | paired | -0.06445 | -0.02022 |
| 7 | stacking | 8 | paired | -0.01399 | +0.01142 |
| 7 | threshold | 8 | paired | -0.06445 | -0.02022 |
| 7 | top_k | 8 | paired | -0.06445 | -0.02022 |
| 9 | backward_elimination | 5 | paired | -0.06037 | -0.01911 |
| 9 | best_party | 5 | paired | -0.06037 | -0.01911 |
| 9 | cost_aware | 5 | paired | -0.06037 | -0.01911 |
| 9 | diversity_selection | 5 | paired | -0.08050 | -0.05893 |
| 9 | dynamic_selection | 5 | paired | -0.17175 | -0.15437 |
| 9 | equal_weights | 5 | paired | -0.18296 | -0.16680 |
| 9 | exhaustive_selection | 5 | paired | -0.06037 | -0.01911 |
| 9 | forward_selection | 5 | paired | -0.06037 | -0.01911 |
| 9 | learned_weights | 5 | paired | -0.06037 | -0.01911 |
| 9 | stacking | 5 | paired | -0.01885 | +0.00668 |
| 9 | threshold | 5 | paired | -0.06037 | -0.01911 |
| 9 | top_k | 5 | paired | -0.06037 | -0.01911 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.06860 | -0.05549 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05751 | -0.02940 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05751 | -0.02940 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05751 | -0.02940 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.06314 | -0.02136 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.17877 | -0.16215 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00920 | +0.00809 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.06314 | -0.02136 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.06314 | -0.02136 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05751 | -0.02940 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05751 | -0.02940 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.06311 | -0.02116 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.18367 | -0.16837 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0100 | 0.4817 | – | – | – |
| 2 | – | – | 0.0103 | 0.5557 | – | – | – |
| 3 | – | – | 146.8953 | 0.5087 | – | – | – |
| 4 | – | – | 0.0091 | 0.4449 | – | – | – |
| 5 | – | – | 117.3193 | 0.5526 | – | – | – |
| 6 | – | – | 19.4135 | – | backward_elimination 0.7254, best_party 0.3774, cost_aware 0.5354, diversity_selection 0.5190, dynamic_selection 1.0655, equal_weights 1.1073, exhaustive_selection 0.4979, forward_selection 0.5078, learned_weights 0.9744, stacking 0.9904, threshold 0.3595, top_k 0.5169 | – | – |
| 7 | – | – | 29.2476 | – | backward_elimination 0.3833, best_party 0.3438, cost_aware 0.3556, diversity_selection 0.5127, dynamic_selection 1.1064, equal_weights 0.9798, exhaustive_selection 0.3939, forward_selection 0.3642, learned_weights 1.0154, stacking 0.9973, threshold 0.3494, top_k 0.3880 | – | – |
| 8 | – | – | 88.7727 | 0.5979 | – | – | – |
| 9 | – | – | 23.8613 | – | backward_elimination 0.4090, best_party 0.3744, cost_aware 0.3684, diversity_selection 0.5491, dynamic_selection 1.0564, equal_weights 1.0460, exhaustive_selection 0.3722, forward_selection 0.4149, learned_weights 0.9850, stacking 1.0790, threshold 0.3659, top_k 0.4115 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
