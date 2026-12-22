# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30995 | 0.56303 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30995 | 0.56303 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30995 | 0.56303 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30995 | 0.56303 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24464 | 0.54589 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24739 | 0.54707 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30995 | 0.56303 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30995 | 0.56303 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.28827 | 0.55993 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38423 | 0.58658 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30995 | 0.56303 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30995 | 0.56303 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.27738 | 0.55466 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34944 | 0.56635 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34944 | 0.56635 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34944 | 0.56635 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34944 | 0.56635 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24935 | 0.54468 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.26043 | 0.54928 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34944 | 0.56635 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34944 | 0.56635 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.29002 | 0.55730 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38419 | 0.58563 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34944 | 0.56635 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34944 | 0.56635 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31092 | 0.55417 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31092 | 0.55417 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31092 | 0.55417 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31092 | 0.55417 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24911 | 0.54721 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.25890 | 0.55047 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31092 | 0.55417 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31092 | 0.55417 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.28325 | 0.55817 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38301 | 0.58729 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.25890 | 0.55047 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31092 | 0.55417 |
| 7 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.23877 | 0.54027 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31092 | 0.55417 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.01364 | +0.00118 |
| 1 | best_party | 3 | paired | +0.01364 | +0.00118 |
| 1 | cost_aware | 3 | paired | +0.01364 | +0.00118 |
| 1 | diversity_selection | 3 | paired | +0.01364 | +0.00118 |
| 1 | dynamic_selection | 3 | paired | -0.05167 | -0.01596 |
| 1 | equal_weights | 3 | paired | -0.04891 | -0.01478 |
| 1 | exhaustive_selection | 3 | paired | +0.01364 | +0.00118 |
| 1 | forward_selection | 3 | paired | +0.01364 | +0.00118 |
| 1 | learned_weights | 3 | paired | -0.00803 | -0.00192 |
| 1 | stacking | 3 | paired | +0.08792 | +0.02473 |
| 1 | threshold | 3 | paired | +0.01364 | +0.00118 |
| 1 | top_k | 3 | paired | +0.01364 | +0.00118 |
| 2 | – | 3 | paired | -0.01892 | -0.00719 |
| 4 | backward_elimination | 8 | paired | +0.04304 | +0.00181 |
| 4 | best_party | 8 | paired | +0.04304 | +0.00181 |
| 4 | cost_aware | 8 | paired | +0.04304 | +0.00181 |
| 4 | diversity_selection | 8 | paired | +0.04304 | +0.00181 |
| 4 | dynamic_selection | 8 | paired | -0.05705 | -0.01987 |
| 4 | equal_weights | 8 | paired | -0.04597 | -0.01527 |
| 4 | exhaustive_selection | 8 | paired | +0.04304 | +0.00181 |
| 4 | forward_selection | 8 | paired | +0.04304 | +0.00181 |
| 4 | learned_weights | 8 | paired | -0.01638 | -0.00724 |
| 4 | stacking | 8 | paired | +0.07779 | +0.02109 |
| 4 | threshold | 8 | paired | +0.04304 | +0.00181 |
| 4 | top_k | 8 | paired | +0.04304 | +0.00181 |
| 6 | backward_elimination | 5 | paired | -0.00152 | -0.01579 |
| 6 | best_party | 5 | paired | -0.00152 | -0.01579 |
| 6 | cost_aware | 5 | paired | -0.00152 | -0.01579 |
| 6 | diversity_selection | 5 | paired | -0.00152 | -0.01579 |
| 6 | dynamic_selection | 5 | paired | -0.06333 | -0.02275 |
| 6 | equal_weights | 5 | paired | -0.05354 | -0.01950 |
| 6 | exhaustive_selection | 5 | paired | -0.00152 | -0.01579 |
| 6 | forward_selection | 5 | paired | -0.00152 | -0.01579 |
| 6 | learned_weights | 5 | paired | -0.02919 | -0.01180 |
| 6 | stacking | 5 | paired | +0.07057 | +0.01732 |
| 6 | threshold | 5 | paired | -0.05354 | -0.01950 |
| 6 | top_k | 5 | paired | -0.00152 | -0.01579 |
| 7 | – | 8 | paired | -0.06764 | -0.02427 |
| 9 | – | 5 | paired | -0.00152 | -0.01579 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01787 | -0.00699 |
| random_forest | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01839 | -0.00427 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05735 | -0.01953 |
| random_forest | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01839 | -0.00427 |
| random_forest | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04948 | -0.01651 |
| random_forest | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01839 | -0.00427 |
| random_forest | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07876 | +0.02105 |
| random_forest | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00105 | -0.00550 |
| random_forest | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02936 | -0.01575 |
| random_forest | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01839 | -0.00427 |
| random_forest | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01839 | -0.00427 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01839 | -0.00427 |
| random_forest | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01839 | -0.00427 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.6639 | – | backward_elimination 0.1948, best_party 0.1846, cost_aware 0.1911, diversity_selection 0.1845, dynamic_selection 0.5188, equal_weights 0.5412, exhaustive_selection 0.1951, forward_selection 0.1960, learned_weights 0.6534, stacking 0.6232, threshold 0.2427, top_k 0.2085 | – | – |
| 2 | – | – | 0.0353 | 0.1942 | – | – | – |
| 3 | – | – | 7.7442 | 0.4613 | – | – | – |
| 4 | – | – | 11.8796 | – | backward_elimination 0.2067, best_party 0.2020, cost_aware 0.2040, diversity_selection 0.2039, dynamic_selection 0.6274, equal_weights 0.6101, exhaustive_selection 0.2018, forward_selection 0.2125, learned_weights 0.6036, stacking 0.5991, threshold 0.2032, top_k 0.2162 | – | – |
| 5 | – | – | 8.5928 | 0.4549 | – | – | – |
| 6 | – | – | 11.0888 | – | backward_elimination 0.2249, best_party 0.2285, cost_aware 0.2233, diversity_selection 0.2282, dynamic_selection 0.6168, equal_weights 0.6055, exhaustive_selection 0.2310, forward_selection 0.2285, learned_weights 0.6130, stacking 0.6440, threshold 0.6365, top_k 0.2586 | – | – |
| 7 | – | – | 0.0434 | 0.2695 | – | – | – |
| 8 | – | – | 11.6667 | 0.5208 | – | – | – |
| 9 | – | – | 0.0548 | 0.2431 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
