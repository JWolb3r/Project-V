# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89047 | 0.89877 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89096 | 0.89952 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89096 | 0.89952 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89047 | 0.89877 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89717 | 0.90684 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89425 | 0.90402 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89047 | 0.89877 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89047 | 0.89877 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88803 | 0.89659 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89738 | 0.90580 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89036 | 0.89989 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89047 | 0.89877 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89406 | 0.90244 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88724 | 0.89582 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88724 | 0.89582 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89406 | 0.90244 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89785 | 0.90667 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89381 | 0.90258 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89406 | 0.90244 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89406 | 0.90244 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88724 | 0.89582 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89915 | 0.90759 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89381 | 0.90258 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89443 | 0.90287 |
| 3 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89219 | 0.90034 |
| 4 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89308 | 0.90127 |
| 5 | unsw-nb15-binary | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87958 | 0.88835 |
| 6 | unsw-nb15-binary | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88685 | 0.89557 |
| 7 | unsw-nb15-binary | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88724 | 0.89582 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89240 | 0.90110 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83354 | 0.84272 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89240 | 0.90110 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89240 | 0.90110 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89766 | 0.90675 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89482 | 0.90390 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89240 | 0.90110 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89240 | 0.90110 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88831 | 0.89717 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89758 | 0.90603 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89482 | 0.90390 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89300 | 0.90147 |
| 9 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89296 | 0.90115 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00248 | -0.00238 |
| 1 | best_party | 9 | paired | -0.00200 | -0.00164 |
| 1 | cost_aware | 9 | paired | -0.00200 | -0.00164 |
| 1 | diversity_selection | 9 | paired | -0.00248 | -0.00238 |
| 1 | dynamic_selection | 9 | paired | +0.00421 | +0.00569 |
| 1 | equal_weights | 9 | paired | +0.00129 | +0.00287 |
| 1 | exhaustive_selection | 9 | paired | -0.00248 | -0.00238 |
| 1 | forward_selection | 9 | paired | -0.00248 | -0.00238 |
| 1 | learned_weights | 9 | paired | -0.00492 | -0.00456 |
| 1 | stacking | 9 | paired | +0.00443 | +0.00465 |
| 1 | threshold | 9 | paired | -0.00260 | -0.00126 |
| 1 | top_k | 9 | paired | -0.00248 | -0.00238 |
| 2 | backward_elimination | 4 | paired | +0.00098 | +0.00117 |
| 2 | best_party | 4 | paired | -0.00584 | -0.00545 |
| 2 | cost_aware | 4 | paired | -0.00584 | -0.00545 |
| 2 | diversity_selection | 4 | paired | +0.00098 | +0.00117 |
| 2 | dynamic_selection | 4 | paired | +0.00478 | +0.00541 |
| 2 | equal_weights | 4 | paired | +0.00073 | +0.00131 |
| 2 | exhaustive_selection | 4 | paired | +0.00098 | +0.00117 |
| 2 | forward_selection | 4 | paired | +0.00098 | +0.00117 |
| 2 | learned_weights | 4 | paired | -0.00584 | -0.00545 |
| 2 | stacking | 4 | paired | +0.00607 | +0.00632 |
| 2 | threshold | 4 | paired | +0.00073 | +0.00131 |
| 2 | top_k | 4 | paired | +0.00135 | +0.00161 |
| 5 | – | 3 | paired | -0.01261 | -0.01198 |
| 6 | – | 9 | paired | -0.00611 | -0.00558 |
| 7 | – | 4 | paired | -0.00584 | -0.00545 |
| 8 | backward_elimination | 3 | paired | +0.00021 | +0.00076 |
| 8 | best_party | 3 | paired | -0.05865 | -0.05762 |
| 8 | cost_aware | 3 | paired | +0.00021 | +0.00076 |
| 8 | diversity_selection | 3 | paired | +0.00021 | +0.00076 |
| 8 | dynamic_selection | 3 | paired | +0.00547 | +0.00642 |
| 8 | equal_weights | 3 | paired | +0.00262 | +0.00356 |
| 8 | exhaustive_selection | 3 | paired | +0.00021 | +0.00076 |
| 8 | forward_selection | 3 | paired | +0.00021 | +0.00076 |
| 8 | learned_weights | 3 | paired | -0.00389 | -0.00317 |
| 8 | stacking | 3 | paired | +0.00539 | +0.00569 |
| 8 | threshold | 3 | paired | +0.00262 | +0.00356 |
| 8 | top_k | 3 | paired | +0.00081 | +0.00113 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00043 | -0.00015 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00254 | -0.00211 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00818 | -0.00767 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00011 | +0.00012 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00043 | -0.00015 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00155 | +0.00258 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00043 | -0.00015 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00482 | +0.00584 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02216 | -0.02157 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00025 | +0.00121 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00530 | +0.00555 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00488 | -0.00439 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00043 | -0.00015 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 11.6935 | – | backward_elimination 1.3391, best_party 0.6695, cost_aware 0.6740, diversity_selection 1.2260, dynamic_selection 3.0753, equal_weights 3.0618, exhaustive_selection 1.2413, forward_selection 1.2240, learned_weights 3.0851, stacking 3.0682, threshold 2.5319, top_k 1.2612 | – | – |
| 2 | – | – | 10.1655 | – | backward_elimination 1.2635, best_party 0.5882, cost_aware 0.5733, diversity_selection 1.2446, dynamic_selection 3.1670, equal_weights 3.1849, exhaustive_selection 1.2407, forward_selection 1.2660, learned_weights 3.1373, stacking 3.1349, threshold 3.1700, top_k 1.1588 | – | – |
| 3 | – | – | 3.5483 | 0.7656 | – | – | – |
| 4 | – | – | 4.5840 | 0.8627 | – | – | – |
| 5 | – | – | 0.0179 | 0.5562 | – | – | – |
| 6 | – | – | 0.0272 | 0.6371 | – | – | – |
| 7 | – | – | 0.0189 | 0.5477 | – | – | – |
| 8 | – | – | 11.2356 | – | backward_elimination 1.2882, best_party 0.7124, cost_aware 1.2700, diversity_selection 1.2963, dynamic_selection 3.1297, equal_weights 3.2380, exhaustive_selection 1.3583, forward_selection 1.2904, learned_weights 3.3023, stacking 3.1389, threshold 3.2997, top_k 2.0265 | – | – |
| 9 | – | – | 3.6644 | 0.8522 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
