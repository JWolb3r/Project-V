# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70790 | 0.74237 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70790 | 0.74237 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70790 | 0.74237 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71268 | 0.74095 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72506 | 0.75940 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69972 | 0.72392 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70790 | 0.74237 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70790 | 0.74237 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71205 | 0.74450 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.73402 | 0.79986 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71268 | 0.74095 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70790 | 0.74237 |
| 2 | telco-customer-churn | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.64497 | 0.65791 |
| 3 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71363 | 0.73811 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70090 | 0.72889 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70090 | 0.72889 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71363 | 0.73811 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.73372 | 0.76579 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70330 | 0.72534 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71363 | 0.73811 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71363 | 0.73811 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69947 | 0.72250 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.73825 | 0.79276 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70330 | 0.72534 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71363 | 0.73811 |
| 5 | telco-customer-churn | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69350 | 0.72463 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71823 | 0.75515 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71823 | 0.75515 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71823 | 0.75515 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71823 | 0.75515 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71530 | 0.75231 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70416 | 0.73314 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71823 | 0.75515 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71823 | 0.75515 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71760 | 0.75302 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70870 | 0.77715 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71080 | 0.74450 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71823 | 0.75515 |
| 7 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 8 | telco-customer-churn | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70090 | 0.72889 |
| 9 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.01894 | +0.03265 |
| 1 | best_party | 3 | paired | +0.01894 | +0.03265 |
| 1 | cost_aware | 3 | paired | +0.01894 | +0.03265 |
| 1 | diversity_selection | 3 | paired | +0.02371 | +0.03123 |
| 1 | dynamic_selection | 3 | paired | +0.03609 | +0.04968 |
| 1 | equal_weights | 3 | paired | +0.01075 | +0.01419 |
| 1 | exhaustive_selection | 3 | paired | +0.01894 | +0.03265 |
| 1 | forward_selection | 3 | paired | +0.01894 | +0.03265 |
| 1 | learned_weights | 3 | paired | +0.02308 | +0.03478 |
| 1 | stacking | 3 | paired | +0.04506 | +0.09013 |
| 1 | threshold | 3 | paired | +0.02371 | +0.03123 |
| 1 | top_k | 3 | paired | +0.01894 | +0.03265 |
| 2 | – | 3 | paired | -0.04399 | -0.05181 |
| 4 | backward_elimination | 9 | paired | +0.02491 | +0.03052 |
| 4 | best_party | 9 | paired | +0.01218 | +0.02129 |
| 4 | cost_aware | 9 | paired | +0.01218 | +0.02129 |
| 4 | diversity_selection | 9 | paired | +0.02491 | +0.03052 |
| 4 | dynamic_selection | 9 | paired | +0.04500 | +0.05820 |
| 4 | equal_weights | 9 | paired | +0.01459 | +0.01774 |
| 4 | exhaustive_selection | 9 | paired | +0.02491 | +0.03052 |
| 4 | forward_selection | 9 | paired | +0.02491 | +0.03052 |
| 4 | learned_weights | 9 | paired | +0.01076 | +0.01490 |
| 4 | stacking | 9 | paired | +0.04954 | +0.08517 |
| 4 | threshold | 9 | paired | +0.01459 | +0.01774 |
| 4 | top_k | 9 | paired | +0.02491 | +0.03052 |
| 5 | – | 7 | paired | +0.00363 | +0.01136 |
| 6 | backward_elimination | 7 | paired | +0.02835 | +0.04187 |
| 6 | best_party | 7 | paired | +0.02835 | +0.04187 |
| 6 | cost_aware | 7 | paired | +0.02835 | +0.04187 |
| 6 | diversity_selection | 7 | paired | +0.02835 | +0.04187 |
| 6 | dynamic_selection | 7 | paired | +0.02542 | +0.03903 |
| 6 | equal_weights | 7 | paired | +0.01429 | +0.01987 |
| 6 | exhaustive_selection | 7 | paired | +0.02835 | +0.04187 |
| 6 | forward_selection | 7 | paired | +0.02835 | +0.04187 |
| 6 | learned_weights | 7 | paired | +0.02772 | +0.03974 |
| 6 | stacking | 7 | paired | +0.01882 | +0.06388 |
| 6 | threshold | 7 | paired | +0.02092 | +0.03123 |
| 6 | top_k | 7 | paired | +0.02835 | +0.04187 |
| 8 | – | 9 | paired | +0.01218 | +0.02129 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02407 | +0.03501 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02407 | +0.03501 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01974 | +0.02673 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00939 | -0.00639 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.03781 | +0.07973 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02407 | +0.03501 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.03551 | +0.04897 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01983 | +0.03194 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01321 | +0.01727 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01983 | +0.03194 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02407 | +0.03501 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02566 | +0.03454 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02052 | +0.02981 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1690 | – | backward_elimination 0.0243, best_party 0.0257, cost_aware 0.0485, diversity_selection 0.0483, dynamic_selection 0.0631, equal_weights 0.2011, exhaustive_selection 0.0376, forward_selection 0.0577, learned_weights 0.1325, stacking 0.0700, threshold 0.0867, top_k 0.0474 | 6389760 | – |
| 2 | – | – | 0.0255 | 0.0222 | – | 135168 | – |
| 3 | – | – | 0.2490 | 0.0386 | – | – | – |
| 4 | – | – | 0.1731 | – | backward_elimination 0.0832, best_party 0.0705, cost_aware 0.1829, diversity_selection 0.0417, dynamic_selection 0.0800, equal_weights 0.0726, exhaustive_selection 0.0647, forward_selection 0.0373, learned_weights 0.0973, stacking 0.0767, threshold 0.0976, top_k 0.0743 | 6414336 | – |
| 5 | – | – | 0.0167 | 0.0222 | – | 176128 | – |
| 6 | – | – | 0.1821 | – | backward_elimination 0.0442, best_party 0.0422, cost_aware 0.0308, diversity_selection 0.0385, dynamic_selection 0.0993, equal_weights 0.1151, exhaustive_selection 0.0343, forward_selection 0.0458, learned_weights 0.1156, stacking 0.2073, threshold 0.0891, top_k 0.0347 | 6889472 | – |
| 7 | – | – | 0.0987 | 0.0252 | – | – | – |
| 8 | – | – | 0.0166 | 0.0214 | – | 20480 | – |
| 9 | – | – | 0.2134 | 0.0368 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
