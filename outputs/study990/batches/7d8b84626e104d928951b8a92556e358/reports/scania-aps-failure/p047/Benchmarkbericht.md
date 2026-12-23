# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77930 | 0.96875 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.76870 | 0.96594 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.76870 | 0.96594 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77930 | 0.96875 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78732 | 0.97325 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77930 | 0.96875 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77930 | 0.96875 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77930 | 0.96875 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77930 | 0.96875 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77930 | 0.96875 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77930 | 0.96875 |
| 2 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77738 | 0.96837 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77452 | 0.96813 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77452 | 0.96813 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77738 | 0.96837 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.79427 | 0.97381 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77445 | 0.96775 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77738 | 0.96837 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77738 | 0.96837 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77507 | 0.96781 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49407 | 0.97656 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77445 | 0.96775 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77738 | 0.96837 |
| 4 | scania-aps-failure | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.76354 | 0.96469 |
| 5 | scania-aps-failure | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77530 | 0.96831 |
| 6 | scania-aps-failure | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.76870 | 0.96594 |
| 7 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 8 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78232 | 0.97031 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77590 | 0.96944 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77590 | 0.96944 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78232 | 0.97031 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.79095 | 0.97400 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78818 | 0.97106 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78232 | 0.97031 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78232 | 0.97031 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78790 | 0.97100 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49407 | 0.97656 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78818 | 0.97106 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78232 | 0.97031 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.01678 | +0.00462 |
| 1 | best_party | 2 | paired | +0.00617 | +0.00181 |
| 1 | cost_aware | 2 | paired | +0.00617 | +0.00181 |
| 1 | diversity_selection | 2 | paired | +0.01678 | +0.00462 |
| 1 | dynamic_selection | 2 | paired | +0.02479 | +0.00912 |
| 1 | equal_weights | 2 | paired | +0.01678 | +0.00462 |
| 1 | exhaustive_selection | 2 | paired | +0.01678 | +0.00462 |
| 1 | forward_selection | 2 | paired | +0.01678 | +0.00462 |
| 1 | learned_weights | 2 | paired | +0.01678 | +0.00462 |
| 1 | stacking | 2 | paired | -0.26845 | +0.01244 |
| 1 | threshold | 2 | paired | +0.01678 | +0.00462 |
| 1 | top_k | 2 | paired | +0.01678 | +0.00462 |
| 3 | backward_elimination | 8 | paired | +0.01579 | +0.00450 |
| 3 | best_party | 8 | paired | +0.01293 | +0.00425 |
| 3 | cost_aware | 8 | paired | +0.01293 | +0.00425 |
| 3 | diversity_selection | 8 | paired | +0.01579 | +0.00450 |
| 3 | dynamic_selection | 8 | paired | +0.03268 | +0.00994 |
| 3 | equal_weights | 8 | paired | +0.01286 | +0.00387 |
| 3 | exhaustive_selection | 8 | paired | +0.01579 | +0.00450 |
| 3 | forward_selection | 8 | paired | +0.01579 | +0.00450 |
| 3 | learned_weights | 8 | paired | +0.01348 | +0.00394 |
| 3 | stacking | 8 | paired | -0.26753 | +0.01269 |
| 3 | threshold | 8 | paired | +0.01286 | +0.00387 |
| 3 | top_k | 8 | paired | +0.01579 | +0.00450 |
| 4 | – | 8 | paired | +0.00195 | +0.00081 |
| 5 | – | 7 | paired | +0.00793 | +0.00281 |
| 6 | – | 2 | paired | +0.00617 | +0.00181 |
| 9 | backward_elimination | 7 | paired | +0.01495 | +0.00481 |
| 9 | best_party | 7 | paired | +0.00853 | +0.00394 |
| 9 | cost_aware | 7 | paired | +0.00853 | +0.00394 |
| 9 | diversity_selection | 7 | paired | +0.01495 | +0.00481 |
| 9 | dynamic_selection | 7 | paired | +0.02358 | +0.00850 |
| 9 | equal_weights | 7 | paired | +0.02081 | +0.00556 |
| 9 | exhaustive_selection | 7 | paired | +0.01495 | +0.00481 |
| 9 | forward_selection | 7 | paired | +0.01495 | +0.00481 |
| 9 | learned_weights | 7 | paired | +0.02053 | +0.00550 |
| 9 | stacking | 7 | paired | -0.27330 | +0.01106 |
| 9 | threshold | 7 | paired | +0.02081 | +0.00556 |
| 9 | top_k | 7 | paired | +0.01495 | +0.00481 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01584 | +0.00465 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01584 | +0.00465 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01584 | +0.00465 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01584 | +0.00465 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01584 | +0.00465 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00535 | +0.00181 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00921 | +0.00333 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00921 | +0.00333 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01682 | +0.00469 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01682 | +0.00469 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02702 | +0.00919 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01693 | +0.00469 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.26976 | +0.01206 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6764 | – | backward_elimination 0.4132, best_party 0.1119, cost_aware 0.1232, diversity_selection 0.6143, dynamic_selection 0.5658, equal_weights 0.4242, exhaustive_selection 0.5179, forward_selection 0.4257, learned_weights 0.3630, stacking 0.3369, threshold 0.2831, top_k 0.3216 | 24420352 | – |
| 2 | – | – | 1.5890 | 0.3968 | – | – | – |
| 3 | – | – | 0.8560 | – | backward_elimination 0.3229, best_party 0.1037, cost_aware 0.0982, diversity_selection 0.2212, dynamic_selection 0.2899, equal_weights 0.3343, exhaustive_selection 0.1982, forward_selection 0.2678, learned_weights 0.3379, stacking 0.4261, threshold 0.3474, top_k 0.2876 | 23445504 | – |
| 4 | – | – | 0.0326 | 0.1224 | – | 6840320 | – |
| 5 | – | – | 0.0306 | 0.2227 | – | 4571136 | – |
| 6 | – | – | 0.0885 | 0.1236 | – | 3760128 | – |
| 7 | – | – | 1.5710 | 0.3563 | – | – | – |
| 8 | – | – | 1.4973 | 0.6338 | – | – | – |
| 9 | – | – | 0.6260 | – | backward_elimination 0.4022, best_party 0.1001, cost_aware 0.1331, diversity_selection 0.2478, dynamic_selection 0.3013, equal_weights 0.2731, exhaustive_selection 0.2369, forward_selection 0.2085, learned_weights 0.2838, stacking 0.3525, threshold 0.4088, top_k 0.2240 | 24743936 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
