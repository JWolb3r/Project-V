# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68601 | 0.71043 |
| 2 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 3 | telco-customer-churn | naive_bayes | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68148 | 0.71114 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71176 | 0.73811 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69956 | 0.72463 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69956 | 0.72463 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71176 | 0.73811 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72826 | 0.77289 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70194 | 0.72818 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71176 | 0.73811 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71176 | 0.73811 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69567 | 0.73172 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72964 | 0.80341 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70194 | 0.72818 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71176 | 0.73811 |
| 5 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 6 | telco-customer-churn | naive_bayes | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69956 | 0.72463 |
| 7 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70883 | 0.74095 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66341 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66341 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70883 | 0.74095 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70367 | 0.75302 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69444 | 0.72108 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70883 | 0.74095 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70883 | 0.74095 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67824 | 0.72889 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69896 | 0.77999 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69444 | 0.72108 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70883 | 0.74095 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71315 | 0.74024 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68148 | 0.71114 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68148 | 0.71114 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71315 | 0.74024 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72699 | 0.76082 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69521 | 0.71611 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71315 | 0.74024 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71315 | 0.74024 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70688 | 0.73243 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.73473 | 0.79276 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71315 | 0.74024 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71315 | 0.74024 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.00387 | -0.00284 |
| 3 | – | 7 | paired | -0.00724 | +0.00355 |
| 4 | backward_elimination | 2 | paired | +0.02280 | +0.02839 |
| 4 | best_party | 2 | paired | +0.01059 | +0.01490 |
| 4 | cost_aware | 2 | paired | +0.01059 | +0.01490 |
| 4 | diversity_selection | 2 | paired | +0.02280 | +0.02839 |
| 4 | dynamic_selection | 2 | paired | +0.03930 | +0.06317 |
| 4 | equal_weights | 2 | paired | +0.01298 | +0.01845 |
| 4 | exhaustive_selection | 2 | paired | +0.02280 | +0.02839 |
| 4 | forward_selection | 2 | paired | +0.02280 | +0.02839 |
| 4 | learned_weights | 2 | paired | +0.00670 | +0.02200 |
| 4 | stacking | 2 | paired | +0.04067 | +0.09368 |
| 4 | threshold | 2 | paired | +0.01298 | +0.01845 |
| 4 | top_k | 2 | paired | +0.02280 | +0.02839 |
| 6 | – | 2 | paired | +0.01059 | +0.01490 |
| 8 | backward_elimination | 5 | paired | +0.01895 | +0.02768 |
| 8 | best_party | 5 | paired | -0.02647 | +0.00639 |
| 8 | cost_aware | 5 | paired | -0.02647 | +0.00639 |
| 8 | diversity_selection | 5 | paired | +0.01895 | +0.02768 |
| 8 | dynamic_selection | 5 | paired | +0.01379 | +0.03974 |
| 8 | equal_weights | 5 | paired | +0.00457 | +0.00781 |
| 8 | exhaustive_selection | 5 | paired | +0.01895 | +0.02768 |
| 8 | forward_selection | 5 | paired | +0.01895 | +0.02768 |
| 8 | learned_weights | 5 | paired | -0.01163 | +0.01561 |
| 8 | stacking | 5 | paired | +0.00908 | +0.06671 |
| 8 | threshold | 5 | paired | +0.00457 | +0.00781 |
| 8 | top_k | 5 | paired | +0.01895 | +0.02768 |
| 9 | backward_elimination | 7 | paired | +0.02444 | +0.03265 |
| 9 | best_party | 7 | paired | -0.00724 | +0.00355 |
| 9 | cost_aware | 7 | paired | -0.00724 | +0.00355 |
| 9 | diversity_selection | 7 | paired | +0.02444 | +0.03265 |
| 9 | dynamic_selection | 7 | paired | +0.03828 | +0.05323 |
| 9 | equal_weights | 7 | paired | +0.00649 | +0.00852 |
| 9 | exhaustive_selection | 7 | paired | +0.02444 | +0.03265 |
| 9 | forward_selection | 7 | paired | +0.02444 | +0.03265 |
| 9 | learned_weights | 7 | paired | +0.01817 | +0.02484 |
| 9 | stacking | 7 | paired | +0.04602 | +0.08517 |
| 9 | threshold | 7 | paired | +0.02444 | +0.03265 |
| 9 | top_k | 7 | paired | +0.02444 | +0.03265 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03192 | +0.08185 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02206 | +0.02957 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02206 | +0.02957 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01399 | +0.01964 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00441 | +0.02082 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00801 | +0.01159 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00017 | +0.00520 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00770 | +0.00828 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02206 | +0.02957 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03045 | +0.05205 |
| naive_bayes | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02206 | +0.02957 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02206 | +0.02957 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00770 | +0.00828 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0235 | 0.0223 | – | 167936 | – |
| 2 | – | – | 0.1591 | 0.0702 | – | – | – |
| 3 | – | – | 0.0202 | 0.0265 | – | 32768 | – |
| 4 | – | – | 0.1587 | – | backward_elimination 0.0764, best_party 0.0248, cost_aware 0.0257, diversity_selection 0.0455, dynamic_selection 0.0526, equal_weights 0.0557, exhaustive_selection 0.0335, forward_selection 0.0822, learned_weights 0.0898, stacking 0.0545, threshold 0.0602, top_k 0.0388 | 6258688 | – |
| 5 | – | – | 0.1487 | 0.0411 | – | – | – |
| 6 | – | – | 0.0183 | 0.0285 | – | 20480 | – |
| 7 | – | – | 0.1829 | 0.0901 | – | – | – |
| 8 | – | – | 0.1788 | – | backward_elimination 0.0536, best_party 0.0199, cost_aware 0.0178, diversity_selection 0.0376, dynamic_selection 0.0548, equal_weights 0.0662, exhaustive_selection 0.0371, forward_selection 0.0328, learned_weights 0.0476, stacking 0.0574, threshold 0.0965, top_k 0.0514 | 6705152 | – |
| 9 | – | – | 0.1938 | – | backward_elimination 0.0274, best_party 0.0910, cost_aware 0.0318, diversity_selection 0.0289, dynamic_selection 0.0539, equal_weights 0.0518, exhaustive_selection 0.0694, forward_selection 0.0310, learned_weights 0.0598, stacking 0.1183, threshold 0.0442, top_k 0.0518 | 4657152 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
