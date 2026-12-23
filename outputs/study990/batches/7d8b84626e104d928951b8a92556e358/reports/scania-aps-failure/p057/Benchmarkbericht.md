# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79018 | 0.97288 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78544 | 0.97169 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78544 | 0.97169 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79018 | 0.97288 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79707 | 0.97700 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78795 | 0.97150 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79018 | 0.97288 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79018 | 0.97288 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78959 | 0.97275 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78795 | 0.97150 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78797 | 0.97175 |
| 2 | scania-aps-failure | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78544 | 0.97169 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78034 | 0.97037 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.77187 | 0.96775 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.77187 | 0.96775 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78034 | 0.97037 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79866 | 0.97637 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.77897 | 0.96962 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78034 | 0.97037 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78034 | 0.97037 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78137 | 0.97044 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49407 | 0.97656 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.77897 | 0.96962 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78034 | 0.97037 |
| 4 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 5 | scania-aps-failure | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.73528 | 0.95519 |
| 6 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78781 | 0.97106 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.77592 | 0.97088 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78923 | 0.97219 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78923 | 0.97219 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79086 | 0.97681 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78781 | 0.97106 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78923 | 0.97219 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78923 | 0.97219 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78583 | 0.97194 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49407 | 0.97656 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78781 | 0.97106 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78923 | 0.97219 |
| 8 | scania-aps-failure | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.76623 | 0.96625 |
| 9 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | +0.02281 | +0.00738 |
| 1 | best_party | 6 | paired | +0.01808 | +0.00619 |
| 1 | cost_aware | 6 | paired | +0.01808 | +0.00619 |
| 1 | diversity_selection | 6 | paired | +0.02281 | +0.00738 |
| 1 | dynamic_selection | 6 | paired | +0.02971 | +0.01150 |
| 1 | equal_weights | 6 | paired | +0.02058 | +0.00600 |
| 1 | exhaustive_selection | 6 | paired | +0.02281 | +0.00738 |
| 1 | forward_selection | 6 | paired | +0.02281 | +0.00738 |
| 1 | learned_weights | 6 | paired | +0.02223 | +0.00725 |
| 1 | stacking | 6 | paired | -0.27330 | +0.01106 |
| 1 | threshold | 6 | paired | +0.02058 | +0.00600 |
| 1 | top_k | 6 | paired | +0.02061 | +0.00625 |
| 2 | – | 6 | paired | +0.01808 | +0.00619 |
| 3 | backward_elimination | 9 | paired | +0.01874 | +0.00650 |
| 3 | best_party | 9 | paired | +0.01027 | +0.00387 |
| 3 | cost_aware | 9 | paired | +0.01027 | +0.00387 |
| 3 | diversity_selection | 9 | paired | +0.01874 | +0.00650 |
| 3 | dynamic_selection | 9 | paired | +0.03707 | +0.01250 |
| 3 | equal_weights | 9 | paired | +0.01737 | +0.00575 |
| 3 | exhaustive_selection | 9 | paired | +0.01874 | +0.00650 |
| 3 | forward_selection | 9 | paired | +0.01874 | +0.00650 |
| 3 | learned_weights | 9 | paired | +0.01977 | +0.00656 |
| 3 | stacking | 9 | paired | -0.26753 | +0.01269 |
| 3 | threshold | 9 | paired | +0.01737 | +0.00575 |
| 3 | top_k | 9 | paired | +0.01874 | +0.00650 |
| 5 | – | 9 | paired | -0.02632 | -0.00869 |
| 7 | backward_elimination | 4 | paired | +0.02529 | +0.00694 |
| 7 | best_party | 4 | paired | +0.01340 | +0.00675 |
| 7 | cost_aware | 4 | paired | +0.02671 | +0.00806 |
| 7 | diversity_selection | 4 | paired | +0.02671 | +0.00806 |
| 7 | dynamic_selection | 4 | paired | +0.02833 | +0.01269 |
| 7 | equal_weights | 4 | paired | +0.02529 | +0.00694 |
| 7 | exhaustive_selection | 4 | paired | +0.02671 | +0.00806 |
| 7 | forward_selection | 4 | paired | +0.02671 | +0.00806 |
| 7 | learned_weights | 4 | paired | +0.02330 | +0.00781 |
| 7 | stacking | 4 | paired | -0.26845 | +0.01244 |
| 7 | threshold | 4 | paired | +0.02529 | +0.00694 |
| 7 | top_k | 4 | paired | +0.02671 | +0.00806 |
| 8 | – | 4 | paired | +0.00371 | +0.00213 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02276 | +0.00731 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02108 | +0.00623 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01392 | +0.00560 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01835 | +0.00604 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02177 | +0.00721 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02276 | +0.00731 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02228 | +0.00694 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02276 | +0.00731 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02108 | +0.00623 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.03170 | +0.01223 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02202 | +0.00694 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00151 | -0.00013 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2511 | – | backward_elimination 0.2872, best_party 0.0931, cost_aware 0.0898, diversity_selection 0.2576, dynamic_selection 0.4533, equal_weights 0.5498, exhaustive_selection 0.2481, forward_selection 0.2928, learned_weights 0.4620, stacking 0.4053, threshold 0.5083, top_k 0.4420 | 24174592 | – |
| 2 | – | – | 0.0469 | 0.1285 | – | 4530176 | – |
| 3 | – | – | 1.2811 | – | backward_elimination 0.1974, best_party 0.0811, cost_aware 0.0906, diversity_selection 0.2666, dynamic_selection 0.3679, equal_weights 0.4808, exhaustive_selection 0.2215, forward_selection 0.1985, learned_weights 0.3471, stacking 0.3458, threshold 0.3321, top_k 0.1899 | 22999040 | – |
| 4 | – | – | 1.7681 | 0.2918 | – | – | – |
| 5 | – | – | 0.0763 | 0.1941 | – | 5361664 | – |
| 6 | – | – | 1.9017 | 0.2664 | – | – | – |
| 7 | – | – | 1.0954 | – | backward_elimination 0.4864, best_party 0.0882, cost_aware 0.1436, diversity_selection 0.2456, dynamic_selection 0.5391, equal_weights 0.4290, exhaustive_selection 0.1294, forward_selection 0.1711, learned_weights 0.4266, stacking 0.3613, threshold 0.3747, top_k 0.1645 | 23965696 | – |
| 8 | – | – | 0.0484 | 0.1078 | – | 4567040 | – |
| 9 | – | – | 1.6783 | 0.4076 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
