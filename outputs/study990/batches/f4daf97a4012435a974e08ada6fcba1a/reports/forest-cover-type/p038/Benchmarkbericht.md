# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16274 | 0.15900 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16274 | 0.15900 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16274 | 0.15900 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16274 | 0.15900 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.14885 | 0.16262 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.12537 | 0.12503 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16274 | 0.15900 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16274 | 0.15900 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16288 | 0.15909 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.27444 | 0.62788 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16274 | 0.15900 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16274 | 0.15900 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.17252 | 0.17242 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.15000 | 0.12009 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.15000 | 0.12009 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.17252 | 0.17242 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16583 | 0.18949 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.17252 | 0.17242 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.17252 | 0.17242 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.17252 | 0.17242 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.15343 | 0.12088 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.30226 | 0.61714 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.15000 | 0.12009 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.17252 | 0.17242 |
| 3 | forest-cover-type | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.11169 | 0.11443 |
| 4 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 5 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.13839 | 0.15313 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.11790 | 0.09430 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.11790 | 0.09430 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.13839 | 0.15313 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.13857 | 0.16198 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.13839 | 0.15313 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.13839 | 0.15313 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.13839 | 0.15313 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.12507 | 0.09531 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.27154 | 0.62663 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.11790 | 0.09430 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.13839 | 0.15313 |
| 7 | forest-cover-type | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.07227 | 0.09032 |
| 8 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |
| 9 | forest-cover-type | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.05620 | 0.05144 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.03443 | +0.07020 |
| 1 | best_party | 5 | paired | +0.03443 | +0.07020 |
| 1 | cost_aware | 5 | paired | +0.03443 | +0.07020 |
| 1 | diversity_selection | 5 | paired | +0.03443 | +0.07020 |
| 1 | dynamic_selection | 5 | paired | +0.02053 | +0.07383 |
| 1 | equal_weights | 5 | paired | -0.00295 | +0.03624 |
| 1 | exhaustive_selection | 5 | paired | +0.03443 | +0.07020 |
| 1 | forward_selection | 5 | paired | +0.03443 | +0.07020 |
| 1 | learned_weights | 5 | paired | +0.03457 | +0.07030 |
| 1 | stacking | 5 | paired | +0.14612 | +0.53908 |
| 1 | threshold | 5 | paired | +0.03443 | +0.07020 |
| 1 | top_k | 5 | paired | +0.03443 | +0.07020 |
| 2 | backward_elimination | 4 | paired | +0.04771 | +0.08559 |
| 2 | best_party | 4 | paired | +0.02520 | +0.03326 |
| 2 | cost_aware | 4 | paired | +0.02520 | +0.03326 |
| 2 | diversity_selection | 4 | paired | +0.04771 | +0.08559 |
| 2 | dynamic_selection | 4 | paired | +0.04103 | +0.10266 |
| 2 | equal_weights | 4 | paired | +0.04771 | +0.08559 |
| 2 | exhaustive_selection | 4 | paired | +0.04771 | +0.08559 |
| 2 | forward_selection | 4 | paired | +0.04771 | +0.08559 |
| 2 | learned_weights | 4 | paired | +0.02863 | +0.03405 |
| 2 | stacking | 4 | paired | +0.17745 | +0.53030 |
| 2 | threshold | 4 | paired | +0.02520 | +0.03326 |
| 2 | top_k | 4 | paired | +0.04771 | +0.08559 |
| 3 | – | 4 | paired | -0.01312 | +0.02760 |
| 6 | backward_elimination | 8 | paired | +0.00929 | +0.06348 |
| 6 | best_party | 8 | paired | -0.01120 | +0.00466 |
| 6 | cost_aware | 8 | paired | -0.01120 | +0.00466 |
| 6 | diversity_selection | 8 | paired | +0.00929 | +0.06348 |
| 6 | dynamic_selection | 8 | paired | +0.00947 | +0.07234 |
| 6 | equal_weights | 8 | paired | +0.00929 | +0.06348 |
| 6 | exhaustive_selection | 8 | paired | +0.00929 | +0.06348 |
| 6 | forward_selection | 8 | paired | +0.00929 | +0.06348 |
| 6 | learned_weights | 8 | paired | -0.00403 | +0.00566 |
| 6 | stacking | 8 | paired | +0.14245 | +0.53698 |
| 6 | threshold | 8 | paired | -0.01120 | +0.00466 |
| 6 | top_k | 8 | paired | +0.00929 | +0.06348 |
| 7 | – | 8 | paired | -0.05683 | +0.00068 |
| 9 | – | 5 | paired | -0.07211 | -0.03735 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01614 | +0.03604 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01972 | +0.03667 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.03048 | +0.07309 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.15534 | +0.53546 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.03048 | +0.07309 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04735 | -0.00302 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.03048 | +0.07309 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.03048 | +0.07309 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01614 | +0.03604 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.03048 | +0.07309 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02368 | +0.08294 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01802 | +0.06177 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01614 | +0.03604 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.9290 | – | backward_elimination 0.9299, best_party 0.8433, cost_aware 0.8501, diversity_selection 0.8731, dynamic_selection 1.4888, equal_weights 1.4200, exhaustive_selection 0.7225, forward_selection 0.7588, learned_weights 1.4842, stacking 1.5102, threshold 0.7818, top_k 1.0464 | 19890176 | – |
| 2 | – | – | 2.0072 | – | backward_elimination 1.7068, best_party 1.0074, cost_aware 0.8579, diversity_selection 1.9602, dynamic_selection 1.8201, equal_weights 1.7230, exhaustive_selection 1.6737, forward_selection 1.6821, learned_weights 1.5465, stacking 1.4275, threshold 0.6556, top_k 1.6599 | 25620480 | – |
| 3 | – | – | 0.1714 | 1.0144 | – | 18739200 | – |
| 4 | – | – | 2.5008 | 1.4971 | – | – | – |
| 5 | – | – | 2.9450 | 1.2039 | – | – | – |
| 6 | – | – | 2.1818 | – | backward_elimination 1.5240, best_party 0.8041, cost_aware 0.8056, diversity_selection 1.4665, dynamic_selection 1.6215, equal_weights 1.4550, exhaustive_selection 1.8855, forward_selection 1.4939, learned_weights 1.4183, stacking 1.6921, threshold 0.8909, top_k 1.7136 | 20606976 | – |
| 7 | – | – | 0.2759 | 1.3032 | – | 13185024 | – |
| 8 | – | – | 2.6578 | 1.4780 | – | – | – |
| 9 | – | – | 0.1903 | 1.1810 | – | 11669504 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
