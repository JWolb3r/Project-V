# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77496 | 0.96788 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.78096 | 0.97000 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77518 | 0.96900 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77518 | 0.96900 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.78096 | 0.97000 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.79288 | 0.97431 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77938 | 0.96937 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.78096 | 0.97000 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.78096 | 0.97000 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77492 | 0.96894 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77938 | 0.96937 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.78096 | 0.97000 |
| 3 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 4 | scania-aps-failure | naive_bayes | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.76564 | 0.96581 |
| 5 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77518 | 0.96775 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77198 | 0.96650 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77198 | 0.96650 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77518 | 0.96775 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.79152 | 0.97300 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77858 | 0.96875 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77518 | 0.96775 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77518 | 0.96775 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77832 | 0.96869 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77858 | 0.96875 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77858 | 0.96875 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.78326 | 0.96969 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.76983 | 0.96688 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.76983 | 0.96688 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.78326 | 0.96969 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.79746 | 0.97431 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77605 | 0.96788 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.78326 | 0.96969 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.78326 | 0.96969 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77584 | 0.96800 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77605 | 0.96788 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.78326 | 0.96969 |
| 8 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |
| 9 | scania-aps-failure | naive_bayes | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.76983 | 0.96688 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | +0.01244 | +0.00375 |
| 2 | backward_elimination | 5 | paired | +0.01359 | +0.00450 |
| 2 | best_party | 5 | paired | +0.00781 | +0.00350 |
| 2 | cost_aware | 5 | paired | +0.00781 | +0.00350 |
| 2 | diversity_selection | 5 | paired | +0.01359 | +0.00450 |
| 2 | dynamic_selection | 5 | paired | +0.02551 | +0.00881 |
| 2 | equal_weights | 5 | paired | +0.01202 | +0.00387 |
| 2 | exhaustive_selection | 5 | paired | +0.01359 | +0.00450 |
| 2 | forward_selection | 5 | paired | +0.01359 | +0.00450 |
| 2 | learned_weights | 5 | paired | +0.00755 | +0.00344 |
| 2 | stacking | 5 | paired | -0.27330 | +0.01106 |
| 2 | threshold | 5 | paired | +0.01202 | +0.00387 |
| 2 | top_k | 5 | paired | +0.01359 | +0.00450 |
| 4 | – | 5 | paired | -0.00172 | +0.00031 |
| 6 | backward_elimination | 3 | paired | +0.01266 | +0.00362 |
| 6 | best_party | 3 | paired | +0.00946 | +0.00238 |
| 6 | cost_aware | 3 | paired | +0.00946 | +0.00238 |
| 6 | diversity_selection | 3 | paired | +0.01266 | +0.00362 |
| 6 | dynamic_selection | 3 | paired | +0.02900 | +0.00887 |
| 6 | equal_weights | 3 | paired | +0.01606 | +0.00462 |
| 6 | exhaustive_selection | 3 | paired | +0.01266 | +0.00362 |
| 6 | forward_selection | 3 | paired | +0.01266 | +0.00362 |
| 6 | learned_weights | 3 | paired | +0.01579 | +0.00456 |
| 6 | stacking | 3 | paired | -0.26845 | +0.01244 |
| 6 | threshold | 3 | paired | +0.01606 | +0.00462 |
| 6 | top_k | 3 | paired | +0.01606 | +0.00462 |
| 7 | backward_elimination | 8 | paired | +0.02167 | +0.00581 |
| 7 | best_party | 8 | paired | +0.00823 | +0.00300 |
| 7 | cost_aware | 8 | paired | +0.00823 | +0.00300 |
| 7 | diversity_selection | 8 | paired | +0.02167 | +0.00581 |
| 7 | dynamic_selection | 8 | paired | +0.03586 | +0.01044 |
| 7 | equal_weights | 8 | paired | +0.01446 | +0.00400 |
| 7 | exhaustive_selection | 8 | paired | +0.02167 | +0.00581 |
| 7 | forward_selection | 8 | paired | +0.02167 | +0.00581 |
| 7 | learned_weights | 8 | paired | +0.01424 | +0.00412 |
| 7 | stacking | 8 | paired | -0.26753 | +0.01269 |
| 7 | threshold | 8 | paired | +0.01446 | +0.00400 |
| 7 | top_k | 8 | paired | +0.02167 | +0.00581 |
| 9 | – | 8 | paired | +0.00823 | +0.00300 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01597 | +0.00465 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03012 | +0.00937 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01597 | +0.00465 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00850 | +0.00296 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01253 | +0.00404 |
| naive_bayes | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00632 | +0.00235 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01418 | +0.00417 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01597 | +0.00465 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01597 | +0.00465 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01418 | +0.00417 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00850 | +0.00296 |
| naive_bayes | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01710 | +0.00498 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0351 | 0.1264 | – | 3801088 | – |
| 2 | – | – | 0.6015 | – | backward_elimination 0.2297, best_party 0.1090, cost_aware 0.0851, diversity_selection 0.2236, dynamic_selection 0.2593, equal_weights 0.3544, exhaustive_selection 0.2313, forward_selection 0.2167, learned_weights 0.3034, stacking 0.3207, threshold 0.3611, top_k 0.2142 | 24756224 | – |
| 3 | – | – | 1.4649 | 0.3092 | – | – | – |
| 4 | – | – | 0.0339 | 0.1412 | – | 5279744 | – |
| 5 | – | – | 1.4499 | 0.2981 | – | – | – |
| 6 | – | – | 0.7347 | – | backward_elimination 0.1932, best_party 0.0896, cost_aware 0.0914, diversity_selection 0.2020, dynamic_selection 0.5113, equal_weights 0.2908, exhaustive_selection 0.2034, forward_selection 0.1962, learned_weights 0.5001, stacking 0.3075, threshold 0.2902, top_k 0.3306 | 23879680 | – |
| 7 | – | – | 0.6339 | – | backward_elimination 0.2362, best_party 0.0932, cost_aware 0.1877, diversity_selection 0.2853, dynamic_selection 0.2884, equal_weights 0.4051, exhaustive_selection 0.2340, forward_selection 0.2375, learned_weights 0.3476, stacking 0.3053, threshold 0.3308, top_k 0.3457 | 23343104 | – |
| 8 | – | – | 1.2600 | 0.3937 | – | – | – |
| 9 | – | – | 0.0398 | 0.1449 | – | 5091328 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
