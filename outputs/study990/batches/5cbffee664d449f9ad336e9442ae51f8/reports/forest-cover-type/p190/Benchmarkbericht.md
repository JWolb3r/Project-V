# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.80695 | 0.87076 |
| 3 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 4 | forest-cover-type | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84871 | 0.90621 |
| 5 | forest-cover-type | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.73971 | 0.82659 |
| 6 | forest-cover-type | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.80695 | 0.87076 |
| 6 | forest-cover-type | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.80695 | 0.87076 |
| 6 | forest-cover-type | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.80695 | 0.87076 |
| 6 | forest-cover-type | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.80695 | 0.87076 |
| 6 | forest-cover-type | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.80395 | 0.87319 |
| 6 | forest-cover-type | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.76163 | 0.85079 |
| 6 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.80695 | 0.87076 |
| 6 | forest-cover-type | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.80695 | 0.87076 |
| 6 | forest-cover-type | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.80954 | 0.87128 |
| 6 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81117 | 0.87459 |
| 6 | forest-cover-type | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.80695 | 0.87076 |
| 6 | forest-cover-type | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.80695 | 0.87076 |
| 7 | forest-cover-type | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84871 | 0.90621 |
| 7 | forest-cover-type | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84871 | 0.90621 |
| 7 | forest-cover-type | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84871 | 0.90621 |
| 7 | forest-cover-type | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84871 | 0.90621 |
| 7 | forest-cover-type | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84446 | 0.90630 |
| 7 | forest-cover-type | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81158 | 0.88542 |
| 7 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84871 | 0.90621 |
| 7 | forest-cover-type | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84871 | 0.90621 |
| 7 | forest-cover-type | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85062 | 0.90665 |
| 7 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85387 | 0.90813 |
| 7 | forest-cover-type | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84871 | 0.90621 |
| 7 | forest-cover-type | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84871 | 0.90621 |
| 8 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 9 | forest-cover-type | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.79574 | 0.87357 |
| 9 | forest-cover-type | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.73971 | 0.82659 |
| 9 | forest-cover-type | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.79574 | 0.87357 |
| 9 | forest-cover-type | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.79574 | 0.87357 |
| 9 | forest-cover-type | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.77593 | 0.86772 |
| 9 | forest-cover-type | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.79574 | 0.87357 |
| 9 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.79574 | 0.87357 |
| 9 | forest-cover-type | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.79574 | 0.87357 |
| 9 | forest-cover-type | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.78760 | 0.86230 |
| 9 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81495 | 0.87712 |
| 9 | forest-cover-type | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.73971 | 0.82659 |
| 9 | forest-cover-type | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.79574 | 0.87357 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.05938 | -0.04996 |
| 4 | – | 1 | paired | -0.01592 | -0.01587 |
| 5 | – | 3 | paired | -0.12486 | -0.09363 |
| 6 | backward_elimination | 8 | paired | -0.05938 | -0.04996 |
| 6 | best_party | 8 | paired | -0.05938 | -0.04996 |
| 6 | cost_aware | 8 | paired | -0.05938 | -0.04996 |
| 6 | diversity_selection | 8 | paired | -0.05938 | -0.04996 |
| 6 | dynamic_selection | 8 | paired | -0.06237 | -0.04753 |
| 6 | equal_weights | 8 | paired | -0.10469 | -0.06993 |
| 6 | exhaustive_selection | 8 | paired | -0.05938 | -0.04996 |
| 6 | forward_selection | 8 | paired | -0.05938 | -0.04996 |
| 6 | learned_weights | 8 | paired | -0.05678 | -0.04944 |
| 6 | stacking | 8 | paired | -0.05515 | -0.04613 |
| 6 | threshold | 8 | paired | -0.05938 | -0.04996 |
| 6 | top_k | 8 | paired | -0.05938 | -0.04996 |
| 7 | backward_elimination | 1 | paired | -0.01592 | -0.01587 |
| 7 | best_party | 1 | paired | -0.01592 | -0.01587 |
| 7 | cost_aware | 1 | paired | -0.01592 | -0.01587 |
| 7 | diversity_selection | 1 | paired | -0.01592 | -0.01587 |
| 7 | dynamic_selection | 1 | paired | -0.02017 | -0.01577 |
| 7 | equal_weights | 1 | paired | -0.05305 | -0.03665 |
| 7 | exhaustive_selection | 1 | paired | -0.01592 | -0.01587 |
| 7 | forward_selection | 1 | paired | -0.01592 | -0.01587 |
| 7 | learned_weights | 1 | paired | -0.01401 | -0.01542 |
| 7 | stacking | 1 | paired | -0.01075 | -0.01395 |
| 7 | threshold | 1 | paired | -0.01592 | -0.01587 |
| 7 | top_k | 1 | paired | -0.01592 | -0.01587 |
| 9 | backward_elimination | 3 | paired | -0.06883 | -0.04664 |
| 9 | best_party | 3 | paired | -0.12486 | -0.09363 |
| 9 | cost_aware | 3 | paired | -0.06883 | -0.04664 |
| 9 | diversity_selection | 3 | paired | -0.06883 | -0.04664 |
| 9 | dynamic_selection | 3 | paired | -0.08864 | -0.05249 |
| 9 | equal_weights | 3 | paired | -0.06883 | -0.04664 |
| 9 | exhaustive_selection | 3 | paired | -0.06883 | -0.04664 |
| 9 | forward_selection | 3 | paired | -0.06883 | -0.04664 |
| 9 | learned_weights | 3 | paired | -0.07697 | -0.05792 |
| 9 | stacking | 3 | paired | -0.04962 | -0.04310 |
| 9 | threshold | 3 | paired | -0.12486 | -0.09363 |
| 9 | top_k | 3 | paired | -0.06883 | -0.04664 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04804 | -0.03749 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04804 | -0.03749 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04804 | -0.03749 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04804 | -0.03749 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.07552 | -0.05107 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06672 | -0.05315 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03851 | -0.03439 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04925 | -0.04093 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.05706 | -0.03860 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06672 | -0.05315 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04804 | -0.03749 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06672 | -0.05315 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04804 | -0.03749 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.7105 | 217.7321 | – | – | – |
| 2 | – | – | 0.3724 | 166.1264 | – | 14872576 | – |
| 3 | – | – | 2.5061 | 322.3038 | – | – | – |
| 4 | – | – | 0.3461 | 158.3604 | – | 15515648 | – |
| 5 | – | – | 0.3364 | 169.9926 | – | 16293888 | – |
| 6 | – | – | 2.7100 | – | backward_elimination 203.1591, best_party 222.3927, cost_aware 215.6717, diversity_selection 230.5856, dynamic_selection 431.1476, equal_weights 420.0240, exhaustive_selection 228.6977, forward_selection 217.8792, learned_weights 451.3991, stacking 453.2388, threshold 220.0842, top_k 229.8012 | 19181568 | – |
| 7 | – | – | 2.1237 | – | backward_elimination 230.0246, best_party 228.0150, cost_aware 227.5011, diversity_selection 224.4495, dynamic_selection 453.5717, equal_weights 457.3837, exhaustive_selection 219.2304, forward_selection 218.3745, learned_weights 470.8100, stacking 445.1879, threshold 214.7574, top_k 208.3303 | 18628608 | – |
| 8 | – | – | 1.5348 | 244.0304 | – | – | – |
| 9 | – | – | 3.4811 | – | backward_elimination 444.8669, best_party 236.9329, cost_aware 439.4817, diversity_selection 443.7124, dynamic_selection 427.7230, equal_weights 448.2091, exhaustive_selection 447.4463, forward_selection 443.0005, learned_weights 437.8440, stacking 450.1856, threshold 217.8995, top_k 385.5975 | 20369408 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
