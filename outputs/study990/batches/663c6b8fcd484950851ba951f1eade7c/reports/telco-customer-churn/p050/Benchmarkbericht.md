# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69978 | 0.72037 |
| 2 | telco-customer-churn | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69166 | 0.71327 |
| 3 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69939 | 0.72818 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69863 | 0.72605 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69863 | 0.72605 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69939 | 0.72818 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70674 | 0.75373 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68862 | 0.71682 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69939 | 0.72818 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69939 | 0.72818 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.67677 | 0.70617 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.67952 | 0.76437 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69317 | 0.71966 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69863 | 0.72605 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69898 | 0.72676 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69166 | 0.71327 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69166 | 0.71327 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69898 | 0.72676 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70763 | 0.75515 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69898 | 0.72676 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69898 | 0.72676 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69898 | 0.72676 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68537 | 0.72250 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69690 | 0.77715 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70114 | 0.72463 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69898 | 0.72676 |
| 6 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 7 | telco-customer-churn | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69863 | 0.72605 |
| 8 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71038 | 0.73811 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69978 | 0.72037 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69978 | 0.72037 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71038 | 0.73811 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72317 | 0.76863 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71038 | 0.73811 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71038 | 0.73811 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71038 | 0.73811 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69163 | 0.73314 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69876 | 0.77786 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71038 | 0.73811 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.71038 | 0.73811 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | +0.01106 | +0.01278 |
| 2 | – | 3 | paired | +0.00270 | +0.00355 |
| 4 | backward_elimination | 6 | paired | +0.00952 | +0.01490 |
| 4 | best_party | 6 | paired | +0.00875 | +0.01278 |
| 4 | cost_aware | 6 | paired | +0.00875 | +0.01278 |
| 4 | diversity_selection | 6 | paired | +0.00952 | +0.01490 |
| 4 | dynamic_selection | 6 | paired | +0.01686 | +0.04045 |
| 4 | equal_weights | 6 | paired | -0.00125 | +0.00355 |
| 4 | exhaustive_selection | 6 | paired | +0.00952 | +0.01490 |
| 4 | forward_selection | 6 | paired | +0.00952 | +0.01490 |
| 4 | learned_weights | 6 | paired | -0.01311 | -0.00710 |
| 4 | stacking | 6 | paired | -0.01035 | +0.05110 |
| 4 | threshold | 6 | paired | +0.00329 | +0.00639 |
| 4 | top_k | 6 | paired | +0.00875 | +0.01278 |
| 5 | backward_elimination | 3 | paired | +0.01002 | +0.01703 |
| 5 | best_party | 3 | paired | +0.00270 | +0.00355 |
| 5 | cost_aware | 3 | paired | +0.00270 | +0.00355 |
| 5 | diversity_selection | 3 | paired | +0.01002 | +0.01703 |
| 5 | dynamic_selection | 3 | paired | +0.01867 | +0.04542 |
| 5 | equal_weights | 3 | paired | +0.01002 | +0.01703 |
| 5 | exhaustive_selection | 3 | paired | +0.01002 | +0.01703 |
| 5 | forward_selection | 3 | paired | +0.01002 | +0.01703 |
| 5 | learned_weights | 3 | paired | -0.00359 | +0.01278 |
| 5 | stacking | 3 | paired | +0.00793 | +0.06742 |
| 5 | threshold | 3 | paired | +0.01217 | +0.01490 |
| 5 | top_k | 3 | paired | +0.01002 | +0.01703 |
| 7 | – | 6 | paired | +0.00875 | +0.01278 |
| 9 | backward_elimination | 8 | paired | +0.02167 | +0.03052 |
| 9 | best_party | 8 | paired | +0.01106 | +0.01278 |
| 9 | cost_aware | 8 | paired | +0.01106 | +0.01278 |
| 9 | diversity_selection | 8 | paired | +0.02167 | +0.03052 |
| 9 | dynamic_selection | 8 | paired | +0.03445 | +0.06104 |
| 9 | equal_weights | 8 | paired | +0.02167 | +0.03052 |
| 9 | exhaustive_selection | 8 | paired | +0.02167 | +0.03052 |
| 9 | forward_selection | 8 | paired | +0.02167 | +0.03052 |
| 9 | learned_weights | 8 | paired | +0.00291 | +0.02555 |
| 9 | stacking | 8 | paired | +0.01004 | +0.07026 |
| 9 | threshold | 8 | paired | +0.02167 | +0.03052 |
| 9 | top_k | 8 | paired | +0.02167 | +0.03052 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00460 | +0.01041 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00750 | +0.00970 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01373 | +0.02082 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00254 | +0.06293 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00750 | +0.00970 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00750 | +0.00970 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01238 | +0.01727 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01373 | +0.02082 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01373 | +0.02082 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01348 | +0.02011 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01373 | +0.02082 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01014 | +0.01703 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.02333 | +0.04897 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0206 | 0.0362 | – | 16384 | – |
| 2 | – | – | 0.0180 | 0.0224 | – | 24576 | – |
| 3 | – | – | 0.2028 | 0.0304 | – | – | – |
| 4 | – | – | 0.1849 | – | backward_elimination 0.0459, best_party 0.0187, cost_aware 0.0128, diversity_selection 0.0231, dynamic_selection 0.0500, equal_weights 0.0804, exhaustive_selection 0.0443, forward_selection 0.0264, learned_weights 0.0685, stacking 0.0654, threshold 0.0595, top_k 0.0307 | 6676480 | – |
| 5 | – | – | 0.1814 | – | backward_elimination 0.1176, best_party 0.0248, cost_aware 0.0361, diversity_selection 0.0622, dynamic_selection 0.0460, equal_weights 0.0831, exhaustive_selection 0.0775, forward_selection 0.0577, learned_weights 0.0880, stacking 0.0782, threshold 0.0295, top_k 0.0369 | 6299648 | – |
| 6 | – | – | 0.1910 | 0.0510 | – | – | – |
| 7 | – | – | 0.0194 | 0.0237 | – | 24576 | – |
| 8 | – | – | 0.1991 | 0.0329 | – | – | – |
| 9 | – | – | 0.2024 | – | backward_elimination 0.0767, best_party 0.0174, cost_aware 0.0274, diversity_selection 0.0751, dynamic_selection 0.0693, equal_weights 0.1516, exhaustive_selection 0.0756, forward_selection 0.0531, learned_weights 0.0462, stacking 0.0804, threshold 0.0767, top_k 0.0678 | 6451200 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
