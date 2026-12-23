# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.76809 | 0.96569 |
| 2 | scania-aps-failure | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.76120 | 0.96406 |
| 3 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77596 | 0.96856 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77596 | 0.96856 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77596 | 0.96856 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.78061 | 0.96906 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.78752 | 0.97181 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.78061 | 0.96906 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77596 | 0.96856 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77596 | 0.96856 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77507 | 0.96844 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.78061 | 0.96906 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77596 | 0.96856 |
| 5 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77216 | 0.96700 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.76736 | 0.96569 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.76736 | 0.96569 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77216 | 0.96700 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.78671 | 0.97081 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77216 | 0.96700 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77216 | 0.96700 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77216 | 0.96700 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.76664 | 0.96550 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77216 | 0.96700 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77216 | 0.96700 |
| 7 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |
| 8 | scania-aps-failure | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.76736 | 0.96569 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77631 | 0.96794 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.76809 | 0.96569 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.76809 | 0.96569 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77631 | 0.96794 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.78452 | 0.97056 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77631 | 0.96794 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77631 | 0.96794 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77631 | 0.96794 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77027 | 0.96606 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77631 | 0.96794 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.77631 | 0.96794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | +0.00556 | +0.00156 |
| 2 | – | 5 | paired | -0.00617 | -0.00144 |
| 4 | backward_elimination | 5 | paired | +0.00860 | +0.00306 |
| 4 | best_party | 5 | paired | +0.00860 | +0.00306 |
| 4 | cost_aware | 5 | paired | +0.00860 | +0.00306 |
| 4 | diversity_selection | 5 | paired | +0.01325 | +0.00356 |
| 4 | dynamic_selection | 5 | paired | +0.02015 | +0.00631 |
| 4 | equal_weights | 5 | paired | +0.01325 | +0.00356 |
| 4 | exhaustive_selection | 5 | paired | +0.00860 | +0.00306 |
| 4 | forward_selection | 5 | paired | +0.00860 | +0.00306 |
| 4 | learned_weights | 5 | paired | +0.00771 | +0.00294 |
| 4 | stacking | 5 | paired | -0.27330 | +0.01106 |
| 4 | threshold | 5 | paired | +0.01325 | +0.00356 |
| 4 | top_k | 5 | paired | +0.00860 | +0.00306 |
| 6 | backward_elimination | 7 | paired | +0.01056 | +0.00312 |
| 6 | best_party | 7 | paired | +0.00577 | +0.00181 |
| 6 | cost_aware | 7 | paired | +0.00577 | +0.00181 |
| 6 | diversity_selection | 7 | paired | +0.01056 | +0.00312 |
| 6 | dynamic_selection | 7 | paired | +0.02511 | +0.00694 |
| 6 | equal_weights | 7 | paired | +0.01056 | +0.00312 |
| 6 | exhaustive_selection | 7 | paired | +0.01056 | +0.00312 |
| 6 | forward_selection | 7 | paired | +0.01056 | +0.00312 |
| 6 | learned_weights | 7 | paired | +0.00504 | +0.00162 |
| 6 | stacking | 7 | paired | -0.26753 | +0.01269 |
| 6 | threshold | 7 | paired | +0.01056 | +0.00312 |
| 6 | top_k | 7 | paired | +0.01056 | +0.00312 |
| 8 | – | 7 | paired | +0.00577 | +0.00181 |
| 9 | backward_elimination | 3 | paired | +0.01378 | +0.00381 |
| 9 | best_party | 3 | paired | +0.00556 | +0.00156 |
| 9 | cost_aware | 3 | paired | +0.00556 | +0.00156 |
| 9 | diversity_selection | 3 | paired | +0.01378 | +0.00381 |
| 9 | dynamic_selection | 3 | paired | +0.02199 | +0.00644 |
| 9 | equal_weights | 3 | paired | +0.01378 | +0.00381 |
| 9 | exhaustive_selection | 3 | paired | +0.01378 | +0.00381 |
| 9 | forward_selection | 3 | paired | +0.01378 | +0.00381 |
| 9 | learned_weights | 3 | paired | +0.00774 | +0.00194 |
| 9 | stacking | 3 | paired | -0.26845 | +0.01244 |
| 9 | threshold | 3 | paired | +0.01378 | +0.00381 |
| 9 | top_k | 3 | paired | +0.01378 | +0.00381 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01098 | +0.00333 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01098 | +0.00333 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01253 | +0.00350 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01253 | +0.00350 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00683 | +0.00217 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01253 | +0.00350 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02242 | +0.00656 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00664 | +0.00215 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00172 | +0.00065 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00664 | +0.00215 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01098 | +0.00333 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01098 | +0.00333 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0690 | 0.2309 | – | 4141056 | – |
| 2 | – | – | 0.0499 | 0.2156 | – | 5255168 | – |
| 3 | – | – | 1.7015 | 0.4421 | – | – | – |
| 4 | – | – | 0.9343 | – | backward_elimination 0.2411, best_party 0.1625, cost_aware 0.1373, diversity_selection 0.3748, dynamic_selection 0.3493, equal_weights 0.2773, exhaustive_selection 0.1740, forward_selection 0.1487, learned_weights 0.2915, stacking 0.2704, threshold 0.2574, top_k 0.1440 | 23060480 | – |
| 5 | – | – | 1.7859 | 0.3244 | – | – | – |
| 6 | – | – | 0.7321 | – | backward_elimination 0.2920, best_party 0.1816, cost_aware 0.1174, diversity_selection 0.2913, dynamic_selection 0.3948, equal_weights 0.3663, exhaustive_selection 0.3063, forward_selection 0.3953, learned_weights 0.4247, stacking 0.3468, threshold 0.5009, top_k 0.3327 | 24129536 | – |
| 7 | – | – | 1.8921 | 0.3607 | – | – | – |
| 8 | – | – | 0.0528 | 0.1971 | – | 5320704 | – |
| 9 | – | – | 0.6692 | – | backward_elimination 0.4143, best_party 0.1510, cost_aware 0.1401, diversity_selection 0.3053, dynamic_selection 0.2692, equal_weights 0.2987, exhaustive_selection 0.3593, forward_selection 0.3052, learned_weights 0.3440, stacking 0.3631, threshold 0.2922, top_k 0.3792 | 23826432 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
