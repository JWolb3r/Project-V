# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36552 | 0.52050 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35574 | 0.50886 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35574 | 0.50886 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36552 | 0.52050 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32329 | 0.54022 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34695 | 0.53504 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36552 | 0.52050 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36552 | 0.52050 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35344 | 0.53362 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32233 | 0.54869 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34695 | 0.53504 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35574 | 0.50886 |
| 2 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35131 | 0.50402 |
| 3 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33638 | 0.50264 |
| 4 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35621 | 0.53877 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35773 | 0.52480 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35773 | 0.52480 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35621 | 0.53877 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32295 | 0.54721 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34849 | 0.53892 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35621 | 0.53877 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35621 | 0.53877 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35249 | 0.54109 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32324 | 0.55214 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34849 | 0.53892 |
| 5 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35621 | 0.53877 |
| 6 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 7 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 8 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32742 | 0.50054 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35890 | 0.44150 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35890 | 0.44150 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35890 | 0.44150 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36387 | 0.49746 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32292 | 0.53205 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34483 | 0.52658 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35890 | 0.44150 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35890 | 0.44150 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34674 | 0.52953 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.31319 | 0.54909 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34483 | 0.52658 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35890 | 0.44150 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.00233 | -0.02055 |
| 1 | best_party | 4 | paired | -0.01210 | -0.03220 |
| 1 | cost_aware | 4 | paired | -0.01210 | -0.03220 |
| 1 | diversity_selection | 4 | paired | -0.00233 | -0.02055 |
| 1 | dynamic_selection | 4 | paired | -0.04455 | -0.00083 |
| 1 | equal_weights | 4 | paired | -0.02089 | -0.00602 |
| 1 | exhaustive_selection | 4 | paired | -0.00233 | -0.02055 |
| 1 | forward_selection | 4 | paired | -0.00233 | -0.02055 |
| 1 | learned_weights | 4 | paired | -0.01440 | -0.00744 |
| 1 | stacking | 4 | paired | -0.04551 | +0.00763 |
| 1 | threshold | 4 | paired | -0.02089 | -0.00602 |
| 1 | top_k | 4 | paired | -0.01210 | -0.03220 |
| 2 | – | 7 | paired | -0.01980 | -0.03544 |
| 3 | – | 6 | paired | -0.03106 | -0.03227 |
| 5 | backward_elimination | 7 | paired | -0.01491 | -0.00069 |
| 5 | best_party | 7 | paired | -0.01339 | -0.01466 |
| 5 | cost_aware | 7 | paired | -0.01339 | -0.01466 |
| 5 | diversity_selection | 7 | paired | -0.01491 | -0.00069 |
| 5 | dynamic_selection | 7 | paired | -0.04816 | +0.00775 |
| 5 | equal_weights | 7 | paired | -0.02263 | -0.00054 |
| 5 | exhaustive_selection | 7 | paired | -0.01491 | -0.00069 |
| 5 | forward_selection | 7 | paired | -0.01491 | -0.00069 |
| 5 | learned_weights | 7 | paired | -0.01862 | +0.00163 |
| 5 | stacking | 7 | paired | -0.04788 | +0.01268 |
| 5 | threshold | 7 | paired | -0.02263 | -0.00054 |
| 5 | top_k | 7 | paired | -0.01491 | -0.00069 |
| 8 | – | 4 | paired | -0.04042 | -0.04052 |
| 9 | backward_elimination | 6 | paired | -0.00854 | -0.09340 |
| 9 | best_party | 6 | paired | -0.00854 | -0.09340 |
| 9 | cost_aware | 6 | paired | -0.00854 | -0.09340 |
| 9 | diversity_selection | 6 | paired | -0.00357 | -0.03744 |
| 9 | dynamic_selection | 6 | paired | -0.04453 | -0.00286 |
| 9 | equal_weights | 6 | paired | -0.02261 | -0.00833 |
| 9 | exhaustive_selection | 6 | paired | -0.00854 | -0.09340 |
| 9 | forward_selection | 6 | paired | -0.00854 | -0.09340 |
| 9 | learned_weights | 6 | paired | -0.02071 | -0.00537 |
| 9 | stacking | 6 | paired | -0.05425 | +0.01419 |
| 9 | threshold | 6 | paired | -0.02261 | -0.00833 |
| 9 | top_k | 6 | paired | -0.00854 | -0.09340 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01185 | -0.04210 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00859 | -0.03822 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02205 | -0.00496 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01134 | -0.04675 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03043 | -0.03607 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00859 | -0.03822 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04921 | +0.01150 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01134 | -0.04675 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04575 | +0.00135 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00694 | -0.01956 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01791 | -0.00373 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00859 | -0.03822 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02205 | -0.00496 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.1159 | – | backward_elimination 22.8908, best_party 7.1962, cost_aware 10.6705, diversity_selection 19.4699, dynamic_selection 92.3776, equal_weights 98.8675, exhaustive_selection 23.5451, forward_selection 23.8102, learned_weights 108.2625, stacking 100.0614, threshold 109.1584, top_k 9.1961 | 101806080 | – |
| 2 | – | – | 0.1148 | 10.1052 | – | 12836864 | – |
| 3 | – | – | 0.2121 | 17.2147 | – | 13459456 | – |
| 4 | – | – | 3.3834 | 58.1173 | – | – | – |
| 5 | – | – | 2.0583 | – | backward_elimination 25.6641, best_party 9.5303, cost_aware 11.1082, diversity_selection 22.7547, dynamic_selection 99.6335, equal_weights 102.3949, exhaustive_selection 19.7267, forward_selection 18.9884, learned_weights 97.8409, stacking 100.6947, threshold 96.4553, top_k 22.6504 | 97767424 | – |
| 6 | – | – | 3.2693 | 59.3103 | – | – | – |
| 7 | – | – | 3.3806 | 56.7825 | – | – | – |
| 8 | – | – | 0.1994 | 17.5923 | – | 10760192 | – |
| 9 | – | – | 2.1365 | – | backward_elimination 11.8383, best_party 9.8327, cost_aware 9.6466, diversity_selection 21.4630, dynamic_selection 96.0609, equal_weights 95.2233, exhaustive_selection 8.3059, forward_selection 8.1700, learned_weights 104.6122, stacking 105.7512, threshold 120.9780, top_k 11.6442 | 99737600 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
