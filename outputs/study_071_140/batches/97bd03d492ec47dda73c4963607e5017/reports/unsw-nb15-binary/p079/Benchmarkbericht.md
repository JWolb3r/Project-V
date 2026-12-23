# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89219 | 0.90034 |
| 2 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89308 | 0.90127 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89033 | 0.89853 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89033 | 0.89853 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89033 | 0.89853 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89033 | 0.89853 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89765 | 0.90654 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89825 | 0.90810 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89033 | 0.89853 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89033 | 0.89853 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89033 | 0.89853 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89444 | 0.90269 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89329 | 0.90194 |
| 3 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89033 | 0.89853 |
| 4 | unsw-nb15-binary | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89421 | 0.90273 |
| 5 | unsw-nb15-binary | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89633 | 0.90479 |
| 6 | unsw-nb15-binary | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89033 | 0.89853 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89635 | 0.90450 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89633 | 0.90479 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89633 | 0.90479 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89635 | 0.90450 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89967 | 0.90902 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89879 | 0.90737 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89635 | 0.90450 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89635 | 0.90450 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89633 | 0.90479 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90349 | 0.91171 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89879 | 0.90737 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89635 | 0.90450 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89974 | 0.90802 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89421 | 0.90273 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89421 | 0.90273 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89974 | 0.90802 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89895 | 0.90791 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89990 | 0.90879 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89974 | 0.90802 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89974 | 0.90802 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89421 | 0.90273 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90529 | 0.91353 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89974 | 0.90802 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89974 | 0.90802 |
| 9 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89296 | 0.90115 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 9 | paired | -0.00263 | -0.00262 |
| 3 | best_party | 9 | paired | -0.00263 | -0.00262 |
| 3 | cost_aware | 9 | paired | -0.00263 | -0.00262 |
| 3 | diversity_selection | 9 | paired | -0.00263 | -0.00262 |
| 3 | dynamic_selection | 9 | paired | +0.00470 | +0.00539 |
| 3 | equal_weights | 9 | paired | +0.00530 | +0.00695 |
| 3 | exhaustive_selection | 9 | paired | -0.00263 | -0.00262 |
| 3 | forward_selection | 9 | paired | -0.00263 | -0.00262 |
| 3 | learned_weights | 9 | paired | -0.00263 | -0.00262 |
| 3 | stacking | 9 | paired | +0.00148 | +0.00153 |
| 3 | threshold | 9 | paired | +0.00033 | +0.00079 |
| 3 | top_k | 9 | paired | -0.00263 | -0.00262 |
| 4 | – | 2 | paired | +0.00113 | +0.00147 |
| 5 | – | 1 | paired | +0.00413 | +0.00445 |
| 6 | – | 9 | paired | -0.00263 | -0.00262 |
| 7 | backward_elimination | 1 | paired | +0.00415 | +0.00416 |
| 7 | best_party | 1 | paired | +0.00413 | +0.00445 |
| 7 | cost_aware | 1 | paired | +0.00413 | +0.00445 |
| 7 | diversity_selection | 1 | paired | +0.00415 | +0.00416 |
| 7 | dynamic_selection | 1 | paired | +0.00748 | +0.00869 |
| 7 | equal_weights | 1 | paired | +0.00660 | +0.00703 |
| 7 | exhaustive_selection | 1 | paired | +0.00415 | +0.00416 |
| 7 | forward_selection | 1 | paired | +0.00415 | +0.00416 |
| 7 | learned_weights | 1 | paired | +0.00413 | +0.00445 |
| 7 | stacking | 1 | paired | +0.01130 | +0.01138 |
| 7 | threshold | 1 | paired | +0.00660 | +0.00703 |
| 7 | top_k | 1 | paired | +0.00415 | +0.00416 |
| 8 | backward_elimination | 2 | paired | +0.00666 | +0.00676 |
| 8 | best_party | 2 | paired | +0.00113 | +0.00147 |
| 8 | cost_aware | 2 | paired | +0.00113 | +0.00147 |
| 8 | diversity_selection | 2 | paired | +0.00666 | +0.00676 |
| 8 | dynamic_selection | 2 | paired | +0.00587 | +0.00664 |
| 8 | equal_weights | 2 | paired | +0.00682 | +0.00753 |
| 8 | exhaustive_selection | 2 | paired | +0.00666 | +0.00676 |
| 8 | forward_selection | 2 | paired | +0.00666 | +0.00676 |
| 8 | learned_weights | 2 | paired | +0.00113 | +0.00147 |
| 8 | stacking | 2 | paired | +0.01221 | +0.01227 |
| 8 | threshold | 2 | paired | +0.00666 | +0.00676 |
| 8 | top_k | 2 | paired | +0.00666 | +0.00676 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00273 | +0.00277 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00273 | +0.00277 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00601 | +0.00691 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00088 | +0.00110 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00273 | +0.00277 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00088 | +0.00110 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00088 | +0.00110 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00273 | +0.00277 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00088 | +0.00110 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00624 | +0.00717 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00833 | +0.00839 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00453 | +0.00486 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00273 | +0.00277 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.9067 | 0.8405 | – | – | – |
| 2 | – | – | 3.7812 | 0.8541 | – | – | – |
| 3 | – | – | 7.1019 | – | backward_elimination 0.7978, best_party 0.7076, cost_aware 0.7020, diversity_selection 0.6980, dynamic_selection 2.0831, equal_weights 2.1048, exhaustive_selection 0.7120, forward_selection 0.7172, learned_weights 2.1127, stacking 2.0351, threshold 1.4281, top_k 0.7174 | – | – |
| 4 | – | – | 0.0256 | 0.8225 | – | – | – |
| 5 | – | – | 0.0262 | 0.7707 | – | – | – |
| 6 | – | – | 0.0290 | 0.7787 | – | – | – |
| 7 | – | – | 7.5018 | – | backward_elimination 1.4515, best_party 0.6888, cost_aware 0.7134, diversity_selection 1.4619, dynamic_selection 2.2690, equal_weights 2.2459, exhaustive_selection 1.5639, forward_selection 1.4467, learned_weights 2.1654, stacking 2.2509, threshold 2.2341, top_k 1.5094 | – | – |
| 8 | – | – | 7.4708 | – | backward_elimination 1.4447, best_party 0.7866, cost_aware 0.8514, diversity_selection 1.3705, dynamic_selection 2.1317, equal_weights 2.0463, exhaustive_selection 1.3694, forward_selection 1.3833, learned_weights 2.0315, stacking 2.0717, threshold 1.3997, top_k 1.4236 | – | – |
| 9 | – | – | 3.7685 | 0.8675 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
