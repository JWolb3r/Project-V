# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68318 | 0.77928 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68318 | 0.77928 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68318 | 0.77928 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68318 | 0.77928 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.46730 | 0.74592 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.44582 | 0.74024 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68318 | 0.77928 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68318 | 0.77928 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.67047 | 0.77857 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66408 | 0.77786 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68318 | 0.77928 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68318 | 0.77928 |
| 4 | telco-customer-churn | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69269 | 0.78070 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69269 | 0.78070 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69269 | 0.78070 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69269 | 0.78070 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53491 | 0.76082 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.50462 | 0.75515 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69269 | 0.78070 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69269 | 0.78070 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68256 | 0.78566 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69185 | 0.78921 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69269 | 0.78070 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69269 | 0.78070 |
| 6 | telco-customer-churn | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69339 | 0.78424 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69339 | 0.78424 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69339 | 0.78424 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69339 | 0.78424 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54020 | 0.76082 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69339 | 0.78424 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69339 | 0.78424 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68193 | 0.78992 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68155 | 0.79205 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69339 | 0.78424 |
| 8 | telco-customer-churn | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69339 | 0.78424 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.26887 | -0.01065 |
| 3 | backward_elimination | 7 | paired | -0.05812 | -0.03052 |
| 3 | best_party | 7 | paired | -0.05812 | -0.03052 |
| 3 | cost_aware | 7 | paired | -0.05812 | -0.03052 |
| 3 | diversity_selection | 7 | paired | -0.05812 | -0.03052 |
| 3 | dynamic_selection | 7 | paired | -0.27400 | -0.06388 |
| 3 | equal_weights | 7 | paired | -0.29548 | -0.06955 |
| 3 | exhaustive_selection | 7 | paired | -0.05812 | -0.03052 |
| 3 | forward_selection | 7 | paired | -0.05812 | -0.03052 |
| 3 | learned_weights | 7 | paired | -0.07083 | -0.03123 |
| 3 | stacking | 7 | paired | -0.07722 | -0.03194 |
| 3 | threshold | 7 | paired | -0.05812 | -0.03052 |
| 3 | top_k | 7 | paired | -0.05812 | -0.03052 |
| 4 | – | 7 | paired | -0.31781 | -0.07523 |
| 5 | backward_elimination | 2 | paired | +0.00033 | +0.03549 |
| 5 | best_party | 2 | paired | +0.00033 | +0.03549 |
| 5 | cost_aware | 2 | paired | +0.00033 | +0.03549 |
| 5 | diversity_selection | 2 | paired | +0.00033 | +0.03549 |
| 5 | dynamic_selection | 2 | paired | -0.15745 | +0.01561 |
| 5 | equal_weights | 2 | paired | -0.18774 | +0.00994 |
| 5 | exhaustive_selection | 2 | paired | +0.00033 | +0.03549 |
| 5 | forward_selection | 2 | paired | +0.00033 | +0.03549 |
| 5 | learned_weights | 2 | paired | -0.00980 | +0.04045 |
| 5 | stacking | 2 | paired | -0.00051 | +0.04400 |
| 5 | threshold | 2 | paired | +0.00033 | +0.03549 |
| 5 | top_k | 2 | paired | +0.00033 | +0.03549 |
| 6 | – | 9 | paired | -0.25411 | -0.02910 |
| 8 | backward_elimination | 9 | paired | +0.01579 | +0.02058 |
| 8 | best_party | 9 | paired | +0.01579 | +0.02058 |
| 8 | cost_aware | 9 | paired | +0.01579 | +0.02058 |
| 8 | diversity_selection | 9 | paired | +0.01579 | +0.02058 |
| 8 | dynamic_selection | 9 | paired | -0.13739 | -0.00284 |
| 8 | equal_weights | 9 | paired | -0.25411 | -0.02910 |
| 8 | exhaustive_selection | 9 | paired | +0.01579 | +0.02058 |
| 8 | forward_selection | 9 | paired | +0.01579 | +0.02058 |
| 8 | learned_weights | 9 | paired | +0.00434 | +0.02626 |
| 8 | stacking | 9 | paired | +0.00395 | +0.02839 |
| 8 | threshold | 9 | paired | +0.01579 | +0.02058 |
| 8 | top_k | 9 | paired | +0.01579 | +0.02058 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01400 | +0.00852 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01400 | +0.00852 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01400 | +0.00852 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.28027 | -0.03833 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.24578 | -0.02957 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02543 | +0.01183 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.18961 | -0.01703 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01400 | +0.00852 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01400 | +0.00852 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01400 | +0.00852 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02459 | +0.01348 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01400 | +0.00852 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01400 | +0.00852 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0179 | 0.0167 | – | 24576 | – |
| 2 | – | – | 6.7744 | 0.0954 | – | – | – |
| 3 | – | – | 6.7777 | – | backward_elimination 0.0201, best_party 0.0142, cost_aware 0.0195, diversity_selection 0.0165, dynamic_selection 0.0446, equal_weights 0.0424, exhaustive_selection 0.0246, forward_selection 0.0198, learned_weights 0.0623, stacking 0.0620, threshold 0.0226, top_k 0.0344 | 5648384 | – |
| 4 | – | – | 0.0352 | 0.0182 | – | 24576 | – |
| 5 | – | – | 13.2850 | – | backward_elimination 0.0247, best_party 0.0277, cost_aware 0.0480, diversity_selection 0.0299, dynamic_selection 0.0804, equal_weights 0.0803, exhaustive_selection 0.0205, forward_selection 0.0229, learned_weights 0.0752, stacking 0.1057, threshold 0.0395, top_k 0.0315 | 6283264 | – |
| 6 | – | – | 0.0187 | 0.0269 | – | 229376 | – |
| 7 | – | – | 5.8649 | 0.0937 | – | – | – |
| 8 | – | – | 5.3414 | – | backward_elimination 0.0175, best_party 0.0123, cost_aware 0.0120, diversity_selection 0.0115, dynamic_selection 0.0326, equal_weights 0.0354, exhaustive_selection 0.0111, forward_selection 0.0117, learned_weights 0.0337, stacking 0.0335, threshold 0.0114, top_k 0.0243 | 6053888 | – |
| 9 | – | – | 6.9990 | 0.0954 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
