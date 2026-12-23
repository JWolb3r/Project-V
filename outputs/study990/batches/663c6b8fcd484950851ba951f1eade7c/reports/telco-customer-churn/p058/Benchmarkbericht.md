# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71525 | 0.74734 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.69682 | 0.74592 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.72369 | 0.75656 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71525 | 0.74734 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.74711 | 0.79205 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71595 | 0.73953 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71525 | 0.74734 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71525 | 0.74734 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.72000 | 0.75089 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.72872 | 0.79702 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71906 | 0.74734 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71525 | 0.74734 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.70341 | 0.73669 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67568 | 0.73101 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68171 | 0.73527 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.70341 | 0.73669 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71713 | 0.77715 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.69817 | 0.72747 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.70341 | 0.73669 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.70341 | 0.73669 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.69579 | 0.73456 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.69930 | 0.78495 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.70341 | 0.73669 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.70341 | 0.73669 |
| 3 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71236 | 0.74450 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68484 | 0.74237 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68484 | 0.74237 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71236 | 0.74450 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.73154 | 0.79134 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.70083 | 0.72818 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71236 | 0.74450 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71236 | 0.74450 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.70777 | 0.73811 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.70575 | 0.78779 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71146 | 0.74024 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.71236 | 0.74450 |
| 5 | telco-customer-churn | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.57819 | 0.58694 |
| 6 | telco-customer-churn | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65149 | 0.67424 |
| 7 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 8 | telco-customer-churn | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65369 | 0.66856 |
| 9 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.02653 | +0.03974 |
| 1 | best_party | 9 | paired | +0.00811 | +0.03833 |
| 1 | cost_aware | 9 | paired | +0.03498 | +0.04897 |
| 1 | diversity_selection | 9 | paired | +0.02653 | +0.03974 |
| 1 | dynamic_selection | 9 | paired | +0.05839 | +0.08446 |
| 1 | equal_weights | 9 | paired | +0.02723 | +0.03194 |
| 1 | exhaustive_selection | 9 | paired | +0.02653 | +0.03974 |
| 1 | forward_selection | 9 | paired | +0.02653 | +0.03974 |
| 1 | learned_weights | 9 | paired | +0.03128 | +0.04329 |
| 1 | stacking | 9 | paired | +0.04000 | +0.08943 |
| 1 | threshold | 9 | paired | +0.03035 | +0.03974 |
| 1 | top_k | 9 | paired | +0.02653 | +0.03974 |
| 2 | backward_elimination | 7 | paired | +0.01353 | +0.02342 |
| 2 | best_party | 7 | paired | -0.01420 | +0.01774 |
| 2 | cost_aware | 7 | paired | -0.00816 | +0.02200 |
| 2 | diversity_selection | 7 | paired | +0.01353 | +0.02342 |
| 2 | dynamic_selection | 7 | paired | +0.02726 | +0.06388 |
| 2 | equal_weights | 7 | paired | +0.00829 | +0.01419 |
| 2 | exhaustive_selection | 7 | paired | +0.01353 | +0.02342 |
| 2 | forward_selection | 7 | paired | +0.01353 | +0.02342 |
| 2 | learned_weights | 7 | paired | +0.00592 | +0.02129 |
| 2 | stacking | 7 | paired | +0.00942 | +0.07168 |
| 2 | threshold | 7 | paired | +0.01353 | +0.02342 |
| 2 | top_k | 7 | paired | +0.01353 | +0.02342 |
| 4 | backward_elimination | 3 | paired | +0.02339 | +0.03478 |
| 4 | best_party | 3 | paired | -0.00413 | +0.03265 |
| 4 | cost_aware | 3 | paired | -0.00413 | +0.03265 |
| 4 | diversity_selection | 3 | paired | +0.02339 | +0.03478 |
| 4 | dynamic_selection | 3 | paired | +0.04258 | +0.08162 |
| 4 | equal_weights | 3 | paired | +0.01186 | +0.01845 |
| 4 | exhaustive_selection | 3 | paired | +0.02339 | +0.03478 |
| 4 | forward_selection | 3 | paired | +0.02339 | +0.03478 |
| 4 | learned_weights | 3 | paired | +0.01881 | +0.02839 |
| 4 | stacking | 3 | paired | +0.01678 | +0.07807 |
| 4 | threshold | 3 | paired | +0.02250 | +0.03052 |
| 4 | top_k | 3 | paired | +0.02339 | +0.03478 |
| 5 | – | 9 | paired | -0.11053 | -0.12065 |
| 6 | – | 3 | paired | -0.03748 | -0.03549 |
| 8 | – | 7 | paired | -0.03619 | -0.04471 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02115 | +0.03265 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06140 | -0.06695 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00756 | +0.03454 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00340 | +0.02957 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02207 | +0.07973 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01580 | +0.02153 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01867 | +0.03099 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02115 | +0.03265 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.04274 | +0.07665 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02115 | +0.03265 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02115 | +0.03265 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02115 | +0.03265 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02213 | +0.03123 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3548 | – | backward_elimination 0.0351, best_party 0.0101, cost_aware 0.0169, diversity_selection 0.0407, dynamic_selection 0.0618, equal_weights 0.0476, exhaustive_selection 0.0404, forward_selection 0.0286, learned_weights 0.0475, stacking 0.0471, threshold 0.0846, top_k 0.0632 | 5902336 | – |
| 2 | – | – | 0.2115 | – | backward_elimination 0.0377, best_party 0.0113, cost_aware 0.0523, diversity_selection 0.0497, dynamic_selection 0.0862, equal_weights 0.0555, exhaustive_selection 0.1498, forward_selection 0.0665, learned_weights 0.0452, stacking 0.0729, threshold 0.0550, top_k 0.0523 | 6713344 | – |
| 3 | – | – | 0.1360 | 0.0968 | – | – | – |
| 4 | – | – | 0.1835 | – | backward_elimination 0.0298, best_party 0.0145, cost_aware 0.0126, diversity_selection 0.0488, dynamic_selection 0.0525, equal_weights 0.0871, exhaustive_selection 0.0398, forward_selection 0.0263, learned_weights 0.0724, stacking 0.0554, threshold 0.0438, top_k 0.0335 | 5849088 | – |
| 5 | – | – | 0.0143 | 0.0129 | – | 32768 | – |
| 6 | – | – | 0.0155 | 0.0116 | – | 16384 | – |
| 7 | – | – | 0.1087 | 0.0473 | – | – | – |
| 8 | – | – | 0.0158 | 0.0128 | – | 4096 | – |
| 9 | – | – | 0.1168 | 0.0405 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
