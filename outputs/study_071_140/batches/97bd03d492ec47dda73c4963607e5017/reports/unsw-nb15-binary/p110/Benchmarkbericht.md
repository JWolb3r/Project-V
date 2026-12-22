# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 3 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86037 | 0.87292 |
| 4 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86125 | 0.87361 |
| 5 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83578 | 0.84629 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86125 | 0.87361 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86125 | 0.87361 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83578 | 0.84629 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84693 | 0.85818 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.79601 | 0.81024 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83578 | 0.84629 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83578 | 0.84629 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86121 | 0.87356 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85625 | 0.86833 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86125 | 0.87361 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83578 | 0.84629 |
| 7 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86057 | 0.87299 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85116 | 0.86291 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86037 | 0.87292 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86037 | 0.87292 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84125 | 0.85224 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85204 | 0.86356 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81349 | 0.82647 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85116 | 0.86291 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85116 | 0.86291 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86034 | 0.87289 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85670 | 0.86888 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86037 | 0.87292 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84125 | 0.85224 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86057 | 0.87299 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86057 | 0.87299 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86057 | 0.87299 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83646 | 0.84769 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.84494 | 0.85613 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82214 | 0.83245 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86057 | 0.87299 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86057 | 0.87299 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86050 | 0.87292 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86090 | 0.87283 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86057 | 0.87299 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86057 | 0.87299 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 1 | paired | -0.00581 | -0.00248 |
| 4 | – | 5 | paired | -0.00459 | -0.00153 |
| 6 | backward_elimination | 5 | paired | -0.03006 | -0.02885 |
| 6 | best_party | 5 | paired | -0.00459 | -0.00153 |
| 6 | cost_aware | 5 | paired | -0.00459 | -0.00153 |
| 6 | diversity_selection | 5 | paired | -0.03006 | -0.02885 |
| 6 | dynamic_selection | 5 | paired | -0.01891 | -0.01696 |
| 6 | equal_weights | 5 | paired | -0.06983 | -0.06490 |
| 6 | exhaustive_selection | 5 | paired | -0.03006 | -0.02885 |
| 6 | forward_selection | 5 | paired | -0.03006 | -0.02885 |
| 6 | learned_weights | 5 | paired | -0.00463 | -0.00158 |
| 6 | stacking | 5 | paired | -0.00960 | -0.00681 |
| 6 | threshold | 5 | paired | -0.00459 | -0.00153 |
| 6 | top_k | 5 | paired | -0.03006 | -0.02885 |
| 7 | – | 2 | paired | -0.00544 | -0.00220 |
| 8 | backward_elimination | 1 | paired | -0.01502 | -0.01248 |
| 8 | best_party | 1 | paired | -0.00581 | -0.00248 |
| 8 | cost_aware | 1 | paired | -0.00581 | -0.00248 |
| 8 | diversity_selection | 1 | paired | -0.02493 | -0.02315 |
| 8 | dynamic_selection | 1 | paired | -0.01414 | -0.01183 |
| 8 | equal_weights | 1 | paired | -0.05269 | -0.04892 |
| 8 | exhaustive_selection | 1 | paired | -0.01502 | -0.01248 |
| 8 | forward_selection | 1 | paired | -0.01502 | -0.01248 |
| 8 | learned_weights | 1 | paired | -0.00584 | -0.00250 |
| 8 | stacking | 1 | paired | -0.00948 | -0.00651 |
| 8 | threshold | 1 | paired | -0.00581 | -0.00248 |
| 8 | top_k | 1 | paired | -0.02493 | -0.02315 |
| 9 | backward_elimination | 2 | paired | -0.00544 | -0.00220 |
| 9 | best_party | 2 | paired | -0.00544 | -0.00220 |
| 9 | cost_aware | 2 | paired | -0.00544 | -0.00220 |
| 9 | diversity_selection | 2 | paired | -0.02955 | -0.02751 |
| 9 | dynamic_selection | 2 | paired | -0.02107 | -0.01907 |
| 9 | equal_weights | 2 | paired | -0.04387 | -0.04275 |
| 9 | exhaustive_selection | 2 | paired | -0.00544 | -0.00220 |
| 9 | forward_selection | 2 | paired | -0.00544 | -0.00220 |
| 9 | learned_weights | 2 | paired | -0.00551 | -0.00227 |
| 9 | stacking | 2 | paired | -0.00511 | -0.00236 |
| 9 | threshold | 2 | paired | -0.00544 | -0.00220 |
| 9 | top_k | 2 | paired | -0.00544 | -0.00220 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01804 | -0.01595 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02818 | -0.02650 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00532 | -0.00212 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01684 | -0.01451 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00806 | -0.00523 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00528 | -0.00207 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01684 | -0.01451 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00528 | -0.00207 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02014 | -0.01807 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05546 | -0.05219 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01684 | -0.01451 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00528 | -0.00207 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00528 | -0.00207 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 16.2258 | 0.5034 | – | – | – |
| 2 | – | – | 7.5137 | 0.4968 | – | – | – |
| 3 | – | – | 0.0091 | 0.4186 | – | – | – |
| 4 | – | – | 0.0087 | 0.3361 | – | – | – |
| 5 | – | – | 19.0514 | 0.5430 | – | – | – |
| 6 | – | – | 4.2933 | – | backward_elimination 0.5714, best_party 0.3250, cost_aware 0.2943, diversity_selection 0.3799, dynamic_selection 0.5119, equal_weights 0.5249, exhaustive_selection 0.4559, forward_selection 0.4292, learned_weights 0.5298, stacking 0.5066, threshold 0.2907, top_k 0.3876 | – | – |
| 7 | – | – | 0.0091 | 0.3308 | – | – | – |
| 8 | – | – | 2.7871 | – | backward_elimination 0.4240, best_party 0.3022, cost_aware 0.3004, diversity_selection 0.3585, dynamic_selection 0.5494, equal_weights 0.5249, exhaustive_selection 0.3977, forward_selection 0.4113, learned_weights 0.4883, stacking 0.5482, threshold 0.2473, top_k 0.3426 | – | – |
| 9 | – | – | 2.8227 | – | backward_elimination 0.2533, best_party 0.2535, cost_aware 0.2515, diversity_selection 0.3694, dynamic_selection 0.5137, equal_weights 0.5417, exhaustive_selection 0.2496, forward_selection 0.2863, learned_weights 0.4927, stacking 0.4619, threshold 0.2841, top_k 0.2793 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
