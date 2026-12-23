# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.21950 | 0.49380 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22028 | 0.49687 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22028 | 0.49687 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.21950 | 0.49380 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.21714 | 0.52144 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.21102 | 0.44745 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.21950 | 0.49380 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.21950 | 0.49380 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22022 | 0.49791 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25791 | 0.63574 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22028 | 0.49687 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22028 | 0.49687 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.20068 | 0.41197 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22399 | 0.47048 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22399 | 0.47048 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22399 | 0.47048 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22401 | 0.51232 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.20068 | 0.41197 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22399 | 0.47048 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22399 | 0.47048 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22126 | 0.44579 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.23255 | 0.64705 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22399 | 0.47048 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22399 | 0.47048 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.15533 | 0.29903 |
| 5 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.14450 | 0.26089 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.20159 | 0.34799 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22182 | 0.52487 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.20306 | 0.50850 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22182 | 0.52487 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22182 | 0.52487 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.23320 | 0.50657 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22186 | 0.49340 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22182 | 0.52487 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22182 | 0.52487 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.21528 | 0.49469 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26778 | 0.65212 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22186 | 0.49340 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22186 | 0.49340 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.00821 | -0.03511 |
| 1 | best_party | 9 | paired | +0.00900 | -0.03205 |
| 1 | cost_aware | 9 | paired | +0.00900 | -0.03205 |
| 1 | diversity_selection | 9 | paired | +0.00821 | -0.03511 |
| 1 | dynamic_selection | 9 | paired | +0.00585 | -0.00748 |
| 1 | equal_weights | 9 | paired | -0.00027 | -0.08146 |
| 1 | exhaustive_selection | 9 | paired | +0.00821 | -0.03511 |
| 1 | forward_selection | 9 | paired | +0.00821 | -0.03511 |
| 1 | learned_weights | 9 | paired | +0.00893 | -0.03100 |
| 1 | stacking | 9 | paired | +0.04663 | +0.10683 |
| 1 | threshold | 9 | paired | +0.00900 | -0.03205 |
| 1 | top_k | 9 | paired | +0.00900 | -0.03205 |
| 2 | backward_elimination | 6 | paired | -0.01122 | -0.11326 |
| 2 | best_party | 6 | paired | +0.01209 | -0.05475 |
| 2 | cost_aware | 6 | paired | +0.01209 | -0.05475 |
| 2 | diversity_selection | 6 | paired | +0.01209 | -0.05475 |
| 2 | dynamic_selection | 6 | paired | +0.01211 | -0.01291 |
| 2 | equal_weights | 6 | paired | -0.01122 | -0.11326 |
| 2 | exhaustive_selection | 6 | paired | +0.01209 | -0.05475 |
| 2 | forward_selection | 6 | paired | +0.01209 | -0.05475 |
| 2 | learned_weights | 6 | paired | +0.00936 | -0.07944 |
| 2 | stacking | 6 | paired | +0.02065 | +0.12181 |
| 2 | threshold | 6 | paired | +0.01209 | -0.05475 |
| 2 | top_k | 6 | paired | +0.01209 | -0.05475 |
| 4 | – | 9 | paired | -0.05596 | -0.22988 |
| 5 | – | 6 | paired | -0.06740 | -0.26434 |
| 7 | – | 3 | paired | -0.01177 | -0.17774 |
| 8 | backward_elimination | 3 | paired | +0.00846 | -0.00086 |
| 8 | best_party | 3 | paired | -0.01029 | -0.01723 |
| 8 | cost_aware | 3 | paired | +0.00846 | -0.00086 |
| 8 | diversity_selection | 3 | paired | +0.00846 | -0.00086 |
| 8 | dynamic_selection | 3 | paired | +0.01984 | -0.01916 |
| 8 | equal_weights | 3 | paired | +0.00850 | -0.03233 |
| 8 | exhaustive_selection | 3 | paired | +0.00846 | -0.00086 |
| 8 | forward_selection | 3 | paired | +0.00846 | -0.00086 |
| 8 | learned_weights | 3 | paired | +0.00192 | -0.03104 |
| 8 | stacking | 3 | paired | +0.05443 | +0.12639 |
| 8 | threshold | 3 | paired | +0.00850 | -0.03233 |
| 8 | top_k | 3 | paired | +0.00850 | -0.03233 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00986 | -0.03971 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00986 | -0.03971 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00674 | -0.04716 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01260 | -0.01318 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00360 | -0.03468 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00959 | -0.03024 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00099 | -0.07568 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.04057 | +0.11834 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04504 | -0.22399 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00959 | -0.03024 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00959 | -0.03024 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00985 | -0.02922 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00182 | -0.04974 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.0867 | – | backward_elimination 2.9662, best_party 1.5480, cost_aware 1.5917, diversity_selection 2.7999, dynamic_selection 11.1507, equal_weights 10.2875, exhaustive_selection 2.9276, forward_selection 2.9550, learned_weights 9.3280, stacking 8.9344, threshold 1.5880, top_k 1.4398 | 24682496 | – |
| 2 | – | – | 1.7087 | – | backward_elimination 9.8867, best_party 1.2735, cost_aware 0.9528, diversity_selection 0.9005, dynamic_selection 9.4452, equal_weights 9.0507, exhaustive_selection 1.1395, forward_selection 0.9565, learned_weights 8.7799, stacking 9.2474, threshold 1.0680, top_k 0.9754 | 24330240 | – |
| 3 | – | – | 1.2511 | 8.9127 | – | – | – |
| 4 | – | – | 0.2205 | 8.2014 | – | 4354048 | – |
| 5 | – | – | 0.1712 | 1.6204 | – | 3571712 | – |
| 6 | – | – | 1.3509 | 9.5161 | – | – | – |
| 7 | – | – | 0.0970 | 1.3299 | – | 3911680 | – |
| 8 | – | – | 1.7163 | – | backward_elimination 7.9820, best_party 8.7562, cost_aware 7.0471, diversity_selection 8.7683, dynamic_selection 10.8271, equal_weights 10.1788, exhaustive_selection 8.1794, forward_selection 7.8907, learned_weights 10.4669, stacking 10.0751, threshold 10.2279, top_k 9.4999 | 23134208 | – |
| 9 | – | – | 1.3060 | 8.3835 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
