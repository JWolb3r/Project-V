# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.76947 | 0.96725 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.76947 | 0.96725 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.76947 | 0.96725 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.76947 | 0.96725 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78516 | 0.97137 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.77614 | 0.96825 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.76947 | 0.96725 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.76947 | 0.96725 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.76896 | 0.96713 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.77614 | 0.96825 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.76947 | 0.96725 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78071 | 0.96900 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78071 | 0.96900 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78071 | 0.96900 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78071 | 0.96900 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78674 | 0.97131 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78078 | 0.96919 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78071 | 0.96900 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78071 | 0.96900 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78045 | 0.96894 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78078 | 0.96919 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78071 | 0.96900 |
| 3 | scania-aps-failure | naive_bayes | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.76947 | 0.96725 |
| 4 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 5 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.77043 | 0.96675 |
| 5 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.77043 | 0.96675 |
| 5 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.77043 | 0.96675 |
| 5 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.77043 | 0.96675 |
| 5 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78239 | 0.97050 |
| 5 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.77369 | 0.96756 |
| 5 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.77043 | 0.96675 |
| 5 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.77043 | 0.96675 |
| 5 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.77043 | 0.96675 |
| 5 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 5 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.77369 | 0.96756 |
| 5 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.77043 | 0.96675 |
| 6 | scania-aps-failure | naive_bayes | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.77043 | 0.96675 |
| 7 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 8 | scania-aps-failure | naive_bayes | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78071 | 0.96900 |
| 9 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.00694 | +0.00313 |
| 1 | best_party | 4 | paired | +0.00694 | +0.00313 |
| 1 | cost_aware | 4 | paired | +0.00694 | +0.00313 |
| 1 | diversity_selection | 4 | paired | +0.00694 | +0.00313 |
| 1 | dynamic_selection | 4 | paired | +0.02264 | +0.00725 |
| 1 | equal_weights | 4 | paired | +0.01362 | +0.00413 |
| 1 | exhaustive_selection | 4 | paired | +0.00694 | +0.00313 |
| 1 | forward_selection | 4 | paired | +0.00694 | +0.00313 |
| 1 | learned_weights | 4 | paired | +0.00644 | +0.00300 |
| 1 | stacking | 4 | paired | -0.26845 | +0.01244 |
| 1 | threshold | 4 | paired | +0.01362 | +0.00413 |
| 1 | top_k | 4 | paired | +0.00694 | +0.00313 |
| 2 | backward_elimination | 7 | paired | +0.01335 | +0.00350 |
| 2 | best_party | 7 | paired | +0.01335 | +0.00350 |
| 2 | cost_aware | 7 | paired | +0.01335 | +0.00350 |
| 2 | diversity_selection | 7 | paired | +0.01335 | +0.00350 |
| 2 | dynamic_selection | 7 | paired | +0.01937 | +0.00581 |
| 2 | equal_weights | 7 | paired | +0.01341 | +0.00369 |
| 2 | exhaustive_selection | 7 | paired | +0.01335 | +0.00350 |
| 2 | forward_selection | 7 | paired | +0.01335 | +0.00350 |
| 2 | learned_weights | 7 | paired | +0.01308 | +0.00344 |
| 2 | stacking | 7 | paired | -0.27330 | +0.01106 |
| 2 | threshold | 7 | paired | +0.01341 | +0.00369 |
| 2 | top_k | 7 | paired | +0.01335 | +0.00350 |
| 3 | – | 4 | paired | +0.00694 | +0.00313 |
| 5 | backward_elimination | 9 | paired | +0.00884 | +0.00287 |
| 5 | best_party | 9 | paired | +0.00884 | +0.00287 |
| 5 | cost_aware | 9 | paired | +0.00884 | +0.00287 |
| 5 | diversity_selection | 9 | paired | +0.00884 | +0.00287 |
| 5 | dynamic_selection | 9 | paired | +0.02080 | +0.00662 |
| 5 | equal_weights | 9 | paired | +0.01210 | +0.00369 |
| 5 | exhaustive_selection | 9 | paired | +0.00884 | +0.00287 |
| 5 | forward_selection | 9 | paired | +0.00884 | +0.00287 |
| 5 | learned_weights | 9 | paired | +0.00884 | +0.00287 |
| 5 | stacking | 9 | paired | -0.26753 | +0.01269 |
| 5 | threshold | 9 | paired | +0.01210 | +0.00369 |
| 5 | top_k | 9 | paired | +0.00884 | +0.00287 |
| 6 | – | 9 | paired | +0.00884 | +0.00287 |
| 8 | – | 7 | paired | +0.01335 | +0.00350 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02094 | +0.00656 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00971 | +0.00317 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00971 | +0.00317 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01304 | +0.00383 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01304 | +0.00383 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00971 | +0.00317 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00971 | +0.00317 |
| naive_bayes | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00971 | +0.00317 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00945 | +0.00310 |
| naive_bayes | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00971 | +0.00317 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00971 | +0.00317 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00971 | +0.00317 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6432 | – | backward_elimination 0.2008, best_party 0.2105, cost_aware 0.2037, diversity_selection 0.1559, dynamic_selection 0.3579, equal_weights 0.4663, exhaustive_selection 0.1728, forward_selection 0.1961, learned_weights 0.2900, stacking 0.3089, threshold 0.4279, top_k 0.1641 | 25849856 | – |
| 2 | – | – | 0.7185 | – | backward_elimination 0.1643, best_party 0.1724, cost_aware 0.1516, diversity_selection 0.1358, dynamic_selection 0.2930, equal_weights 0.4463, exhaustive_selection 0.1299, forward_selection 0.1359, learned_weights 0.2792, stacking 0.3063, threshold 0.3222, top_k 0.1727 | 24510464 | – |
| 3 | – | – | 0.0481 | 0.2665 | – | 4206592 | – |
| 4 | – | – | 1.8412 | 0.3896 | – | – | – |
| 5 | – | – | 0.6535 | – | backward_elimination 0.1799, best_party 0.1345, cost_aware 0.1779, diversity_selection 0.1579, dynamic_selection 0.3094, equal_weights 0.2820, exhaustive_selection 0.1123, forward_selection 0.1361, learned_weights 0.2767, stacking 0.3343, threshold 0.3627, top_k 0.1469 | 23527424 | – |
| 6 | – | – | 0.0889 | 0.2285 | – | 5275648 | – |
| 7 | – | – | 1.7406 | 0.2983 | – | – | – |
| 8 | – | – | 0.0569 | 0.1663 | – | 3932160 | – |
| 9 | – | – | 1.8495 | 0.3927 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
