# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31270 | 0.70139 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31270 | 0.70139 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31270 | 0.70139 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31270 | 0.70139 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.19334 | 0.59623 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.18139 | 0.58263 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31270 | 0.70139 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31270 | 0.70139 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31269 | 0.70138 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.34416 | 0.71568 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31270 | 0.70139 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31270 | 0.70139 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29583 | 0.67578 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29583 | 0.67578 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29583 | 0.67578 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29583 | 0.67578 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.20377 | 0.60723 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.22404 | 0.62731 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29583 | 0.67578 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29583 | 0.67578 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29550 | 0.67784 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.34631 | 0.72130 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29583 | 0.67578 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29583 | 0.67578 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.16381 | 0.53793 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27783 | 0.67441 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27783 | 0.67441 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27783 | 0.67441 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27783 | 0.67441 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.20352 | 0.60845 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.22912 | 0.63912 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27783 | 0.67441 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27783 | 0.67441 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27646 | 0.67653 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.32826 | 0.71509 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27783 | 0.67441 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27783 | 0.67441 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.18768 | 0.56964 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29583 | 0.67578 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.02659 | -0.00798 |
| 1 | best_party | 4 | paired | -0.02659 | -0.00798 |
| 1 | cost_aware | 4 | paired | -0.02659 | -0.00798 |
| 1 | diversity_selection | 4 | paired | -0.02659 | -0.00798 |
| 1 | dynamic_selection | 4 | paired | -0.14595 | -0.11314 |
| 1 | equal_weights | 4 | paired | -0.15790 | -0.12674 |
| 1 | exhaustive_selection | 4 | paired | -0.02659 | -0.00798 |
| 1 | forward_selection | 4 | paired | -0.02659 | -0.00798 |
| 1 | learned_weights | 4 | paired | -0.02660 | -0.00798 |
| 1 | stacking | 4 | paired | +0.00487 | +0.00631 |
| 1 | threshold | 4 | paired | -0.02659 | -0.00798 |
| 1 | top_k | 4 | paired | -0.02659 | -0.00798 |
| 2 | backward_elimination | 5 | paired | -0.04459 | -0.03194 |
| 2 | best_party | 5 | paired | -0.04459 | -0.03194 |
| 2 | cost_aware | 5 | paired | -0.04459 | -0.03194 |
| 2 | diversity_selection | 5 | paired | -0.04459 | -0.03194 |
| 2 | dynamic_selection | 5 | paired | -0.13664 | -0.10049 |
| 2 | equal_weights | 5 | paired | -0.11637 | -0.08040 |
| 2 | exhaustive_selection | 5 | paired | -0.04459 | -0.03194 |
| 2 | forward_selection | 5 | paired | -0.04459 | -0.03194 |
| 2 | learned_weights | 5 | paired | -0.04492 | -0.02988 |
| 2 | stacking | 5 | paired | +0.00590 | +0.01358 |
| 2 | threshold | 5 | paired | -0.04459 | -0.03194 |
| 2 | top_k | 5 | paired | -0.04459 | -0.03194 |
| 3 | – | 4 | paired | -0.17548 | -0.17143 |
| 6 | backward_elimination | 8 | paired | -0.06239 | -0.03356 |
| 6 | best_party | 8 | paired | -0.06239 | -0.03356 |
| 6 | cost_aware | 8 | paired | -0.06239 | -0.03356 |
| 6 | diversity_selection | 8 | paired | -0.06239 | -0.03356 |
| 6 | dynamic_selection | 8 | paired | -0.13670 | -0.09952 |
| 6 | equal_weights | 8 | paired | -0.11109 | -0.06885 |
| 6 | exhaustive_selection | 8 | paired | -0.06239 | -0.03356 |
| 6 | forward_selection | 8 | paired | -0.06239 | -0.03356 |
| 6 | learned_weights | 8 | paired | -0.06376 | -0.03144 |
| 6 | stacking | 8 | paired | -0.01196 | +0.00712 |
| 6 | threshold | 8 | paired | -0.06239 | -0.03356 |
| 6 | top_k | 8 | paired | -0.06239 | -0.03356 |
| 7 | – | 8 | paired | -0.15254 | -0.13832 |
| 9 | – | 5 | paired | -0.04459 | -0.03194 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04452 | -0.02449 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04452 | -0.02449 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12420 | -0.11390 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04452 | -0.02449 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04452 | -0.02449 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04452 | -0.02449 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04452 | -0.02449 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12845 | -0.09200 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04509 | -0.02310 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04452 | -0.02449 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13976 | -0.10438 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04452 | -0.02449 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00040 | +0.00901 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 58.4821 | – | backward_elimination 0.6452, best_party 0.4610, cost_aware 0.4266, diversity_selection 0.4254, dynamic_selection 1.0278, equal_weights 0.8745, exhaustive_selection 0.4005, forward_selection 0.4112, learned_weights 0.8156, stacking 0.8196, threshold 0.4190, top_k 0.4066 | – | – |
| 2 | – | – | 85.9259 | – | backward_elimination 0.5057, best_party 0.5078, cost_aware 0.4097, diversity_selection 0.4208, dynamic_selection 0.8641, equal_weights 0.8025, exhaustive_selection 0.4186, forward_selection 0.4818, learned_weights 0.8333, stacking 0.8820, threshold 0.4267, top_k 0.4058 | – | – |
| 3 | – | – | 0.0116 | 0.2431 | – | – | – |
| 4 | – | – | 164.9657 | 0.5614 | – | – | – |
| 5 | – | – | 169.3642 | 0.6783 | – | – | – |
| 6 | – | – | 48.2247 | – | backward_elimination 0.4538, best_party 0.4298, cost_aware 0.4152, diversity_selection 0.4353, dynamic_selection 0.8208, equal_weights 0.7968, exhaustive_selection 0.4188, forward_selection 0.4271, learned_weights 0.8799, stacking 0.8045, threshold 0.4155, top_k 0.4234 | – | – |
| 7 | – | – | 0.0138 | 0.2509 | – | – | – |
| 8 | – | – | 107.6837 | 0.5850 | – | – | – |
| 9 | – | – | 0.0154 | 0.6302 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
