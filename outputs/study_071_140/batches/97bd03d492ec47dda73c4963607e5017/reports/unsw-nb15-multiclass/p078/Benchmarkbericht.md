# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34383 | 0.70529 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42124 | 0.74929 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43723 | 0.76299 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43723 | 0.76299 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43723 | 0.76299 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43723 | 0.76299 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34374 | 0.71107 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35625 | 0.72575 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43723 | 0.76299 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43723 | 0.76299 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43702 | 0.76286 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44496 | 0.76143 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43723 | 0.76299 |
| 3 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43723 | 0.76299 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.39032 | 0.74560 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33560 | 0.70401 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42124 | 0.74929 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42124 | 0.74929 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42124 | 0.74929 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42124 | 0.74929 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37143 | 0.73566 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38078 | 0.74056 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42124 | 0.74929 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42124 | 0.74929 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42124 | 0.74929 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43622 | 0.75374 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42124 | 0.74929 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42124 | 0.74929 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37543 | 0.74472 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44392 | 0.75262 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44392 | 0.75262 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44392 | 0.75262 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44392 | 0.75262 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.38236 | 0.72969 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37459 | 0.73495 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44392 | 0.75262 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44392 | 0.75262 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44392 | 0.75262 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43301 | 0.76034 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44392 | 0.75262 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44392 | 0.75262 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38605 | 0.74375 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.04222 | -0.03846 |
| 2 | – | 4 | paired | +0.03092 | +0.00369 |
| 3 | backward_elimination | 7 | paired | +0.06179 | +0.01827 |
| 3 | best_party | 7 | paired | +0.06179 | +0.01827 |
| 3 | cost_aware | 7 | paired | +0.06179 | +0.01827 |
| 3 | diversity_selection | 7 | paired | +0.06179 | +0.01827 |
| 3 | dynamic_selection | 7 | paired | -0.03169 | -0.03365 |
| 3 | equal_weights | 7 | paired | -0.01918 | -0.01897 |
| 3 | exhaustive_selection | 7 | paired | +0.06179 | +0.01827 |
| 3 | forward_selection | 7 | paired | +0.06179 | +0.01827 |
| 3 | learned_weights | 7 | paired | +0.06159 | +0.01814 |
| 3 | stacking | 7 | paired | +0.06953 | +0.01671 |
| 3 | threshold | 7 | paired | +0.06179 | +0.01827 |
| 3 | top_k | 7 | paired | +0.06179 | +0.01827 |
| 5 | – | 7 | paired | -0.03983 | -0.04071 |
| 6 | backward_elimination | 4 | paired | +0.03092 | +0.00369 |
| 6 | best_party | 4 | paired | +0.03092 | +0.00369 |
| 6 | cost_aware | 4 | paired | +0.03092 | +0.00369 |
| 6 | diversity_selection | 4 | paired | +0.03092 | +0.00369 |
| 6 | dynamic_selection | 4 | paired | -0.01889 | -0.00994 |
| 6 | equal_weights | 4 | paired | -0.00955 | -0.00504 |
| 6 | exhaustive_selection | 4 | paired | +0.03092 | +0.00369 |
| 6 | forward_selection | 4 | paired | +0.03092 | +0.00369 |
| 6 | learned_weights | 4 | paired | +0.03092 | +0.00369 |
| 6 | stacking | 4 | paired | +0.04590 | +0.00814 |
| 6 | threshold | 4 | paired | +0.03092 | +0.00369 |
| 6 | top_k | 4 | paired | +0.03092 | +0.00369 |
| 8 | backward_elimination | 9 | paired | +0.05787 | +0.00887 |
| 8 | best_party | 9 | paired | +0.05787 | +0.00887 |
| 8 | cost_aware | 9 | paired | +0.05787 | +0.00887 |
| 8 | diversity_selection | 9 | paired | +0.05787 | +0.00887 |
| 8 | dynamic_selection | 9 | paired | -0.00370 | -0.01405 |
| 8 | equal_weights | 9 | paired | -0.01146 | -0.00879 |
| 8 | exhaustive_selection | 9 | paired | +0.05787 | +0.00887 |
| 8 | forward_selection | 9 | paired | +0.05787 | +0.00887 |
| 8 | learned_weights | 9 | paired | +0.05787 | +0.00887 |
| 8 | stacking | 9 | paired | +0.04696 | +0.01659 |
| 8 | threshold | 9 | paired | +0.05787 | +0.00887 |
| 8 | top_k | 9 | paired | +0.05787 | +0.00887 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01339 | -0.01093 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.05013 | +0.01024 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.05019 | +0.01028 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.05019 | +0.01028 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.05019 | +0.01028 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.05019 | +0.01028 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.05019 | +0.01028 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01705 | -0.02516 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.05019 | +0.01028 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.05019 | +0.01028 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.05019 | +0.01028 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01809 | -0.01922 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.05413 | +0.01381 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0610 | 1.1165 | – | – | – |
| 2 | – | – | 0.0515 | 0.9251 | – | – | – |
| 3 | – | – | 12.0411 | – | backward_elimination 0.9008, best_party 0.8614, cost_aware 0.8850, diversity_selection 0.9249, dynamic_selection 2.9996, equal_weights 2.8619, exhaustive_selection 0.8596, forward_selection 0.8628, learned_weights 2.8674, stacking 2.8793, threshold 0.8481, top_k 0.8674 | – | – |
| 4 | – | – | 5.4668 | 1.2208 | – | – | – |
| 5 | – | – | 0.0402 | 1.0937 | – | – | – |
| 6 | – | – | 13.0328 | – | backward_elimination 0.8852, best_party 0.8713, cost_aware 0.8811, diversity_selection 0.8814, dynamic_selection 2.9342, equal_weights 2.9837, exhaustive_selection 0.9419, forward_selection 0.9006, learned_weights 2.8625, stacking 2.7804, threshold 0.8897, top_k 0.8751 | – | – |
| 7 | – | – | 5.3026 | 1.1416 | – | – | – |
| 8 | – | – | 13.6174 | – | backward_elimination 0.8691, best_party 0.8412, cost_aware 0.8548, diversity_selection 0.8422, dynamic_selection 2.7839, equal_weights 2.7209, exhaustive_selection 0.8579, forward_selection 0.8429, learned_weights 2.7888, stacking 2.6941, threshold 0.8170, top_k 0.8101 | – | – |
| 9 | – | – | 5.4472 | 1.1524 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
