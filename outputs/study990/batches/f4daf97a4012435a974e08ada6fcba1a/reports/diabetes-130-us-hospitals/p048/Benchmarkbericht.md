# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33855 | 0.39142 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33229 | 0.40972 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33229 | 0.40972 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33855 | 0.39142 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.35335 | 0.46369 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29616 | 0.32922 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33855 | 0.39142 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33855 | 0.39142 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.32551 | 0.39969 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25264 | 0.53939 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33855 | 0.39142 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33855 | 0.39142 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.20094 | 0.20671 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.19275 | 0.19548 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.19275 | 0.19548 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.20094 | 0.20671 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.28247 | 0.28691 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.11477 | 0.14104 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.20094 | 0.20671 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.20094 | 0.20671 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.19086 | 0.19370 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.23744 | 0.54234 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.19275 | 0.19548 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.20094 | 0.20671 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33229 | 0.40972 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.16435 | 0.17562 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26220 | 0.26573 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26220 | 0.26573 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26220 | 0.26573 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26220 | 0.26573 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.32763 | 0.33858 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.13150 | 0.15133 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26220 | 0.26573 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26220 | 0.26573 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25194 | 0.24831 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.23468 | 0.54326 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26220 | 0.26573 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26220 | 0.26573 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26220 | 0.26573 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.09436 | +0.14851 |
| 2 | best_party | 1 | paired | +0.08809 | +0.16681 |
| 2 | cost_aware | 1 | paired | +0.08809 | +0.16681 |
| 2 | diversity_selection | 1 | paired | +0.09436 | +0.14851 |
| 2 | dynamic_selection | 1 | paired | +0.10916 | +0.22079 |
| 2 | equal_weights | 1 | paired | +0.05196 | +0.08632 |
| 2 | exhaustive_selection | 1 | paired | +0.09436 | +0.14851 |
| 2 | forward_selection | 1 | paired | +0.09436 | +0.14851 |
| 2 | learned_weights | 1 | paired | +0.08132 | +0.15678 |
| 2 | stacking | 1 | paired | +0.00845 | +0.29649 |
| 2 | threshold | 1 | paired | +0.09436 | +0.14851 |
| 2 | top_k | 1 | paired | +0.09436 | +0.14851 |
| 4 | backward_elimination | 8 | paired | -0.00322 | -0.00123 |
| 4 | best_party | 8 | paired | -0.01141 | -0.01246 |
| 4 | cost_aware | 8 | paired | -0.01141 | -0.01246 |
| 4 | diversity_selection | 8 | paired | -0.00322 | -0.00123 |
| 4 | dynamic_selection | 8 | paired | +0.07831 | +0.07897 |
| 4 | equal_weights | 8 | paired | -0.08939 | -0.06690 |
| 4 | exhaustive_selection | 8 | paired | -0.00322 | -0.00123 |
| 4 | forward_selection | 8 | paired | -0.00322 | -0.00123 |
| 4 | learned_weights | 8 | paired | -0.01330 | -0.01424 |
| 4 | stacking | 8 | paired | +0.03328 | +0.33440 |
| 4 | threshold | 8 | paired | -0.01141 | -0.01246 |
| 4 | top_k | 8 | paired | -0.00322 | -0.00123 |
| 5 | – | 1 | paired | +0.08809 | +0.16681 |
| 6 | – | 8 | paired | -0.03981 | -0.03232 |
| 7 | backward_elimination | 3 | paired | +0.04955 | +0.04763 |
| 7 | best_party | 3 | paired | +0.04955 | +0.04763 |
| 7 | cost_aware | 3 | paired | +0.04955 | +0.04763 |
| 7 | diversity_selection | 3 | paired | +0.04955 | +0.04763 |
| 7 | dynamic_selection | 3 | paired | +0.11498 | +0.12048 |
| 7 | equal_weights | 3 | paired | -0.08115 | -0.06678 |
| 7 | exhaustive_selection | 3 | paired | +0.04955 | +0.04763 |
| 7 | forward_selection | 3 | paired | +0.04955 | +0.04763 |
| 7 | learned_weights | 3 | paired | +0.03929 | +0.03021 |
| 7 | stacking | 3 | paired | +0.02203 | +0.32516 |
| 7 | threshold | 3 | paired | +0.04955 | +0.04763 |
| 7 | top_k | 3 | paired | +0.04955 | +0.04763 |
| 9 | – | 3 | paired | +0.04955 | +0.04763 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03577 | +0.05758 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.04690 | +0.06497 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.04690 | +0.06497 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.04690 | +0.06497 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.04690 | +0.06497 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.04690 | +0.06497 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.04208 | +0.06733 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02125 | +0.31868 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.10082 | +0.14008 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03261 | +0.06071 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.04416 | +0.06123 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.04208 | +0.06733 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03952 | -0.01579 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.5984 | 1.1482 | – | – | – |
| 2 | – | – | 1.6124 | – | backward_elimination 0.5509, best_party 0.3197, cost_aware 0.2720, diversity_selection 0.6194, dynamic_selection 1.1388, equal_weights 0.9560, exhaustive_selection 0.5123, forward_selection 0.5148, learned_weights 1.1498, stacking 1.0378, threshold 0.6141, top_k 0.5334 | 99393536 | – |
| 3 | – | – | 4.4165 | 1.0018 | – | – | – |
| 4 | – | – | 1.4151 | – | backward_elimination 0.6809, best_party 0.3667, cost_aware 0.3304, diversity_selection 0.7926, dynamic_selection 1.1597, equal_weights 1.0770, exhaustive_selection 0.7086, forward_selection 0.6660, learned_weights 1.1000, stacking 1.2228, threshold 0.3753, top_k 0.7316 | 92033024 | – |
| 5 | – | – | 0.0346 | 0.4396 | – | 10997760 | – |
| 6 | – | – | 0.0373 | 0.4194 | – | 12677120 | – |
| 7 | – | – | 1.5808 | – | backward_elimination 0.4222, best_party 0.3206, cost_aware 0.3270, diversity_selection 0.3087, dynamic_selection 1.2824, equal_weights 1.2270, exhaustive_selection 0.4092, forward_selection 0.3879, learned_weights 1.0462, stacking 1.2275, threshold 0.3526, top_k 0.3746 | 93261824 | – |
| 8 | – | – | 4.1555 | 1.0099 | – | – | – |
| 9 | – | – | 0.0550 | 0.3310 | – | 14573568 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
