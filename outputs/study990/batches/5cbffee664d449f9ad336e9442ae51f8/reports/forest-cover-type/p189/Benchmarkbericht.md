# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.80695 | 0.87076 |
| 2 | forest-cover-type | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.80695 | 0.87076 |
| 2 | forest-cover-type | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.80695 | 0.87076 |
| 2 | forest-cover-type | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.80695 | 0.87076 |
| 2 | forest-cover-type | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.80395 | 0.87319 |
| 2 | forest-cover-type | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.76163 | 0.85079 |
| 2 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.80695 | 0.87076 |
| 2 | forest-cover-type | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.80695 | 0.87076 |
| 2 | forest-cover-type | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.80954 | 0.87128 |
| 2 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.81117 | 0.87459 |
| 2 | forest-cover-type | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.80695 | 0.87076 |
| 2 | forest-cover-type | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.80695 | 0.87076 |
| 3 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 4 | forest-cover-type | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84871 | 0.90621 |
| 4 | forest-cover-type | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84871 | 0.90621 |
| 4 | forest-cover-type | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84871 | 0.90621 |
| 4 | forest-cover-type | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84871 | 0.90621 |
| 4 | forest-cover-type | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84446 | 0.90630 |
| 4 | forest-cover-type | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.81158 | 0.88542 |
| 4 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84871 | 0.90621 |
| 4 | forest-cover-type | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84871 | 0.90621 |
| 4 | forest-cover-type | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85062 | 0.90665 |
| 4 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85387 | 0.90813 |
| 4 | forest-cover-type | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84871 | 0.90621 |
| 4 | forest-cover-type | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84871 | 0.90621 |
| 5 | forest-cover-type | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.73971 | 0.82659 |
| 6 | forest-cover-type | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.80695 | 0.87076 |
| 7 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 8 | forest-cover-type | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.79574 | 0.87357 |
| 8 | forest-cover-type | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.73971 | 0.82659 |
| 8 | forest-cover-type | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.79574 | 0.87357 |
| 8 | forest-cover-type | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.79574 | 0.87357 |
| 8 | forest-cover-type | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77593 | 0.86772 |
| 8 | forest-cover-type | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.79574 | 0.87357 |
| 8 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.79574 | 0.87357 |
| 8 | forest-cover-type | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.79574 | 0.87357 |
| 8 | forest-cover-type | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.78760 | 0.86230 |
| 8 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.81495 | 0.87712 |
| 8 | forest-cover-type | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.73971 | 0.82659 |
| 8 | forest-cover-type | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.79574 | 0.87357 |
| 9 | forest-cover-type | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84871 | 0.90621 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.05938 | -0.04996 |
| 2 | best_party | 7 | paired | -0.05938 | -0.04996 |
| 2 | cost_aware | 7 | paired | -0.05938 | -0.04996 |
| 2 | diversity_selection | 7 | paired | -0.05938 | -0.04996 |
| 2 | dynamic_selection | 7 | paired | -0.06237 | -0.04753 |
| 2 | equal_weights | 7 | paired | -0.10469 | -0.06993 |
| 2 | exhaustive_selection | 7 | paired | -0.05938 | -0.04996 |
| 2 | forward_selection | 7 | paired | -0.05938 | -0.04996 |
| 2 | learned_weights | 7 | paired | -0.05678 | -0.04944 |
| 2 | stacking | 7 | paired | -0.05515 | -0.04613 |
| 2 | threshold | 7 | paired | -0.05938 | -0.04996 |
| 2 | top_k | 7 | paired | -0.05938 | -0.04996 |
| 4 | backward_elimination | 1 | paired | -0.01592 | -0.01587 |
| 4 | best_party | 1 | paired | -0.01592 | -0.01587 |
| 4 | cost_aware | 1 | paired | -0.01592 | -0.01587 |
| 4 | diversity_selection | 1 | paired | -0.01592 | -0.01587 |
| 4 | dynamic_selection | 1 | paired | -0.02017 | -0.01577 |
| 4 | equal_weights | 1 | paired | -0.05305 | -0.03665 |
| 4 | exhaustive_selection | 1 | paired | -0.01592 | -0.01587 |
| 4 | forward_selection | 1 | paired | -0.01592 | -0.01587 |
| 4 | learned_weights | 1 | paired | -0.01401 | -0.01542 |
| 4 | stacking | 1 | paired | -0.01075 | -0.01395 |
| 4 | threshold | 1 | paired | -0.01592 | -0.01587 |
| 4 | top_k | 1 | paired | -0.01592 | -0.01587 |
| 5 | – | 3 | paired | -0.12486 | -0.09363 |
| 6 | – | 7 | paired | -0.05938 | -0.04996 |
| 8 | backward_elimination | 3 | paired | -0.06883 | -0.04664 |
| 8 | best_party | 3 | paired | -0.12486 | -0.09363 |
| 8 | cost_aware | 3 | paired | -0.06883 | -0.04664 |
| 8 | diversity_selection | 3 | paired | -0.06883 | -0.04664 |
| 8 | dynamic_selection | 3 | paired | -0.08864 | -0.05249 |
| 8 | equal_weights | 3 | paired | -0.06883 | -0.04664 |
| 8 | exhaustive_selection | 3 | paired | -0.06883 | -0.04664 |
| 8 | forward_selection | 3 | paired | -0.06883 | -0.04664 |
| 8 | learned_weights | 3 | paired | -0.07697 | -0.05792 |
| 8 | stacking | 3 | paired | -0.04962 | -0.04310 |
| 8 | threshold | 3 | paired | -0.12486 | -0.09363 |
| 8 | top_k | 3 | paired | -0.06883 | -0.04664 |
| 9 | – | 1 | paired | -0.01592 | -0.01587 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04804 | -0.03749 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03851 | -0.03439 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04925 | -0.04093 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04804 | -0.03749 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06672 | -0.05315 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04804 | -0.03749 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04804 | -0.03749 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04804 | -0.03749 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06672 | -0.05315 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05706 | -0.03860 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04804 | -0.03749 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06672 | -0.05315 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.07552 | -0.05107 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.7300 | 218.9967 | – | – | – |
| 2 | – | – | 5.8361 | – | backward_elimination 198.6761, best_party 210.5333, cost_aware 212.4025, diversity_selection 219.7922, dynamic_selection 446.1434, equal_weights 433.1339, exhaustive_selection 215.6126, forward_selection 221.5290, learned_weights 420.3501, stacking 439.2105, threshold 206.8673, top_k 200.4114 | 19628032 | – |
| 3 | – | – | 2.4876 | 347.9519 | – | – | – |
| 4 | – | – | 2.0937 | – | backward_elimination 210.8978, best_party 206.3730, cost_aware 222.8644, diversity_selection 222.9257, dynamic_selection 439.9072, equal_weights 427.1310, exhaustive_selection 221.2252, forward_selection 221.2205, learned_weights 447.0134, stacking 430.4537, threshold 218.7750, top_k 207.0662 | 18890752 | – |
| 5 | – | – | 0.5031 | 173.3544 | – | 13459456 | – |
| 6 | – | – | 0.3772 | 167.6461 | – | 15769600 | – |
| 7 | – | – | 1.5843 | 241.2737 | – | – | – |
| 8 | – | – | 3.2334 | – | backward_elimination 419.0883, best_party 225.9271, cost_aware 429.4132, diversity_selection 410.8254, dynamic_selection 429.8736, equal_weights 421.4434, exhaustive_selection 445.4572, forward_selection 443.7187, learned_weights 441.5375, stacking 438.1545, threshold 215.2558, top_k 426.8049 | 20295680 | – |
| 9 | – | – | 0.3361 | 157.8929 | – | 15147008 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
