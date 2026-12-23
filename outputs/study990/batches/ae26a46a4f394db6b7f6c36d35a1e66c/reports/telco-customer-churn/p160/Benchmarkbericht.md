# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68388 | 0.76437 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68388 | 0.76437 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68388 | 0.76437 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68388 | 0.76437 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60556 | 0.76082 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68388 | 0.76437 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68388 | 0.76437 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65230 | 0.76579 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64826 | 0.76508 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68388 | 0.76437 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68388 | 0.76437 |
| 2 | telco-customer-churn | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 3 | telco-customer-churn | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 6 | telco-customer-churn | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63166 | 0.74024 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63166 | 0.74024 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63166 | 0.74024 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63166 | 0.74024 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.51159 | 0.74450 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63166 | 0.74024 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63166 | 0.74024 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.57044 | 0.74805 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54945 | 0.74237 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63166 | 0.74024 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63166 | 0.74024 |
| 8 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.05742 | -0.04542 |
| 1 | best_party | 8 | paired | -0.05742 | -0.04542 |
| 1 | cost_aware | 8 | paired | -0.05742 | -0.04542 |
| 1 | diversity_selection | 8 | paired | -0.05742 | -0.04542 |
| 1 | dynamic_selection | 8 | paired | -0.31781 | -0.07523 |
| 1 | equal_weights | 8 | paired | -0.13574 | -0.04897 |
| 1 | exhaustive_selection | 8 | paired | -0.05742 | -0.04542 |
| 1 | forward_selection | 8 | paired | -0.05742 | -0.04542 |
| 1 | learned_weights | 8 | paired | -0.08901 | -0.04400 |
| 1 | stacking | 8 | paired | -0.09304 | -0.04471 |
| 1 | threshold | 8 | paired | -0.05742 | -0.04542 |
| 1 | top_k | 8 | paired | -0.05742 | -0.04542 |
| 2 | – | 5 | paired | -0.26887 | -0.01065 |
| 3 | – | 9 | paired | -0.25411 | -0.02910 |
| 4 | backward_elimination | 5 | paired | -0.26887 | -0.01065 |
| 4 | best_party | 5 | paired | -0.26887 | -0.01065 |
| 4 | cost_aware | 5 | paired | -0.26887 | -0.01065 |
| 4 | diversity_selection | 5 | paired | -0.26887 | -0.01065 |
| 4 | dynamic_selection | 5 | paired | -0.26887 | -0.01065 |
| 4 | equal_weights | 5 | paired | -0.26887 | -0.01065 |
| 4 | exhaustive_selection | 5 | paired | -0.26887 | -0.01065 |
| 4 | forward_selection | 5 | paired | -0.26887 | -0.01065 |
| 4 | learned_weights | 5 | paired | -0.26887 | -0.01065 |
| 4 | stacking | 5 | paired | -0.26887 | -0.01065 |
| 4 | threshold | 5 | paired | -0.26887 | -0.01065 |
| 4 | top_k | 5 | paired | -0.26887 | -0.01065 |
| 6 | – | 8 | paired | -0.31781 | -0.07523 |
| 7 | backward_elimination | 9 | paired | -0.04593 | -0.02342 |
| 7 | best_party | 9 | paired | -0.04593 | -0.02342 |
| 7 | cost_aware | 9 | paired | -0.04593 | -0.02342 |
| 7 | diversity_selection | 9 | paired | -0.04593 | -0.02342 |
| 7 | dynamic_selection | 9 | paired | -0.25411 | -0.02910 |
| 7 | equal_weights | 9 | paired | -0.16600 | -0.01916 |
| 7 | exhaustive_selection | 9 | paired | -0.04593 | -0.02342 |
| 7 | forward_selection | 9 | paired | -0.04593 | -0.02342 |
| 7 | learned_weights | 9 | paired | -0.10715 | -0.01561 |
| 7 | stacking | 9 | paired | -0.12815 | -0.02129 |
| 7 | threshold | 9 | paired | -0.04593 | -0.02342 |
| 7 | top_k | 9 | paired | -0.04593 | -0.02342 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.12408 | -0.02650 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.12408 | -0.02650 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.19020 | -0.02626 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.12408 | -0.02650 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.15501 | -0.02342 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.16335 | -0.02555 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.12408 | -0.02650 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.12408 | -0.02650 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.12408 | -0.02650 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.28027 | -0.03833 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.12408 | -0.02650 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.28027 | -0.03833 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.12408 | -0.02650 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.0138 | – | backward_elimination 0.0213, best_party 0.0193, cost_aware 0.0245, diversity_selection 0.0178, dynamic_selection 0.0523, equal_weights 0.0408, exhaustive_selection 0.0233, forward_selection 0.0183, learned_weights 0.0468, stacking 0.0395, threshold 0.0198, top_k 0.0251 | 4816896 | – |
| 2 | – | – | 0.0558 | 0.0431 | – | 49152 | – |
| 3 | – | – | 0.1229 | 0.0279 | – | 20480 | – |
| 4 | – | – | 0.4079 | – | backward_elimination 0.0275, best_party 0.0240, cost_aware 0.0261, diversity_selection 0.0248, dynamic_selection 0.0375, equal_weights 0.0331, exhaustive_selection 0.0270, forward_selection 0.0207, learned_weights 0.0344, stacking 0.0335, threshold 0.0321, top_k 0.0163 | 6680576 | – |
| 5 | – | – | 5.1816 | 0.0301 | – | – | – |
| 6 | – | – | 0.0686 | 0.0388 | – | 77824 | – |
| 7 | – | – | 5.2580 | – | backward_elimination 0.0262, best_party 0.0243, cost_aware 0.0240, diversity_selection 0.0606, dynamic_selection 0.1362, equal_weights 0.0492, exhaustive_selection 0.0582, forward_selection 0.0530, learned_weights 0.0912, stacking 0.0832, threshold 0.0304, top_k 0.0384 | 5693440 | – |
| 8 | – | – | 7.7086 | 0.0788 | – | – | – |
| 9 | – | – | 4.8948 | 0.0609 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
