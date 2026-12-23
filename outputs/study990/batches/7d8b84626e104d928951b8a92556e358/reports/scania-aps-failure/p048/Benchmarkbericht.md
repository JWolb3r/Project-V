# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77930 | 0.96875 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.76870 | 0.96594 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.76870 | 0.96594 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77930 | 0.96875 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78732 | 0.97325 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77930 | 0.96875 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77930 | 0.96875 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77930 | 0.96875 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77930 | 0.96875 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77930 | 0.96875 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77930 | 0.96875 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78232 | 0.97031 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77590 | 0.96944 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77590 | 0.96944 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78232 | 0.97031 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.79095 | 0.97400 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78818 | 0.97106 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78232 | 0.97031 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78232 | 0.97031 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78790 | 0.97100 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49407 | 0.97656 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78818 | 0.97106 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78232 | 0.97031 |
| 3 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 4 | scania-aps-failure | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.76870 | 0.96594 |
| 5 | scania-aps-failure | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77530 | 0.96831 |
| 6 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77738 | 0.96837 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77452 | 0.96813 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77452 | 0.96813 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77738 | 0.96837 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.79427 | 0.97381 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77445 | 0.96775 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77738 | 0.96837 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77738 | 0.96837 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77507 | 0.96781 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49407 | 0.97656 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77445 | 0.96775 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77738 | 0.96837 |
| 8 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |
| 9 | scania-aps-failure | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.76354 | 0.96469 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.01678 | +0.00462 |
| 1 | best_party | 3 | paired | +0.00617 | +0.00181 |
| 1 | cost_aware | 3 | paired | +0.00617 | +0.00181 |
| 1 | diversity_selection | 3 | paired | +0.01678 | +0.00462 |
| 1 | dynamic_selection | 3 | paired | +0.02479 | +0.00912 |
| 1 | equal_weights | 3 | paired | +0.01678 | +0.00462 |
| 1 | exhaustive_selection | 3 | paired | +0.01678 | +0.00462 |
| 1 | forward_selection | 3 | paired | +0.01678 | +0.00462 |
| 1 | learned_weights | 3 | paired | +0.01678 | +0.00462 |
| 1 | stacking | 3 | paired | -0.26845 | +0.01244 |
| 1 | threshold | 3 | paired | +0.01678 | +0.00462 |
| 1 | top_k | 3 | paired | +0.01678 | +0.00462 |
| 2 | backward_elimination | 6 | paired | +0.01495 | +0.00481 |
| 2 | best_party | 6 | paired | +0.00853 | +0.00394 |
| 2 | cost_aware | 6 | paired | +0.00853 | +0.00394 |
| 2 | diversity_selection | 6 | paired | +0.01495 | +0.00481 |
| 2 | dynamic_selection | 6 | paired | +0.02358 | +0.00850 |
| 2 | equal_weights | 6 | paired | +0.02081 | +0.00556 |
| 2 | exhaustive_selection | 6 | paired | +0.01495 | +0.00481 |
| 2 | forward_selection | 6 | paired | +0.01495 | +0.00481 |
| 2 | learned_weights | 6 | paired | +0.02053 | +0.00550 |
| 2 | stacking | 6 | paired | -0.27330 | +0.01106 |
| 2 | threshold | 6 | paired | +0.02081 | +0.00556 |
| 2 | top_k | 6 | paired | +0.01495 | +0.00481 |
| 4 | – | 3 | paired | +0.00617 | +0.00181 |
| 5 | – | 6 | paired | +0.00793 | +0.00281 |
| 7 | backward_elimination | 8 | paired | +0.01579 | +0.00450 |
| 7 | best_party | 8 | paired | +0.01293 | +0.00425 |
| 7 | cost_aware | 8 | paired | +0.01293 | +0.00425 |
| 7 | diversity_selection | 8 | paired | +0.01579 | +0.00450 |
| 7 | dynamic_selection | 8 | paired | +0.03268 | +0.00994 |
| 7 | equal_weights | 8 | paired | +0.01286 | +0.00387 |
| 7 | exhaustive_selection | 8 | paired | +0.01579 | +0.00450 |
| 7 | forward_selection | 8 | paired | +0.01579 | +0.00450 |
| 7 | learned_weights | 8 | paired | +0.01348 | +0.00394 |
| 7 | stacking | 8 | paired | -0.26753 | +0.01269 |
| 7 | threshold | 8 | paired | +0.01286 | +0.00387 |
| 7 | top_k | 8 | paired | +0.01579 | +0.00450 |
| 9 | – | 8 | paired | +0.00195 | +0.00081 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01584 | +0.00465 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01584 | +0.00465 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00921 | +0.00333 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01682 | +0.00469 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01584 | +0.00465 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00921 | +0.00333 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00535 | +0.00181 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01693 | +0.00469 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01584 | +0.00465 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02702 | +0.00919 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01584 | +0.00465 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01682 | +0.00469 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7192 | – | backward_elimination 0.3094, best_party 0.1144, cost_aware 0.1318, diversity_selection 0.3416, dynamic_selection 0.3721, equal_weights 0.3067, exhaustive_selection 0.3290, forward_selection 0.3124, learned_weights 0.3596, stacking 0.2691, threshold 0.3705, top_k 0.4046 | 24752128 | – |
| 2 | – | – | 0.7692 | – | backward_elimination 0.3256, best_party 0.0886, cost_aware 0.0948, diversity_selection 0.2019, dynamic_selection 0.3289, equal_weights 0.3342, exhaustive_selection 0.2088, forward_selection 0.1947, learned_weights 0.3049, stacking 0.3111, threshold 0.3789, top_k 0.1933 | 23982080 | – |
| 3 | – | – | 1.6449 | 0.3347 | – | – | – |
| 4 | – | – | 0.0380 | 0.1454 | – | 4546560 | – |
| 5 | – | – | 0.0410 | 0.1803 | – | 4620288 | – |
| 6 | – | – | 1.6237 | 0.3195 | – | – | – |
| 7 | – | – | 0.7418 | – | backward_elimination 0.3217, best_party 0.0946, cost_aware 0.1234, diversity_selection 0.1775, dynamic_selection 0.2668, equal_weights 0.3432, exhaustive_selection 0.1964, forward_selection 0.2143, learned_weights 0.3312, stacking 0.3056, threshold 0.4524, top_k 0.1883 | 23494656 | – |
| 8 | – | – | 1.6161 | 0.4436 | – | – | – |
| 9 | – | – | 0.0324 | 0.1666 | – | 5582848 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
