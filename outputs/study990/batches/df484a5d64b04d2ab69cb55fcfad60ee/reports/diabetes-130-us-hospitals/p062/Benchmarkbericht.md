# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29565 | 0.56141 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32785 | 0.57218 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32785 | 0.57218 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32785 | 0.57218 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32785 | 0.57218 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.25087 | 0.54834 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.27034 | 0.55501 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32785 | 0.57218 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32785 | 0.57218 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32785 | 0.57218 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.38408 | 0.58630 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32785 | 0.57218 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.32785 | 0.57218 |
| 3 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31304 | 0.57001 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.26456 | 0.55017 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.30187 | 0.56175 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.30187 | 0.56175 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.30187 | 0.56175 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.30187 | 0.56175 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.25515 | 0.54934 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.26876 | 0.55476 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.30187 | 0.56175 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.30187 | 0.56175 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.27406 | 0.55633 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.37955 | 0.58200 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.30187 | 0.56175 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.30187 | 0.56175 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.25697 | 0.54834 |
| 7 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.25894 | 0.54541 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30626 | 0.56435 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.30752 | 0.56205 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.30752 | 0.56205 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.30752 | 0.56205 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.30752 | 0.56205 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.25524 | 0.54717 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.26378 | 0.54986 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.30752 | 0.56205 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.30752 | 0.56205 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.28865 | 0.55818 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.38326 | 0.58666 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.30752 | 0.56205 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.30752 | 0.56205 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | +0.01481 | +0.00217 |
| 2 | best_party | 3 | paired | +0.01481 | +0.00217 |
| 2 | cost_aware | 3 | paired | +0.01481 | +0.00217 |
| 2 | diversity_selection | 3 | paired | +0.01481 | +0.00217 |
| 2 | dynamic_selection | 3 | paired | -0.06217 | -0.02167 |
| 2 | equal_weights | 3 | paired | -0.04270 | -0.01500 |
| 2 | exhaustive_selection | 3 | paired | +0.01481 | +0.00217 |
| 2 | forward_selection | 3 | paired | +0.01481 | +0.00217 |
| 2 | learned_weights | 3 | paired | +0.01481 | +0.00217 |
| 2 | stacking | 3 | paired | +0.07104 | +0.01629 |
| 2 | threshold | 3 | paired | +0.01481 | +0.00217 |
| 2 | top_k | 3 | paired | +0.01481 | +0.00217 |
| 4 | – | 1 | paired | -0.03109 | -0.01123 |
| 5 | backward_elimination | 1 | paired | +0.00622 | +0.00034 |
| 5 | best_party | 1 | paired | +0.00622 | +0.00034 |
| 5 | cost_aware | 1 | paired | +0.00622 | +0.00034 |
| 5 | diversity_selection | 1 | paired | +0.00622 | +0.00034 |
| 5 | dynamic_selection | 1 | paired | -0.04051 | -0.01207 |
| 5 | equal_weights | 1 | paired | -0.02689 | -0.00665 |
| 5 | exhaustive_selection | 1 | paired | +0.00622 | +0.00034 |
| 5 | forward_selection | 1 | paired | +0.00622 | +0.00034 |
| 5 | learned_weights | 1 | paired | -0.02159 | -0.00507 |
| 5 | stacking | 1 | paired | +0.08390 | +0.02059 |
| 5 | threshold | 1 | paired | +0.00622 | +0.00034 |
| 5 | top_k | 1 | paired | +0.00622 | +0.00034 |
| 6 | – | 3 | paired | -0.05607 | -0.02167 |
| 7 | – | 8 | paired | -0.04732 | -0.01894 |
| 9 | backward_elimination | 8 | paired | +0.00126 | -0.00230 |
| 9 | best_party | 8 | paired | +0.00126 | -0.00230 |
| 9 | cost_aware | 8 | paired | +0.00126 | -0.00230 |
| 9 | diversity_selection | 8 | paired | +0.00126 | -0.00230 |
| 9 | dynamic_selection | 8 | paired | -0.05102 | -0.01718 |
| 9 | equal_weights | 8 | paired | -0.04248 | -0.01448 |
| 9 | exhaustive_selection | 8 | paired | +0.00126 | -0.00230 |
| 9 | forward_selection | 8 | paired | +0.00126 | -0.00230 |
| 9 | learned_weights | 8 | paired | -0.01761 | -0.00617 |
| 9 | stacking | 8 | paired | +0.07700 | +0.02231 |
| 9 | threshold | 8 | paired | +0.00126 | -0.00230 |
| 9 | top_k | 8 | paired | +0.00126 | -0.00230 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00743 | +0.00007 |
| random_forest | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04483 | -0.01728 |
| random_forest | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00743 | +0.00007 |
| random_forest | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00743 | +0.00007 |
| random_forest | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00743 | +0.00007 |
| random_forest | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00813 | -0.00302 |
| random_forest | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00743 | +0.00007 |
| random_forest | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07731 | +0.01973 |
| random_forest | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03736 | -0.01205 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05123 | -0.01697 |
| random_forest | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00743 | +0.00007 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00743 | +0.00007 |
| random_forest | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00743 | +0.00007 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.9145 | 0.8953 | – | – | – |
| 2 | – | – | 16.5480 | – | backward_elimination 0.5166, best_party 0.5509, cost_aware 0.4753, diversity_selection 0.4795, dynamic_selection 1.0909, equal_weights 1.0898, exhaustive_selection 0.4898, forward_selection 0.4990, learned_weights 1.0295, stacking 1.0294, threshold 0.5153, top_k 0.4947 | 92225536 | – |
| 3 | – | – | 16.7026 | 1.2520 | – | – | – |
| 4 | – | – | 0.1260 | 0.6098 | – | 15007744 | – |
| 5 | – | – | 15.5871 | – | backward_elimination 0.4701, best_party 0.5071, cost_aware 0.4570, diversity_selection 0.4177, dynamic_selection 0.9528, equal_weights 1.0800, exhaustive_selection 0.4577, forward_selection 0.4075, learned_weights 0.9733, stacking 0.9354, threshold 0.3959, top_k 0.4257 | 94646272 | – |
| 6 | – | – | 0.1360 | 0.7098 | – | 14024704 | – |
| 7 | – | – | 0.1548 | 0.7716 | – | 13520896 | – |
| 8 | – | – | 17.3328 | 1.0538 | – | – | – |
| 9 | – | – | 19.3870 | – | backward_elimination 0.5174, best_party 0.5361, cost_aware 0.4584, diversity_selection 0.4336, dynamic_selection 0.9240, equal_weights 0.9050, exhaustive_selection 0.4539, forward_selection 0.4471, learned_weights 1.0201, stacking 0.9320, threshold 0.4413, top_k 0.4633 | 100392960 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
