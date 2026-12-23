# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89621 | 0.90480 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88181 | 0.89068 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88181 | 0.89068 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89621 | 0.90480 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89478 | 0.90411 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89435 | 0.90366 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89621 | 0.90480 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89621 | 0.90480 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88813 | 0.89680 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90237 | 0.91089 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89435 | 0.90366 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89621 | 0.90480 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89125 | 0.89974 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85402 | 0.86385 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89125 | 0.89974 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89125 | 0.89974 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89492 | 0.90423 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89233 | 0.90171 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89125 | 0.89974 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89125 | 0.89974 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88992 | 0.89832 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89784 | 0.90622 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89233 | 0.90171 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89125 | 0.89974 |
| 3 | unsw-nb15-binary | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88187 | 0.89137 |
| 4 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89219 | 0.90034 |
| 5 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89308 | 0.90127 |
| 6 | unsw-nb15-binary | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86798 | 0.87813 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89457 | 0.90319 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87940 | 0.88859 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87940 | 0.88859 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89457 | 0.90319 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90058 | 0.90973 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89225 | 0.90177 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89457 | 0.90319 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89457 | 0.90319 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87940 | 0.88859 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89706 | 0.90537 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89225 | 0.90177 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89763 | 0.90609 |
| 8 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89296 | 0.90115 |
| 9 | unsw-nb15-binary | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86379 | 0.87477 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.00402 | +0.00447 |
| 1 | best_party | 4 | paired | -0.01039 | -0.00966 |
| 1 | cost_aware | 4 | paired | -0.01039 | -0.00966 |
| 1 | diversity_selection | 4 | paired | +0.00402 | +0.00447 |
| 1 | dynamic_selection | 4 | paired | +0.00259 | +0.00378 |
| 1 | equal_weights | 4 | paired | +0.00216 | +0.00332 |
| 1 | exhaustive_selection | 4 | paired | +0.00402 | +0.00447 |
| 1 | forward_selection | 4 | paired | +0.00402 | +0.00447 |
| 1 | learned_weights | 4 | paired | -0.00406 | -0.00354 |
| 1 | stacking | 4 | paired | +0.01018 | +0.01055 |
| 1 | threshold | 4 | paired | +0.00216 | +0.00332 |
| 1 | top_k | 4 | paired | +0.00402 | +0.00447 |
| 2 | backward_elimination | 8 | paired | -0.00171 | -0.00141 |
| 2 | best_party | 8 | paired | -0.03893 | -0.03730 |
| 2 | cost_aware | 8 | paired | -0.00171 | -0.00141 |
| 2 | diversity_selection | 8 | paired | -0.00171 | -0.00141 |
| 2 | dynamic_selection | 8 | paired | +0.00196 | +0.00307 |
| 2 | equal_weights | 8 | paired | -0.00063 | +0.00055 |
| 2 | exhaustive_selection | 8 | paired | -0.00171 | -0.00141 |
| 2 | forward_selection | 8 | paired | -0.00171 | -0.00141 |
| 2 | learned_weights | 8 | paired | -0.00304 | -0.00283 |
| 2 | stacking | 8 | paired | +0.00488 | +0.00506 |
| 2 | threshold | 8 | paired | -0.00063 | +0.00055 |
| 2 | top_k | 8 | paired | -0.00171 | -0.00141 |
| 3 | – | 8 | paired | -0.01109 | -0.00979 |
| 6 | – | 4 | paired | -0.02421 | -0.02220 |
| 7 | backward_elimination | 5 | paired | +0.00149 | +0.00192 |
| 7 | best_party | 5 | paired | -0.01367 | -0.01267 |
| 7 | cost_aware | 5 | paired | -0.01367 | -0.01267 |
| 7 | diversity_selection | 5 | paired | +0.00149 | +0.00192 |
| 7 | dynamic_selection | 5 | paired | +0.00750 | +0.00846 |
| 7 | equal_weights | 5 | paired | -0.00083 | +0.00050 |
| 7 | exhaustive_selection | 5 | paired | +0.00149 | +0.00192 |
| 7 | forward_selection | 5 | paired | +0.00149 | +0.00192 |
| 7 | learned_weights | 5 | paired | -0.01367 | -0.01267 |
| 7 | stacking | 5 | paired | +0.00398 | +0.00411 |
| 7 | threshold | 5 | paired | -0.00083 | +0.00050 |
| 7 | top_k | 5 | paired | +0.00455 | +0.00482 |
| 9 | – | 5 | paired | -0.02928 | -0.02650 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00127 | +0.00166 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00024 | +0.00146 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00693 | -0.00635 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02100 | -0.01988 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02153 | -0.01950 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00635 | +0.00657 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00024 | +0.00146 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00859 | -0.00791 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00127 | +0.00166 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00127 | +0.00166 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00229 | +0.00263 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00127 | +0.00166 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00402 | +0.00510 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 12.0379 | – | backward_elimination 2.7925, best_party 0.7079, cost_aware 0.7224, diversity_selection 2.7279, dynamic_selection 3.4222, equal_weights 3.4378, exhaustive_selection 2.8407, forward_selection 2.8307, learned_weights 3.4500, stacking 3.4425, threshold 3.4022, top_k 2.8348 | – | – |
| 2 | – | – | 12.9260 | – | backward_elimination 1.3196, best_party 0.6677, cost_aware 1.2968, diversity_selection 1.3195, dynamic_selection 3.4128, equal_weights 3.4970, exhaustive_selection 1.2846, forward_selection 1.2961, learned_weights 3.6400, stacking 3.4563, threshold 3.4226, top_k 1.3547 | – | – |
| 3 | – | – | 0.0167 | 0.6741 | – | – | – |
| 4 | – | – | 3.6726 | 0.8016 | – | – | – |
| 5 | – | – | 3.5763 | 0.8383 | – | – | – |
| 6 | – | – | 0.0169 | 0.6765 | – | – | – |
| 7 | – | – | 11.8514 | – | backward_elimination 1.5460, best_party 0.7602, cost_aware 0.7304, diversity_selection 1.5307, dynamic_selection 3.7780, equal_weights 3.6262, exhaustive_selection 1.5412, forward_selection 1.5735, learned_weights 3.6762, stacking 3.7233, threshold 3.6046, top_k 1.4076 | – | – |
| 8 | – | – | 3.7178 | 0.8126 | – | – | – |
| 9 | – | – | 0.0172 | 0.6385 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
