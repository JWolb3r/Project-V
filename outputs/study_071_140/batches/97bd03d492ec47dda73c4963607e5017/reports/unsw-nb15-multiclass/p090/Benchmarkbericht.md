# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34676 | 0.71202 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33419 | 0.68761 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33419 | 0.68761 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34676 | 0.71202 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.30344 | 0.67066 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32586 | 0.69089 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34676 | 0.71202 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34676 | 0.71202 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34506 | 0.70918 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.40503 | 0.76361 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33419 | 0.68761 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34676 | 0.71202 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32688 | 0.71029 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.39032 | 0.74560 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.36512 | 0.74490 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34673 | 0.72936 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37543 | 0.74472 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34874 | 0.71486 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.36512 | 0.74490 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34874 | 0.71486 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34874 | 0.71486 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29612 | 0.66853 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31855 | 0.68484 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34874 | 0.71486 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34874 | 0.71486 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.36169 | 0.73780 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.41292 | 0.76446 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34625 | 0.70535 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34874 | 0.71486 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38605 | 0.74375 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35422 | 0.71814 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31395 | 0.67366 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35422 | 0.71814 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35422 | 0.71814 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29359 | 0.66277 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31427 | 0.67553 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35422 | 0.71814 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35422 | 0.71814 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35566 | 0.72220 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.39266 | 0.75205 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31395 | 0.67366 |
| 9 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35422 | 0.71814 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.03929 | -0.03172 |
| 1 | best_party | 8 | paired | -0.05186 | -0.05613 |
| 1 | cost_aware | 8 | paired | -0.05186 | -0.05613 |
| 1 | diversity_selection | 8 | paired | -0.03929 | -0.03172 |
| 1 | dynamic_selection | 8 | paired | -0.08261 | -0.07309 |
| 1 | equal_weights | 8 | paired | -0.06020 | -0.05285 |
| 1 | exhaustive_selection | 8 | paired | -0.03929 | -0.03172 |
| 1 | forward_selection | 8 | paired | -0.03929 | -0.03172 |
| 1 | learned_weights | 8 | paired | -0.04099 | -0.03457 |
| 1 | stacking | 8 | paired | +0.01897 | +0.01987 |
| 1 | threshold | 8 | paired | -0.05186 | -0.05613 |
| 1 | top_k | 8 | paired | -0.03929 | -0.03172 |
| 2 | – | 6 | paired | -0.04855 | -0.03443 |
| 4 | – | 3 | paired | -0.02520 | -0.00070 |
| 5 | – | 8 | paired | -0.03932 | -0.01438 |
| 7 | backward_elimination | 3 | paired | -0.04159 | -0.03073 |
| 7 | best_party | 3 | paired | -0.02520 | -0.00070 |
| 7 | cost_aware | 3 | paired | -0.04159 | -0.03073 |
| 7 | diversity_selection | 3 | paired | -0.04159 | -0.03073 |
| 7 | dynamic_selection | 3 | paired | -0.09420 | -0.07707 |
| 7 | equal_weights | 3 | paired | -0.07178 | -0.06076 |
| 7 | exhaustive_selection | 3 | paired | -0.04159 | -0.03073 |
| 7 | forward_selection | 3 | paired | -0.04159 | -0.03073 |
| 7 | learned_weights | 3 | paired | -0.02863 | -0.00780 |
| 7 | stacking | 3 | paired | +0.02260 | +0.01886 |
| 7 | threshold | 3 | paired | -0.04407 | -0.04025 |
| 7 | top_k | 3 | paired | -0.04159 | -0.03073 |
| 9 | backward_elimination | 6 | paired | -0.02121 | -0.02658 |
| 9 | best_party | 6 | paired | -0.06148 | -0.07106 |
| 9 | cost_aware | 6 | paired | -0.02121 | -0.02658 |
| 9 | diversity_selection | 6 | paired | -0.02121 | -0.02658 |
| 9 | dynamic_selection | 6 | paired | -0.08184 | -0.08195 |
| 9 | equal_weights | 6 | paired | -0.06116 | -0.06919 |
| 9 | exhaustive_selection | 6 | paired | -0.02121 | -0.02658 |
| 9 | forward_selection | 6 | paired | -0.02121 | -0.02658 |
| 9 | learned_weights | 6 | paired | -0.01977 | -0.02252 |
| 9 | stacking | 6 | paired | +0.01723 | +0.00733 |
| 9 | threshold | 6 | paired | -0.06148 | -0.07106 |
| 9 | top_k | 6 | paired | -0.02121 | -0.02658 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03403 | -0.02968 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03822 | -0.03781 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03403 | -0.02968 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04618 | -0.04263 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05247 | -0.05582 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03403 | -0.02968 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.06438 | -0.06093 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.08622 | -0.07737 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03403 | -0.02968 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03769 | -0.01650 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02980 | -0.02163 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01960 | +0.01535 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03403 | -0.02968 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 19.7809 | – | backward_elimination 2.2775, best_party 1.1620, cost_aware 1.1544, diversity_selection 2.1015, dynamic_selection 5.3709, equal_weights 5.3398, exhaustive_selection 2.1754, forward_selection 2.0590, learned_weights 5.3089, stacking 5.3024, threshold 1.1372, top_k 2.1432 | – | – |
| 2 | – | – | 0.0352 | 1.1522 | – | – | – |
| 3 | – | – | 5.9517 | 1.2605 | – | – | – |
| 4 | – | – | 0.0342 | 1.1326 | – | – | – |
| 5 | – | – | 0.0341 | 1.0978 | – | – | – |
| 6 | – | – | 5.6884 | 1.2680 | – | – | – |
| 7 | – | – | 19.5087 | – | backward_elimination 2.0535, best_party 0.9760, cost_aware 2.0336, diversity_selection 2.0349, dynamic_selection 5.2738, equal_weights 5.2878, exhaustive_selection 2.0615, forward_selection 2.0859, learned_weights 5.3058, stacking 5.3098, threshold 3.1445, top_k 2.0467 | – | – |
| 8 | – | – | 6.0156 | 1.3664 | – | – | – |
| 9 | – | – | 19.0182 | – | backward_elimination 1.9467, best_party 0.9792, cost_aware 1.9869, diversity_selection 1.9861, dynamic_selection 5.2018, equal_weights 5.2021, exhaustive_selection 1.9180, forward_selection 1.9035, learned_weights 5.0241, stacking 5.1470, threshold 1.0078, top_k 1.9855 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
