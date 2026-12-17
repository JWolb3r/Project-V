# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 2 | scania-aps-failure | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.76120 | 0.96406 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77596 | 0.96856 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77596 | 0.96856 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77596 | 0.96856 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.78061 | 0.96906 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.78752 | 0.97181 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.78061 | 0.96906 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77596 | 0.96856 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77596 | 0.96856 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77507 | 0.96844 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.78061 | 0.96906 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77596 | 0.96856 |
| 4 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 5 | scania-aps-failure | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.76809 | 0.96569 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77216 | 0.96700 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.76736 | 0.96569 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.76736 | 0.96569 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77216 | 0.96700 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.78671 | 0.97081 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77216 | 0.96700 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77216 | 0.96700 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77216 | 0.96700 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.76664 | 0.96550 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77216 | 0.96700 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77216 | 0.96700 |
| 7 | scania-aps-failure | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.76736 | 0.96569 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77631 | 0.96794 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.76809 | 0.96569 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.76809 | 0.96569 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77631 | 0.96794 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.78452 | 0.97056 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77631 | 0.96794 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77631 | 0.96794 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77631 | 0.96794 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77027 | 0.96606 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77631 | 0.96794 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77631 | 0.96794 |
| 9 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.00617 | -0.00144 |
| 3 | backward_elimination | 4 | paired | +0.00860 | +0.00306 |
| 3 | best_party | 4 | paired | +0.00860 | +0.00306 |
| 3 | cost_aware | 4 | paired | +0.00860 | +0.00306 |
| 3 | diversity_selection | 4 | paired | +0.01325 | +0.00356 |
| 3 | dynamic_selection | 4 | paired | +0.02015 | +0.00631 |
| 3 | equal_weights | 4 | paired | +0.01325 | +0.00356 |
| 3 | exhaustive_selection | 4 | paired | +0.00860 | +0.00306 |
| 3 | forward_selection | 4 | paired | +0.00860 | +0.00306 |
| 3 | learned_weights | 4 | paired | +0.00771 | +0.00294 |
| 3 | stacking | 4 | paired | -0.27330 | +0.01106 |
| 3 | threshold | 4 | paired | +0.01325 | +0.00356 |
| 3 | top_k | 4 | paired | +0.00860 | +0.00306 |
| 5 | – | 1 | paired | +0.00556 | +0.00156 |
| 6 | backward_elimination | 9 | paired | +0.01056 | +0.00312 |
| 6 | best_party | 9 | paired | +0.00577 | +0.00181 |
| 6 | cost_aware | 9 | paired | +0.00577 | +0.00181 |
| 6 | diversity_selection | 9 | paired | +0.01056 | +0.00312 |
| 6 | dynamic_selection | 9 | paired | +0.02511 | +0.00694 |
| 6 | equal_weights | 9 | paired | +0.01056 | +0.00312 |
| 6 | exhaustive_selection | 9 | paired | +0.01056 | +0.00312 |
| 6 | forward_selection | 9 | paired | +0.01056 | +0.00312 |
| 6 | learned_weights | 9 | paired | +0.00504 | +0.00162 |
| 6 | stacking | 9 | paired | -0.26753 | +0.01269 |
| 6 | threshold | 9 | paired | +0.01056 | +0.00312 |
| 6 | top_k | 9 | paired | +0.01056 | +0.00312 |
| 7 | – | 9 | paired | +0.00577 | +0.00181 |
| 8 | backward_elimination | 1 | paired | +0.01378 | +0.00381 |
| 8 | best_party | 1 | paired | +0.00556 | +0.00156 |
| 8 | cost_aware | 1 | paired | +0.00556 | +0.00156 |
| 8 | diversity_selection | 1 | paired | +0.01378 | +0.00381 |
| 8 | dynamic_selection | 1 | paired | +0.02199 | +0.00644 |
| 8 | equal_weights | 1 | paired | +0.01378 | +0.00381 |
| 8 | exhaustive_selection | 1 | paired | +0.01378 | +0.00381 |
| 8 | forward_selection | 1 | paired | +0.01378 | +0.00381 |
| 8 | learned_weights | 1 | paired | +0.00774 | +0.00194 |
| 8 | stacking | 1 | paired | -0.26845 | +0.01244 |
| 8 | threshold | 1 | paired | +0.01378 | +0.00381 |
| 8 | top_k | 1 | paired | +0.01378 | +0.00381 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01098 | +0.00333 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01253 | +0.00350 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01253 | +0.00350 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01098 | +0.00333 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00664 | +0.00215 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00664 | +0.00215 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00172 | +0.00065 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00683 | +0.00217 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01253 | +0.00350 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01098 | +0.00333 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02242 | +0.00656 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01098 | +0.00333 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.6076 | 0.3650 | – | – | – |
| 2 | – | – | 0.0378 | 0.1828 | – | 4399104 | – |
| 3 | – | – | 0.5886 | – | backward_elimination 0.1316, best_party 0.1557, cost_aware 0.1375, diversity_selection 0.2685, dynamic_selection 0.3574, equal_weights 0.3560, exhaustive_selection 0.2339, forward_selection 0.1499, learned_weights 0.2904, stacking 0.2857, threshold 0.4489, top_k 0.1925 | 24424448 | – |
| 4 | – | – | 1.5635 | 0.3215 | – | – | – |
| 5 | – | – | 0.0560 | 0.1991 | – | 4198400 | – |
| 6 | – | – | 0.6247 | – | backward_elimination 0.3214, best_party 0.1591, cost_aware 0.2258, diversity_selection 0.3198, dynamic_selection 0.3549, equal_weights 0.2960, exhaustive_selection 0.2708, forward_selection 0.4051, learned_weights 0.3087, stacking 0.2832, threshold 0.2865, top_k 0.3672 | 24002560 | – |
| 7 | – | – | 0.0403 | 0.1622 | – | 5824512 | – |
| 8 | – | – | 0.5628 | – | backward_elimination 0.2771, best_party 0.1429, cost_aware 0.1482, diversity_selection 0.2978, dynamic_selection 0.3179, equal_weights 0.3406, exhaustive_selection 0.2833, forward_selection 0.3056, learned_weights 0.4319, stacking 0.3233, threshold 0.3370, top_k 0.4615 | 24674304 | – |
| 9 | – | – | 1.5240 | 0.3833 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
