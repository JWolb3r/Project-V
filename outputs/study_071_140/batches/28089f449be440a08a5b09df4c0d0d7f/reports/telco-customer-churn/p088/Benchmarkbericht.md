# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64497 | 0.75018 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64497 | 0.75018 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64497 | 0.75018 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64540 | 0.76579 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.56830 | 0.76579 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.62610 | 0.78070 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64497 | 0.75018 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64497 | 0.75018 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.62715 | 0.77928 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68189 | 0.78495 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64017 | 0.77360 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64497 | 0.75018 |
| 3 | telco-customer-churn | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.54894 | 0.74166 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68673 | 0.77644 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66230 | 0.74805 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66230 | 0.74805 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68673 | 0.77644 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58003 | 0.76934 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64020 | 0.77928 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68673 | 0.77644 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68673 | 0.77644 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66024 | 0.77644 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.69676 | 0.78850 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66638 | 0.78779 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66230 | 0.74805 |
| 5 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 6 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 7 | telco-customer-churn | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67260 | 0.74663 |
| 8 | telco-customer-churn | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65232 | 0.73740 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65305 | 0.78141 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68267 | 0.77573 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68267 | 0.77573 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65757 | 0.77928 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.58318 | 0.77147 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64601 | 0.78566 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68267 | 0.77573 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68267 | 0.77573 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64816 | 0.78353 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.72252 | 0.79844 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65408 | 0.78566 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68267 | 0.77573 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | -0.06507 | -0.04400 |
| 2 | best_party | 5 | paired | -0.06507 | -0.04400 |
| 2 | cost_aware | 5 | paired | -0.06507 | -0.04400 |
| 2 | diversity_selection | 5 | paired | -0.06464 | -0.02839 |
| 2 | dynamic_selection | 5 | paired | -0.14174 | -0.02839 |
| 2 | equal_weights | 5 | paired | -0.08394 | -0.01348 |
| 2 | exhaustive_selection | 5 | paired | -0.06507 | -0.04400 |
| 2 | forward_selection | 5 | paired | -0.06507 | -0.04400 |
| 2 | learned_weights | 5 | paired | -0.08289 | -0.01490 |
| 2 | stacking | 5 | paired | -0.02815 | -0.00923 |
| 2 | threshold | 5 | paired | -0.06987 | -0.02058 |
| 2 | top_k | 5 | paired | -0.06507 | -0.04400 |
| 3 | – | 5 | paired | -0.16110 | -0.05252 |
| 4 | backward_elimination | 6 | paired | -0.03201 | -0.02413 |
| 4 | best_party | 6 | paired | -0.05644 | -0.05252 |
| 4 | cost_aware | 6 | paired | -0.05644 | -0.05252 |
| 4 | diversity_selection | 6 | paired | -0.03201 | -0.02413 |
| 4 | dynamic_selection | 6 | paired | -0.13871 | -0.03123 |
| 4 | equal_weights | 6 | paired | -0.07853 | -0.02129 |
| 4 | exhaustive_selection | 6 | paired | -0.03201 | -0.02413 |
| 4 | forward_selection | 6 | paired | -0.03201 | -0.02413 |
| 4 | learned_weights | 6 | paired | -0.05850 | -0.02413 |
| 4 | stacking | 6 | paired | -0.02198 | -0.01207 |
| 4 | threshold | 6 | paired | -0.05236 | -0.01278 |
| 4 | top_k | 6 | paired | -0.05644 | -0.05252 |
| 7 | – | 1 | paired | -0.03724 | -0.04542 |
| 8 | – | 6 | paired | -0.06641 | -0.06317 |
| 9 | backward_elimination | 1 | paired | -0.05678 | -0.01065 |
| 9 | best_party | 1 | paired | -0.02716 | -0.01632 |
| 9 | cost_aware | 1 | paired | -0.02716 | -0.01632 |
| 9 | diversity_selection | 1 | paired | -0.05227 | -0.01278 |
| 9 | dynamic_selection | 1 | paired | -0.12666 | -0.02058 |
| 9 | equal_weights | 1 | paired | -0.06383 | -0.00639 |
| 9 | exhaustive_selection | 1 | paired | -0.02716 | -0.01632 |
| 9 | forward_selection | 1 | paired | -0.02716 | -0.01632 |
| 9 | learned_weights | 1 | paired | -0.06168 | -0.00852 |
| 9 | stacking | 1 | paired | +0.01268 | +0.00639 |
| 9 | threshold | 1 | paired | -0.05575 | -0.00639 |
| 9 | top_k | 1 | paired | -0.02716 | -0.01632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.08825 | -0.05370 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.13570 | -0.02673 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.07543 | -0.01372 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04141 | -0.02815 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05933 | -0.01325 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04956 | -0.03762 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01248 | -0.00497 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05129 | -0.02626 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04956 | -0.03762 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04141 | -0.02815 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06769 | -0.01585 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04964 | -0.02176 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04956 | -0.03762 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2373 | 0.0232 | – | – | – |
| 2 | – | – | 0.7835 | – | backward_elimination 0.0141, best_party 0.0135, cost_aware 0.0137, diversity_selection 0.0274, dynamic_selection 0.0637, equal_weights 0.0597, exhaustive_selection 0.0135, forward_selection 0.0136, learned_weights 0.0595, stacking 0.0587, threshold 0.0419, top_k 0.0135 | – | – |
| 3 | – | – | 0.0088 | 0.0114 | – | – | – |
| 4 | – | – | 0.8041 | – | backward_elimination 0.0276, best_party 0.0141, cost_aware 0.0154, diversity_selection 0.0298, dynamic_selection 0.0585, equal_weights 0.0576, exhaustive_selection 0.0278, forward_selection 0.0282, learned_weights 0.0575, stacking 0.0575, threshold 0.0497, top_k 0.0140 | – | – |
| 5 | – | – | 0.2277 | 0.0219 | – | – | – |
| 6 | – | – | 0.2299 | 0.0218 | – | – | – |
| 7 | – | – | 0.0079 | 0.0107 | – | – | – |
| 8 | – | – | 0.0165 | 0.0154 | – | – | – |
| 9 | – | – | 0.7806 | – | backward_elimination 0.0395, best_party 0.0135, cost_aware 0.0128, diversity_selection 0.0219, dynamic_selection 0.0620, equal_weights 0.0618, exhaustive_selection 0.0140, forward_selection 0.0138, learned_weights 0.0579, stacking 0.0621, threshold 0.0491, top_k 0.0127 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
